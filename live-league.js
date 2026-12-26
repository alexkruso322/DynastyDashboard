// Rosters, records, pick ownership and moves from Sleeper, in the shape the dashboard draws. Trade values are carried over
// from the last KeepTradeCut update, because KeepTradeCut has no public feed. A new pickup has no value until the next one. No network here, so it can be tested on its own.
import { maker } from "./live-data.js?v=fe8f66b1c0";
const pts = (s, k) => Math.round(((s[k] || 0) + (s[k + "_decimal"] || 0) / 100) * 100) / 100, isDef = (i) => /^[A-Z]+$/.test(i);
export function leagueDocs({ base, main, lottery, schedule, rosters, users, league, traded, ids, weeks = {}, winners, updated }) {
  const did = maker(ids), U = Object.fromEntries(users.map((u) => [u.user_id, u.display_name])), known = {}, old = Object.fromEntries(base.teams.map((t) => [t.rid, t]));
  base.teams.forEach((t) => t.players.forEach((p) => (known[p[0]] = p)));
  const teams = rosters.map((r) => {
    const s = r.settings, m = r.metadata || {}, o = old[r.roster_id] || {}, set = (a) => new Set((a || []).map(String)), S = set(r.starters), T = set(r.taxi), I = set(r.reserve);
    const row = (i) => { const k = did(i), p = known[k], q = ids.p[i] || [], z = I.has(i) ? "I" : T.has(i) ? "T" : S.has(i) ? "S" : "B"; return p ? [k, z, p[2], p[3], isDef(i) ? p[4] : q[2] || p[4], ...p.slice(5)] : [k, z, isDef(i) ? ids.d[i] || i : q[0] || `Player ${i}`, isDef(i) ? "DEF" : q[1] || "", isDef(i) ? i : q[2] || "", q[3] ?? null, q[4] ?? null, 0]; };
    const was = (o.players || []).map((p) => p[0]), L = (r.players || []).map(String).map(row).filter((p) => r.roster_id === base.myRid || !['K', 'DEF'].includes(p[3])).sort((a, b) => { const x = was.indexOf(a[0]), y = was.indexOf(b[0]); return (x < 0 ? 999 : x) - (y < 0 ? 999 : y); });
    return { ...o, rid: r.roster_id, name: r.roster_id === base.myRid ? o.name : U[r.owner_id] || o.name, w: s.wins, l: s.losses, t: s.ties, pf: pts(s, "fpts"), pa: pts(s, "fpts_against"), ppts: pts(s, "ppts"), faab: (league.settings.waiver_budget || 0) - (s.waiver_budget_used || 0), waiver: s.waiver_position, streak: m.streak || o.streak, rec: m.record ? m.record.slice(-5) : o.rec, players: L };
  });
  const own = {}; Object.keys(base.pickOwner).forEach((k) => (own[k] = +k.split("-")[2])); traded.forEach((p) => { const k = `${p.season}-${p.round}-${p.roster_id}`; if (k in own) own[k] = p.owner_id; });
  const nm = (r) => (teams.find((t) => t.rid === r) || {}).name, B = Object.fromEntries(teams.map((t) => [t.rid, t]));
  const picks = main.picks.map((p) => { const from = base.order2027[p.pick - 1], o = own[`2027-${p.round}-${from}`]; const { from: _, ...x } = p; const q = { ...x, mine: o === base.myRid, owner: nm(o), traded: o !== from }; return o !== from ? { from: nm(from), ...q } : q; });
  const standings = main.standings.map((s) => { const t = B[s.rosterId]; return { ...s, name: t.name, w: t.w, l: t.l, pf: t.pf }; }).sort((a, b) => b.w - a.w || b.pf - a.pf);
  const PR = { ...schedule.playoffResults }; // finished playoff weeks
  if (winners) Object.keys(weeks).forEach((w) => { const g = winners.filter((m) => m.r === w - schedule.playoffStart + 1 && m.w && m.t1 && m.t2).map((m) => { const P = (r) => { const x = weeks[w].find((y) => y.roster_id === r); return x ? x.points : null; }; return [m.t1, P(m.t1), m.t2, P(m.t2)]; }); if (g.length && !PR[w]) PR[w] = g; });
  return { "league/rosters": { ...base, teams, pickOwner: own, updated }, "league/main": { ...main, picks, standings, updated }, "league/lottery": { ...lottery, ppts: Object.fromEntries(teams.map((t) => [t.rid, t.ppts])), updated }, "league/schedule": { ...schedule, playoffResults: PR, updated: schedule.updated } };
}
export function moves(base, lists, ids) { // new trades, waivers and free-agent moves on top of the saved ones
  const did = maker(ids), N = { ...base.n }, name = (i) => { const k = did(i), q = ids.p[i]; if (!N[k]) N[k] = isDef(i) ? [ids.d[i] || i, "DEF", i] : q ? q.slice(0, 3) : [i, "", ""]; return k; }, all = Object.values(Object.fromEntries(lists.flat().map((t) => [t.transaction_id, t])));
  const key = (o) => `${o.k}|${o.at}|${o.r.slice().sort()}`, have = new Set(base.tx.map(key)), fail = all.filter((t) => t.status === "failed" && /another owner/.test((t.metadata || {}).notes || "")), out = [];
  for (const t of all) {
    if (t.status !== "complete") continue; const k = { trade: "t", waiver: "w", free_agent: "f", commissioner: "c" }[t.type], ad = t.adds || {}, dp = t.drops || {}, o = { k, at: Math.floor(t.status_updated / 1000), w: t.leg, r: t.roster_ids };
    if (!k || have.has(key(o))) continue; o.a = Object.entries(ad).map(([i, r]) => [name(i), r]); o.d = k === "t" ? [] : Object.entries(dp).map(([i, r]) => [name(i), r]);
    if ((t.draft_picks || []).length) o.p = t.draft_picks.map((q) => [+q.season, q.round, q.roster_id, q.owner_id, q.previous_owner_id]);
    if (k === "w") { const x = [...new Set(fail.filter((f) => Object.keys(f.adds || {}).some((i) => i in ad) && Math.abs(f.status_updated - t.status_updated) < 432e5 && !t.roster_ids.includes(f.roster_ids[0])).map((f) => f.roster_ids[0]))].sort((a, b) => a - b); if (x.length) o.x = x; } out.push(o);
  }
  return { ...base, n: N, tx: [...out, ...base.tx].sort((a, b) => b.at - a.at) };
}
