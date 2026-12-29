// Pure scoring math. No network and no page code, so it can be tested on its own (npm test).
export const SLOT = { FLEX: "FLX", SUPER_FLEX: "SFLX", REC_FLEX: "W/T", WRRB_FLEX: "W/R" };
export const num = (v) => (typeof v === "number" && Number.isFinite(v) ? v : null);
export const teamTotal = (m) => num(m.custom_points) ?? num(m.points); // a commissioner's correction wins over the calculated total
export function buildTeams({ matchups, league, rosters, users }) {
  const slots = league.roster_positions.filter((p) => !["BN", "IR", "TAXI"].includes(p)), U = Object.fromEntries(users.map((u) => [u.user_id, u])), R = Object.fromEntries(rosters.map((r) => [r.roster_id, r]));
  const T = matchups.map((m) => {
    const r = R[m.roster_id] || {}, u = U[r.owner_id] || {}, pp = m.players_points || {}, s = r.settings || {}, st = m.starters || [], pt = (id) => num(pp[id]);
    const rest = (m.players || []).filter((id) => !st.includes(id)), ir = new Set(r.reserve || []), tx = new Set(r.taxi || []);
    return { rid: m.roster_id, name: u.display_name || `Team ${m.roster_id}`, rec: r.settings ? { w: s.wins || 0, l: s.losses || 0, t: s.ties || 0 } : null, mid: m.matchup_id ?? null, total: teamTotal(m), adjusted: num(m.custom_points) != null,
      starters: slots.map((p, i) => ({ slot: SLOT[p] || p, id: st[i] && st[i] !== "0" ? String(st[i]) : null, pts: st[i] && st[i] !== "0" ? num((m.starters_points || [])[i]) ?? pt(st[i]) : null })),
      bench: rest.filter((id) => !ir.has(id) && !tx.has(id)).map((id) => ({ slot: "BN", id, pts: pt(id) })), ir: rest.filter((id) => ir.has(id)).map((id) => ({ slot: "IR", id, pts: pt(id) })), taxi: rest.filter((id) => tx.has(id)).map((id) => ({ slot: "TAXI", id, pts: pt(id) })) };
  });
  T.forEach((t) => (t.opp = t.mid == null ? null : (T.find((o) => o.mid === t.mid && o.rid !== t.rid) || {}).rid ?? null)); return T;
}
export function rank(rows) { // equal scores share a place
  const a = rows.filter((r) => r.total != null).sort((x, y) => y.total - x.total), out = {}; a.forEach((r, i) => (out[r.rid] = i && a[i - 1].total === r.total ? out[a[i - 1].rid] : i + 1)); return out;
}
export function allPlay(rows) { // each team against every other team that week
  const a = rows.filter((r) => r.total != null), out = {}; a.forEach((x) => { const z = (out[x.rid] = { w: 0, l: 0, t: 0 }); a.forEach((y) => { if (y.rid !== x.rid) x.total > y.total ? z.w++ : x.total < y.total ? z.l++ : z.t++; }); }); return out;
}
export const addRec = (a = { w: 0, l: 0, t: 0 }, b) => (b ? { w: a.w + b.w, l: a.l + b.l, t: a.t + b.t } : a);
export const winPct = (r) => (r && r.w + r.l + r.t ? (r.w + r.t / 2) / (r.w + r.l + r.t) : null);
export const started = (rows) => rows.some((r) => r.total); // before the first kickoff every total is zero, so there is nothing to rank
export function diff(prev, next) { // which players and teams moved since the last update
  const P = {}, T = {}; if (!prev) return { players: P, teams: T, any: false }; const old = Object.fromEntries(prev.map((m) => [m.roster_id, m])), r2 = (v) => Math.round(v * 100) / 100;
  next.forEach((m) => { const o = old[m.roster_id]; if (!o) return; const a = teamTotal(o), b = teamTotal(m); if (a != null && b != null && r2(b - a)) T[m.roster_id] = r2(b - a); for (const [id, v] of Object.entries(m.players_points || {})) { const w = (o.players_points || {})[id]; if (num(w) != null && num(v) != null && r2(v - w)) P[id] = r2(v - w); } });
  return { players: P, teams: T, any: !!(Object.keys(P).length || Object.keys(T).length) };
}
// Did scores that were already on the board vanish? Corrections move a few numbers; they never blank half the league.
const scored = (raw) => (raw || []).reduce((n, m) => n + Object.values(m.players_points || {}).filter((v) => v).length, 0);
export const lostScores = (prev, next) => { const a = scored(prev); return a >= 10 && scored(next) < a / 2; };
export function mergeSnaps(...lists) { // this browser's snapshots plus the recorder's, one per moment
  const m = new Map(); lists.flat().filter((s) => s && s.t && s.tot).forEach((s) => m.set(Math.round(s.t / 1e3), s)); return [...m.values()].sort((a, b) => a.t - b.t);
}
