// Keeps this week's scores live. Real numbers only: points come from Sleeper, game clocks from ESPN's public scoreboard.
// If a source stops answering, the last real numbers stay up and the badge in the header says so.
import { CONFIG } from "./live/js/config.js"; import { Store } from "./live/js/store.js"; import { Sleeper } from "./live/js/sleeper.js"; import { Engine } from "./live/js/engine.js?r=2";
import { buildDoc, fillBlank, injuries, results, games, maker, touchdowns, venues, scoring, weekLog } from "./live-data.js?v=1970b1a8f2w16"; import { leagueDocs, moves } from "./live-league.js?v=1970b1a8f2w16";
const D = window.DDSITE, C = "https://api.sleeper.com", ESPN = "https://site.web.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard", POS = ["QB", "RB", "WR", "TE", "K", "DEF"].map((p) => "position%5B%5D=" + p).join("&");
const store = new Store(), client = new Sleeper({ api: CONFIG.api, leagueId: CONFIG.leagueId, ttl: CONFIG.ttl, store });
class E2 extends Engine { async loadPlayers() {} } // the dashboard already has the names it needs
const eng = new E2({ cfg: CONFIG, client, store, providers: null }), S = eng.s, X = { stats: {}, proj: {}, own: {}, sched: {}, br: null, at: {}, bad: {} };
let base = null, ids = null, first = null, lastDoc = "", lastIdx = "", lastW = 0, hot = { t: 0, p: {}, r: {} }, wide = false;
const json = async (u) => { const c = new AbortController(), t = setTimeout(() => c.abort(), 15e3); try { const r = await fetch(u, { signal: c.signal }); if (!r.ok) throw new Error("HTTP " + r.status); return await r.json(); } finally { clearTimeout(t); } };
const by = (a) => { if (!Array.isArray(a)) throw new Error("bad answer"); return Object.fromEntries(a.map((x) => [x.player_id, x])); };
async function every(k, ms, fn) { if (Date.now() - (X.at[k] || 0) < ms) return false; X.at[k] = Date.now(); try { await fn(); delete X.bad[k]; return true; } catch (e) { X.bad[k] = Date.now(); X.at[k] = Date.now() - ms + Math.min(ms, 30e3); return false; } }
const sameSeason = () => base && String(S.season) === String(base.season);
const stats = async (w) => (X.stats[w] = by(await json(`${C}/stats/nfl/${S.season}/${w}?season_type=regular`))), proj = async (w) => (X.proj[w] = by(await json(`${C}/projections/nfl/${S.season}/${w}?season_type=regular&${POS}`))), own = async (w) => (X.own[w] = await json(`${C}/players/nfl/research/regular/${S.season}/${w}?league_type=${S.base.league.settings.type ?? 0}`));
const sched = async (w) => { const j = await json(`${ESPN}?seasontype=2&week=${w}&dates=${S.season}`), g = games(j); if (g.length) X.sched[w] = g; X.venue = { ...X.venue, [w]: venues(j) }; };
// ---- scoring plays for the Scores button. Finished games come saved with the site; only newer ones are asked for, when the button is pressed. ----
const PL = {};
D.plays = async (w, saved) => {
  const have = new Map((saved || []).filter((g) => g.f).map((g) => [g.id, g])), j = await json(`${ESPN}?seasontype=2&week=${w}&dates=${base.season}`), out = [], todo = [];
  for (const e of j.events || []) { if (have.has(e.id)) out.push(have.get(e.id)); else if (e.status.type.state !== "pre") { const c = PL[e.id]; if (c && (c.g.f || Date.now() - c.t < 25e3)) out.push(c.g); else todo.push(e); } }
  const one = async () => { for (let e; (e = todo.shift()); ) { try { const g = scoring(e, await json(ESPN.replace("scoreboard", "summary?event=" + e.id))); PL[e.id] = { t: Date.now(), g }; out.push(g); } catch (x) { if (PL[e.id]) out.push(PL[e.id].g); } } }; await Promise.all([one(), one(), one(), one()]); return out;
};
// ---- tell the page when a starter has scored a touchdown. The first look, or one after a long gap, only sets the count. ----
let seen = null;
function tds(w) {
  if (!S.raw || !ids || !X.stats[w]) return; const now = Date.now(), ok = seen && seen.w === w && now - seen.t < 6 * 60e3, mk = maker(ids), l = [...new Set(S.raw.flatMap((m) => (m.starters || []).map(String)))].filter((i) => i !== "0"), r = touchdowns(seen && seen.w === w ? seen.m : {}, l, X.stats[w]); seen = { w, t: now, m: r.m };
  if (ok && r.ev.length < 16) r.ev.forEach((e) => window.dispatchEvent(new CustomEvent("dd-td", { detail: { id: mk(e.i), kind: e.kind, yds: e.yds } })));
}
// ---- is it snowing or raining in Chicago? The airports' own reports first, a forecast service's current reading second; neither answering means no guess. ----
const WET = (t) => { t = String(t || "").toLowerCase().split(/ and |,|;/).filter((x) => !/vicinity/.test(x)).join(" "); return /snow|flurr|blizzard|wintry/.test(t) ? "snow" : /rain|drizzle|shower|thunder/.test(t) ? "rain" : ""; };
export const wxCode = (c) => ((c >= 71 && c <= 77) || c === 85 || c === 86 ? "snow" : (c >= 51 && c <= 67) || (c >= 80 && c <= 82) || c >= 95 ? "rain" : ""), wxText = WET;
async function weather() {
  for (const st of ["KMDW", "KORD"]) { try { const p = (await json(`https://api.weather.gov/stations/${st}/observations/latest`)).properties, at = Date.parse(p.timestamp), t = p.textDescription || (p.presentWeather || []).map((x) => x.weather).join(" "); if (t && Date.now() - at < 100 * 60e3) return { k: WET(t), t, by: "National Weather Service", at: Date.now() }; } catch (e) {} }
  const c = (await json("https://api.open-meteo.com/v1/forecast?latitude=41.88&longitude=-87.63&current=weather_code")).current; if (!c || typeof c.weather_code !== "number") throw new Error("no weather"); return { k: wxCode(c.weather_code), t: "", by: "Open-Meteo", at: Date.now() };
}
async function wxTick() { if (document.hidden && window.DDWX) return; try { const w = await weather(); window.DDWX = w; D.live.wx = w.at; window.dispatchEvent(new CustomEvent("dd-wx", { detail: w })); window.dispatchEvent(new Event("dd-status")); } catch (e) { console.warn("Chicago weather unavailable"); } }
wxTick(); setInterval(wxTick, 15 * 60e3); document.addEventListener("visibilitychange", () => { if (!document.hidden && (!window.DDWX || Date.now() - window.DDWX.at > 15 * 60e3)) wxTick(); });
let lastLog = ""; // this week inside every player profile: points, stat line, season total and rank
function log() { const w = S.week; if (!S.raw || S.fromCache || !X.stats[w] || !sameSeason()) return; const p = weekLog({ stats: X.stats[w], sched: X.sched[w] || base.sched[w], sc: S.base.league.scoring_settings, raw: S.raw }), j = w + JSON.stringify(p); if (j === lastLog) return; lastLog = j; window.DDLIVE = { w, s: Object.keys(p).length > 0, p }; window.dispatchEvent(new Event("dd-live")); }
const soon = (w) => (X.sched[w] || (base && base.sched[w]) || []).some((g) => { const d = Date.parse(g[0]) - Date.now(); return g[5] !== 2 && d < 2 * 3600e3 && d > -5 * 3600e3; }); // around kickoff, when teams name who is out
async function sides() { // everything except the points themselves
  if (!S.week || !sameSeason()) return; const w = S.week, on = eng.mode() === "active";
  const r = await Promise.all([every("sched" + w, on ? 30e3 : 5 * 60e3, () => sched(w)), every("stats" + w, on ? 60e3 : 10 * 60e3, () => stats(w)), every("proj" + w, soon(w) ? 5 * 60e3 : 15 * 60e3, () => proj(w)), every("own" + w, 30 * 60e3, () => own(w)),
    every("br", 10 * 60e3, async () => { const [a, b] = await Promise.all([client.request(`/league/${CONFIG.leagueId}/winners_bracket`), client.request(`/league/${CONFIG.leagueId}/losers_bracket`)]); X.br = { w: a, l: b }; })]);
  if (r[0] || r[1]) log(); if (r.some(Boolean)) push(); if (r[1]) tds(w);
  if (await every("later" + w, 6 * 3600e3, async () => { for (let k = w + 1; k <= 18; k++) await sched(k); })) push(); // kickoff times still to come
  await leaguePart().catch((e) => console.error("league", e));
}
const menuOpen = () => document.querySelector("#team .mt-pop:not([hidden]),#lgview .mt-pop:not([hidden])") || (document.activeElement && document.activeElement.matches("#team input,#team textarea,#lgview input"));
let later = 0, LB = null, lastLg = {};
async function leaguePart() { // rosters, records, picks and this week's moves
  if (!S.base || !ids || !sameSeason()) return; if (!LB) LB = Object.fromEntries(await Promise.all(["rosters", "main", "lottery", "schedule"].map(async (k) => [k, await D.file("league." + k)])));
  await every("traded", 10 * 60e3, async () => { X.traded = await client.request(`/league/${CONFIG.leagueId}/traded_picks`); }); await every("moves", 10 * 60e3, async () => { X.moves = await Promise.all([...new Set([S.week - 1, S.week, S.nflWeek || S.week])].filter((w) => w > 0).map((w) => client.request(`/league/${CONFIG.leagueId}/transactions/${w}`))); X.movesW = S.week; });
  if (!X.traded) return; if (menuOpen()) { setTimeout(leaguePart, 2e3); return; }
  const st = LB.schedule.playoffStart, weeks = Object.fromEntries(Object.entries(eng.weeks).filter(([w, v]) => +w >= st && +w < S.week && v.raw).map(([w, v]) => [w, v.raw])), at = S.lastOk, out = leagueDocs({ base: LB.rosters, main: LB.main, lottery: LB.lottery, schedule: LB.schedule, rosters: S.base.rosters, users: S.base.users, league: S.base.league, traded: X.traded, ids, winners: X.br && X.br.w, weeks, updated: LB.rosters.updated });
  const y = scrollY; for (const [k, v] of Object.entries(out)) { const j = JSON.stringify(v); if (lastLg[k] === undefined) lastLg[k] = JSON.stringify(LB[k.slice(7)]); if (j !== lastLg[k]) { lastLg[k] = j; D.emit(k, v); } } if (scrollY !== y) scrollTo(0, y);
  D.live.league = S.baseStale ? D.live.league : at; D.live.noValue = out["league/rosters"].teams.flatMap((t) => t.players.filter((p) => !p[7] && !["K", "DEF"].includes(p[3])).map((p) => p[2])); window.dispatchEvent(new Event("dd-status"));
}
async function push() {
  if (!S.raw || !S.week || S.fromCache || !sameSeason() || !ids) return; if (menuOpen()) { clearTimeout(later); later = setTimeout(push, 1500); return; } // never redraw under an open menu
  const w = S.week, sc = S.base.league.scoring_settings, raw = fillBlank(S.raw, X.stats[w], sc), need = raw.some((m) => (m.players || []).some((id) => !/^[A-Z]+$/.test(id) && !ids.p[id]));
  if (need && !wide) { wide = true; client.players().then((r) => { ids.p = { ...ids.p, ...Object.fromEntries(Object.entries(r.data).map(([k, v]) => [k, v.slice(0, 3)])) }; push(); }, () => { setTimeout(() => (wide = false), 5 * 60e3); }); }
  const old = first && first.w === w ? first : null, doc = buildDoc({ w, raw, stats: X.stats[w], proj: X.proj[w], own: X.own[w], sc, ids, old }); if (X.proj[w]) doc.inj = injuries(X.proj[w]);
  const res = { ...base.res, [w]: results(raw) }; for (const [k, v] of Object.entries(eng.weeks)) if (+k < w && v.raw) res[k] = results(v.raw);
  const br = X.br || base.br, idx = { ...base, cur: w, res, br, venue: (X.venue || {})[w], sched: { ...base.sched, ...X.sched }, proster: [...new Set((br.w || []).flatMap((m) => [m.t1, m.t2]).filter(Number.isInteger))].sort((a, b) => a - b), updated: new Date(S.lastOk).toISOString() };
  const a = JSON.stringify(doc), b = JSON.stringify({ ...idx, updated: 0 }), y = scrollY; D.put("weekly/w" + w, doc);
  const act = document.activeElement, sel = act && act.closest && act.closest("#team,#lgview") ? path(act) : null;
  if (a !== lastDoc) { lastDoc = a; D.emit("weekly/w" + w, doc); } if (b !== lastIdx) { lastIdx = b; D.emit("weekly/idx", idx); }
  if (lastW && lastW !== w) { const z = lastW; pastDoc(z).then((v) => v && D.emit("weekly/w" + z, v), () => {}); } lastW = w; // the week rolled over while the page was open: swap in the final numbers
  if (scrollY !== y) scrollTo(0, y); if (sel) { const e = document.querySelector(sel); if (e) e.focus({ preventScroll: true }); } mark();
}
const path = (e) => { for (const k of ["data-sub", "data-wk", "data-pop", "data-mg", "data-lgtab", "data-lgw", "data-lgm", "data-nfl"]) if (e.hasAttribute(k)) return `#${e.closest("#team,#lgview").id} [${k}="${CSS.escape(e.getAttribute(k))}"]`; return null; };
// a finished week that ended after the site was last built
async function pastDoc(w) { if (!base || !S.week || w < base.cur || w >= S.week || !sameSeason()) return undefined; const r = await client.pastWeek(w); await Promise.all([stats(w), proj(w), own(w)].map((x) => x.catch(() => 0))); return buildDoc({ w, raw: r.data, stats: X.stats[w], proj: X.proj[w], own: X.own[w], sc: S.base.league.scoring_settings, ids }); }
D.onRead(async (p) => { const t = /^txns\/(\d{4})$/.exec(p); if (t && base && t[1] === String(base.season)) { for (let i = 0; i < 20 && !X.moves && !X.bad.moves; i++) await new Promise((r) => setTimeout(r, 250)); return X.moves ? moves(await D.file("txns." + t[1]), X.moves, ids) : undefined; } const m = /^weekly\/w(\d+)$/.exec(p); return m ? pastDoc(+m[1]) : undefined; });
// ---- the short highlight when a score moves ----
function mark() {
  if (Date.now() - hot.t > 14e3) return; const say = (d) => `${d > 0 ? "+" : "−"}${Math.abs(d).toFixed(2).replace(/0$/, "")}`;
  for (const [id, d] of Object.entries(hot.p)) document.querySelectorAll(`#team [data-nfl="p:${CSS.escape(id)}"] .mt-rv,#lgview [data-nfl="p:${CSS.escape(id)}"] .mt-rv`).forEach((e) => { e.classList.add("lv-hot", d > 0 ? "up" : "dn"); e.dataset.d = say(d); });
  const now = new Set(S.teams.filter((t) => hot.r[t.rid] && t.total != null).map((t) => t.total.toFixed(2))); document.querySelectorAll("#team .mt-side2 strong,#team .mg-t strong,#lgview .gm-b strong,#lgview .gm-off strong").forEach((e) => now.has(e.textContent) && e.classList.add("lv-hot"));
}
setInterval(() => { if (hot.t && Date.now() - hot.t > 14e3) { hot.t = 0; document.querySelectorAll(".lv-hot").forEach((e) => { e.classList.remove("lv-hot", "up", "dn"); delete e.dataset.d; }); } }, 1e3);
// ---- the badge ----
const at = (t) => new Date(t).toLocaleTimeString([], { hour: "numeric", minute: "2-digit", second: "2-digit" });
function badge() {
  const el = document.getElementById("livebar"); if (!el) return; const h = eng.health(), n = S.nextAt ? Math.max(0, Math.ceil((S.nextAt - Date.now()) / 1e3)) : null;
  const extra = Object.keys(X.bad).length ? ` Not answering right now: ${[...new Set(Object.keys(X.bad).map((k) => (k.startsWith("sched") ? "game clocks" : k.startsWith("stats") ? "player stat lines" : k.startsWith("proj") ? "projections" : k.startsWith("own") ? "roster percentages" : k === "traded" || k === "moves" ? "trades and pickups" : "the bracket")))].join(", ")}.` : "";
  const c = `lv-${h.id}`, txt = base && S.season && !sameSeason() ? "Season over" : h.text, sub = S.lastOk ? at(S.lastOk) : S.fromCache ? "Saved scores" : "", tip = `${S.lastOk ? `Scores from Sleeper at ${at(S.lastOk)}.` : "Scores haven't loaded yet."}${n != null ? ` Next check in ${n > 90 ? Math.round(n / 60) + " min" : n + "s"}.` : ""}${S.error ? ` ${S.error.message}.` : ""}${extra}`;
  if (!el.firstChild) { el.innerHTML = `<i></i><b></b><span></span><button type="button" aria-label="Refresh scores"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8 8 0 1 0-2.300 6.300M20 4v7h-7"/></svg></button>`; el.querySelector("button").onclick = async (e) => { e.currentTarget.classList.add("spin"); X.at = {}; await eng.refresh(true); await sides(); window.dispatchEvent(new Event("dd-status")); const b = el.querySelector("button"); if (b) b.classList.remove("spin"); }; }
  if (el.className !== c) el.className = c; if (el.title !== tip) el.title = tip; const [b, s] = [el.children[1], el.children[2]]; if (b.textContent !== txt) b.textContent = txt; if (s.textContent !== sub) s.textContent = sub;
}
eng.addEventListener("update", () => { if (S.lastOk && S.changed.at === S.lastOk && S.changed.at !== hot.t && (Object.keys(S.changed.players).length || Object.keys(S.changed.teams).length)) { const mk = ids && maker(ids); hot = { t: S.changed.at, p: Object.fromEntries(Object.entries(S.changed.players).map(([k, v]) => [mk ? mk(k) : k, v])), r: S.changed.teams }; if (seen && Object.values(S.changed.players).some((d) => d >= 3.5) && Date.now() - (X.at["stats" + S.week] || 0) > 12e3) { X.at["stats" + S.week] = 0; setTimeout(sides, 1500); } } log(); push(); badge(); if (S.lastOk) D.live.scores = S.lastOk; });
const past = eng.week.bind(eng); eng.week = async (w) => { const v = await past(w); if (!v.raw && w !== S.week) { try { v.raw = (await client.pastWeek(w)).data; } catch { /* keep the saved result */ } } return v; }; eng.addEventListener("update", () => { if (eng.histDone && !eng.told) { eng.told = true; push(); } });
setInterval(badge, 1e3); setInterval(() => { if (!document.hidden || eng.mode() === "active") sides(); }, 10e3);
(async () => { badge(); try { [base, ids] = await Promise.all([D.file("weekly.idx"), D.file("_ids")]); first = await D.file("weekly.w" + base.cur); } catch (e) { console.error("live", e); } await eng.start(); await sides(); push(); })();
window.ddLive = { eng, X, push, tds };
