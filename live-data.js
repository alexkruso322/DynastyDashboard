// Turns Sleeper and ESPN answers into the shape the dashboard draws. No network here, so it can be tested on its own.
const g0 = (s) => (k) => s[k] || 0, n = (v) => Math.round(v).toLocaleString("en-US"), r1 = (v) => Math.round(v * 10) / 10;
const up = (v) => Math.min(100, Math.ceil(Math.round((v || 0) * 10) / 10)); // Sleeper's app rounds these up
export const maker = (ids) => (i) => { i = String(i); return /^[A-Z]+$/.test(i) ? "def-" + i : ids.k[i] || i; }; // Sleeper id to dashboard id
export const score = (s, sc) => Object.entries(sc).reduce((t, [k, v]) => t + (s[k] || 0) * v, 0);
export function line(s, pos) {
  const g = g0(s), j = (a, d = ", ") => a.filter(Boolean).join(d);
  if (pos === "K") return j([g("fga") && `${n(g("fgm"))}/${n(g("fga"))} FG`, g("xpa") && `${n(g("xpm"))}/${n(g("xpa"))} XP`]);
  if (pos === "DEF") { const td = g("def_td") + g("def_st_td"); return j([`${n(g("pts_allow"))} pts allowed`, g("sack") && `${n(g("sack"))} sack${g("sack") !== 1 ? "s" : ""}`, g("int") && `${n(g("int"))} INT`, td && `${n(td)} TD`]); }
  const td = (k) => (g(k) ? `, ${n(g(k))} TD` : ""), pa = g("pass_att") ? `${n(g("pass_cmp"))}/${n(g("pass_att"))}, ${n(g("pass_yd"))} yds${td("pass_td")}${g("pass_int") ? `, ${n(g("pass_int"))} INT` : ""}` : "";
  const ru = g("rush_att") ? `${n(g("rush_att"))} car, ${n(g("rush_yd"))} yds${td("rush_td")}` : "", re = g("rec_tgt") || g("rec") ? `${n(g("rec"))} rec, ${n(g("rec_yd"))} yds${td("rec_td")}` : "";
  return j([pa, ...(pos === "WR" || pos === "TE" ? [re, ru] : pos === "QB" ? [g("rush_att") ? `${n(g("rush_att"))} car, ${n(g("rush_yd"))} rush yds${td("rush_td")}` : ""] : [ru, re])], " · ");
}
export function cells(s, pos) {
  const g = g0(s), td = n(g("pass_td") + g("rush_td") + g("rec_td")); if (pos === "QB") return [n(g("pass_yd")), n(g("rush_yd")), `${td}/${n(g("pass_int"))}`]; if (pos === "K") return [`${n(g("fgm"))}/${n(g("fga"))}`, `${n(g("xpm"))}/${n(g("xpa"))}`];
  if (pos === "DEF") return [n(g("pts_allow")), n(g("sack")), n(g("int") + g("fum_rec"))]; return [n(g("rec")), n(g("rec_yd") + g("rush_yd")), td];
}
const tot = (m) => (typeof m.custom_points === "number" ? m.custom_points : m.points), opp = (raw) => (m) => (m.matchup_id == null ? null : raw.find((q) => q.matchup_id === m.matchup_id && q.roster_id !== m.roster_id) || null);
export const results = (raw) => Object.fromEntries(raw.map((m) => { const o = opp(raw)(m); return [String(m.roster_id), [tot(m), o ? o.roster_id : null, o ? tot(o) : null]]; }));
// who is hurt right now: Sleeper sends every player's status along with his projection
export const injuries = (proj) => Object.fromEntries(Object.entries(proj || {}).filter(([, x]) => x.player && x.player.injury_status && (x.player.team || x.team)).map(([id, x]) => [id, x.player.injury_status]));
// If Sleeper's scores for a whole week come back blank although its box scores show the games were played, work the points out from the box scores with the league's own rules.
export function fillBlank(raw, stats, sc) {
  if (!stats || raw.some((m) => tot(m) || Object.values(m.players_points || {}).some((v) => v))) return raw; const pt = (i) => { const s = (stats[i] && stats[i].stats) || {}; return (/^[A-Z]+$/.test(i) ? s.gp : played(s)) ? Math.round(score(s, sc) * 100) / 100 : 0; };
  const out = raw.map((m) => { const P = Object.fromEntries((m.players || []).map((i) => [i, pt(String(i))])); return { ...m, players_points: P, points: Math.round((m.starters || []).reduce((t, i) => t + (P[i] || 0), 0) * 100) / 100 }; }); return out.some((m) => m.points) ? out : raw;
}
export function buildDoc({ w, raw, stats, proj, own, sc, ids, old }) { // "old" fills in a stat line only while its source hasn't answered yet
  const did = maker(ids), d = { w, t: {}, pts: {}, pj: {}, ln: {}, own: {}, n: {}, c: {} }, of = opp(raw);
  for (const m of raw) {
    const o = of(m), pl = (m.players || []).map(String); d.t[String(m.roster_id)] = { p: tot(m), o: o ? o.roster_id : null, st: (m.starters || []).map((x) => (String(x) !== "0" ? did(x) : "")), pl: pl.map(did) };
    for (const i of pl) {
      const k = did(i), def = /^[A-Z]+$/.test(i), q = ids.p[i] || (old && old.n[k]) || ["Player " + i, "", ""], pos = def ? "DEF" : q[1], x = stats && stats[i], z = proj && proj[i], s = (x && x.stats) || {};
      d.pts[k] = (m.players_points || {})[i] ?? 0; d.n[k] = [def && old && old.n[k] ? old.n[k][0] : def && ids.d[i] ? ids.d[i] : q[0], pos, def ? i : (z && z.team) || (x && x.team) || q[2] || ""];
      if (stats) { const L = s.off_snp || s.gp || pos === "K" || pos === "DEF" ? (Object.keys(s).length ? line(s, pos) : "") : ""; if (L) { d.ln[k] = L; d.c[k] = cells(s, pos); } } else if (old && old.ln[k]) { d.ln[k] = old.ln[k]; if (old.c[k]) d.c[k] = old.c[k]; }
      if (proj) { if (z && z.stats && Object.keys(z.stats).length) d.pj[k] = r1(score(z.stats, sc)); } else if (old && old.pj[k] != null) d.pj[k] = old.pj[k];
      if (own) { if (own[i]) d.own[k] = [up(own[i].owned), up(own[i].started)]; } else if (old && old.own[k]) d.own[k] = old.own[k];
    }
  }
  return d;
}
const TM = { WSH: "WAS", LA: "LAR", JAC: "JAX" };
export function games(j) {
  return (j.events || []).map((e) => { const c = Object.fromEntries(e.competitions[0].competitors.map((x) => [x.homeAway, x])), t = e.status.type, ab = (x) => TM[x.team.abbreviation] || x.team.abbreviation, s = { pre: 0, in: 1, post: 2 }[t.state] ?? 0; return [e.date, ab(c.away), ab(c.home), +(c.away.score || 0), +(c.home.score || 0), s, s === 1 ? t.shortDetail : t.name === "STATUS_TBD" ? "TBD" : ""]; }).sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : a[1] < b[1] ? -1 : 1));
}
// Which players have more touchdowns than last time. "seen" keeps the most each has had, so a stat that is corrected and comes back isn't announced twice.
const TDS = ["rec_td", "rush_td", "st_td", "pass_td"], TDD = ["def_td", "def_st_td"];
export function touchdowns(seen, list, stats) {
  const m = { ...seen }, ev = []; for (const i of list) { const s = (stats[i] && stats[i].stats) || {}; for (const k of /^[A-Z]+$/.test(i) ? TDD : TDS) { const v = s[k] || 0, a = i + "." + k, l = s[k + "_lng"] || 0, was = m[a] || [0, 0]; if (v > was[0]) { ev.push({ i, kind: k, yds: v === 1 || l > was[1] ? Math.round(l) : 0 }); m[a] = [v, Math.max(l, was[1])]; } else if (l > was[1]) m[a] = [was[0], l]; } }
  return { m, ev: ev.sort((x, y) => (x.kind === "pass_td") - (y.kind === "pass_td")) };
}
export const venues = (j) => Object.fromEntries((j.events || []).map((e) => { const c = e.competitions[0], h = c.competitors.find((x) => x.homeAway === "home").team.abbreviation; return [TM[h] || h, { name: (c.venue && c.venue.fullName) || "", neutral: !!c.neutralSite }]; }));
// ---- every scoring play in one NFL game, small enough to keep: [away score, home score, quarter, clock, scoring team, kind, scorer, yards, passer] ----
export function scoring(ev, sum) {
  const c = ev.competitions[0], ab = (x) => TM[x] || x, side = (h) => ab(c.competitors.find((x) => x.homeAway === h).team.abbreviation), s = [];
  for (const p of (sum && sum.scoringPlays) || []) {
    const t = String(p.text || "").replace(/\s+/g, " ").trim(), ty = String((p.type && p.type.text) || ""), row = (k, who, yds, from = "") => s.push([p.awayScore, p.homeScore, p.period.number, p.clock.displayValue, ab(p.team.abbreviation), k, who, +yds || 0, from]); let m;
    if ((m = /^(.+?) (\d+) (?:Yds?|Yards?) Field Goal/i.exec(t))) row("fg", m[1], m[2]); else if (/safety/i.test(ty) || /safety/i.test(t.split("(")[0])) row("sf", "", 0);
    else if ((m = /^(.+?) (-?\d+) (?:Yds?|Yards?) pass from (.+?)(?: \(|$)/i.exec(t))) row("rec_td", m[1], m[2], m[3].trim()); else if ((m = /^(.+?) (\d+) (?:Yds?|Yards?) (?:Interception|Fumble) Re(?:turn|covery)/i.exec(t)) || (/interception|fumble/i.test(ty + t) && (m = /^(.+?) (\d+) (?:Yds?|Yards?)/i.exec(t)))) row("def_td", m[1], m[2]);
    else if (/kick|punt|block|field goal/i.test(ty + " " + t.split("(")[0]) && (m = /^(.+?) (\d+) (?:Yds?|Yards?)/i.exec(t))) row("st_td", m[1], m[2]); else if ((m = /^(.+?) (-?\d+) (?:Yds?|Yards?) (?:Rush|Run)/i.exec(t))) row("rush_td", m[1], m[2]); else if ((m = /^(?:\(.*?\) )?([A-Z]\.[A-Z][\w'’-]+) .*?for (-?\d+) yards?, TOUCHDOWN/.exec(t)) && !/ pass /.test(t.split("TOUCHDOWN")[0])) row("rush_td", m[1], m[2]); else if (/interception|fumble/i.test(ty + t)) row("def_td", (/^(.+?) (?:Interception|Fumble)/i.exec(t) || ["", ""])[1], 0); else row("td", (/^(.+?) \d/.exec(t) || ["", ""])[1], 0);
  }
  return { id: ev.id, d: ev.date, a: side("away"), h: side("home"), v: (c.venue && c.venue.fullName) || "", ...(c.neutralSite ? { n: 1 } : {}), f: ev.status.type.state === "post" ? 1 : 0, s };
}
// ---- this week's line for every player whose game has started, in the shape the saved game logs use ----
const NS = ["pass_cmp", "pass_att", "pass_yd", "pass_td", "pass_int", "rush_att", "rush_yd", "rush_td", "rec_tgt", "rec", "rec_yd", "rec_td", "fgm", "fga", "xpm"];
export const played = (s) => !!(s.off_snp || (s.gp && (s.snp || s.st_snp || NS.some((k) => s[k]))));
export function weekLog({ stats, sched, sc, raw }) {
  const T = {}, P = {}, out = {}; for (const g of sched || []) { T[g[1]] = [g[2], g[5]]; T[g[2]] = [g[1], g[5]]; } for (const m of raw || []) Object.assign(P, m.players_points || {});
  for (const [i, x] of Object.entries(stats || {})) {
    const def = /^[A-Z]{2,3}$/.test(i), s = (x && x.stats) || {}; if (!def && !/^\d+$/.test(i)) continue; const t = TM[x.team] || x.team || (def ? i : ""), g = T[t]; if (!g || !g[1] || !(def ? s.gp : played(s))) continue;
    const a = NS.map((k) => (s[k] ? String(r1(s[k])) : "")); while (a.length && !a[a.length - 1]) a.pop(); const sn = s.off_snp && s.tm_off_snp ? Math.round((100 * s.off_snp) / s.tm_off_snp) : "";
    out[i] = [g[0], Math.round((typeof P[i] === "number" ? P[i] : score(s, sc)) * 100) / 100, sn, a.join(","), g[1], def ? "DEF" : (x.player && x.player.position) || ""];
  }
  return out;
}
