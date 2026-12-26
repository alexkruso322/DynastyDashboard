// Saves a snapshot of real team totals, so the progression chart fills in even when nobody has the page open.
// Usage: node scripts/record.mjs <output folder> [--force]
import { mkdir, readFile, writeFile } from "node:fs/promises"; import { CONFIG } from "../live/js/config.js"; import { gameWindow } from "../live/js/windows.js"; import { teamTotal } from "../live/js/compute.js"; import { Sleeper } from "../live/js/sleeper.js";
const out = process.argv[2] || "data", force = process.argv.includes("--force"); if (!force && !gameWindow().active) { console.log("No games on. Nothing to record."); process.exit(0); }
const api = new Sleeper({ api: CONFIG.api, leagueId: CONFIG.leagueId }), st = await api.request("/state/nfl"); if (st.season_type !== "regular") { console.log("Not in season."); process.exit(0); }
const raw = await api.matchups(st.week), tot = Object.fromEntries(raw.map((m) => [m.roster_id, teamTotal(m)])); if (!Object.values(tot).some((v) => v)) { console.log("No points yet."); process.exit(0); }
const dir = `${out}/${st.season}`, file = `${dir}/week-${st.week}.json`; let doc = { season: st.season, week: st.week, snaps: [] }; try { doc = JSON.parse(await readFile(file, "utf8")); } catch (e) { if (e.code !== "ENOENT") throw e; }
const last = doc.snaps[doc.snaps.length - 1]; if (last && JSON.stringify(last.tot) === JSON.stringify(tot)) { console.log("No change."); process.exit(0); }
doc.snaps.push({ t: Date.now(), tot }); await mkdir(dir, { recursive: true }); await writeFile(file, JSON.stringify(doc)); console.log(`Recorded week ${st.week}, snapshot ${doc.snaps.length}`);
