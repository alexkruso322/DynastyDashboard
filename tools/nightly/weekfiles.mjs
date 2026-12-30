// Saves this season's finished weeks in the shape the dashboard keeps them: scores and stat lines, moves, scoring plays and
// season totals. They go in "extra" on the auto-data branch and are folded into the site and the private dashboard when those are built.
import fs from "fs"; import { buildDoc, results, games, scoring, injuries } from "../live-data.js"; import { moves } from "../live-league.js";
const [site, out] = process.argv.slice(2), J = (f) => JSON.parse(fs.readFileSync(`${site}/data/${f}.json`)), LG = "1356456985964331008", A = "https://api.sleeper.app/v1", C = "https://api.sleeper.com", ESPN = "https://site.web.api.espn.com/apis/site/v2/sports/football/nfl";
const get = async (u) => { for (let i = 0; ; i++) { try { const r = await fetch(u); if (!r.ok) throw new Error(`HTTP ${r.status} ${u}`); return await r.json(); } catch (e) { if (i === 2) throw e; await new Promise((s) => setTimeout(s, 3000 * (i + 1))); } } };
fs.mkdirSync(out, { recursive: true }); const save = (n, v) => fs.writeFileSync(`${out}/${n}.json`, JSON.stringify(v)), by = (a) => Object.fromEntries(a.map((x) => [x.player_id, x]));
const base = J("weekly.idx"), Y = base.season, ids = JSON.parse(fs.readFileSync(fs.existsSync(`${site}/../out/_ids.json`) ? `${site}/../out/_ids.json` : `${site}/data/_ids.json`)), lg = await get(`${A}/league/${LG}`), sc = lg.scoring_settings, st = await get(`${A}/state/nfl`);
if (+st.season !== +Y) { console.log("new season: nothing saved"); process.exit(0); }
const shown = Math.min(+st.display_week || +st.week, 17), sched = { ...base.sched }, res = { ...base.res }, stats = {}, agg = {}, POS = ["QB", "RB", "WR", "TE", "K", "DEF"].map((p) => "position%5B%5D=" + p).join("&");
for (let w = Math.max(1, +base.cur - 1); w <= 18; w++) { const g = games(await get(`${ESPN}/scoreboard?seasontype=2&week=${w}&dates=${Y}`)); if (g.length) sched[w] = g; }
for (let w = Math.max(1, +base.cur - 1); w <= shown; w++) {
  const raw = await get(`${A}/league/${LG}/matchups/${w}`), [s, p, o] = await Promise.all([get(`${C}/stats/nfl/${Y}/${w}?season_type=regular`).then(by), get(`${C}/projections/nfl/${Y}/${w}?season_type=regular&${POS}`).then(by), get(`${C}/players/nfl/research/regular/${Y}/${w}?league_type=${lg.settings.type ?? 0}`)]);
  const d = buildDoc({ w, raw, stats: s, proj: p, own: o, sc, ids }); if (w === shown) d.inj = injuries(p); save(`weekly.w${w}`, d); res[w] = results(raw);
  const j = await get(`${ESPN}/scoreboard?seasontype=2&week=${w}&dates=${Y}`), G = []; for (const e of j.events || []) if (e.status.type.state === "post") G.push(scoring(e, await get(`${ESPN}/summary?event=${e.id}`))); if (G.length) save(`tds.w${w}`, { g: G });
}
const [bw, bl] = await Promise.all([get(`${A}/league/${LG}/winners_bracket`), get(`${A}/league/${LG}/losers_bracket`)]);
save("weekly.idx", { ...base, cur: shown, res, br: { w: bw, l: bl }, sched, proster: [...new Set(bw.flatMap((m) => [m.t1, m.t2]).filter(Number.isInteger))].sort((a, b) => a - b), updated: new Date().toISOString() });
const T = []; for (let w = Math.max(1, +base.cur - 2); w <= 18; w++) T.push((await get(`${A}/league/${LG}/transactions/${w}`)) || []); save(`txns.${Y}`, moves(J(`txns.${Y}`), T, ids));
// season totals for every player, week by week, for the rookie class pages
const K = [...new Set(["gp", "pass_cmp", "pass_att", "pass_yd", "pass_td", "pass_int", "rush_att", "rush_yd", "rush_td", "rec_tgt", "rec", "rec_yd", "rec_td", ...Object.keys(sc).filter((k) => sc[k])])], done = Object.keys(sched).map(Number).filter((w) => w <= 18 && sched[w].length && sched[w].every((g) => g[5] === 2)), thru = Math.max(0, ...done), rows = {};
for (let w = 1; w <= thru; w++) for (const x of await get(`${C}/stats/nfl/${Y}/${w}?season_type=regular`)) { const s = x.stats || {}, pos = x.player && x.player.position; if (!s.gp || !["QB", "RB", "WR", "TE", "FB"].includes(pos)) continue; (rows[x.player_id] = rows[x.player_id] || { pos, w: {} }).w[w] = [x.team || (x.player && x.player.team) || "", ...K.map((k) => s[k] || 0)]; }
for (const r of Object.values(rows)) for (const v of Object.values(r.w)) while (v.length > 2 && !v[v.length - 1]) v.pop();
save("season", { y: Y, thru, keys: K, p: rows }); console.log(`weeks saved through ${shown}, season totals through week ${thru}, ${Object.keys(rows).length} players`);
