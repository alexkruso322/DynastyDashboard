// node tools/players.mjs <Sleeper's full player list, from https://api.sleeper.app/v1/players/nfl> <output file>
import { readFileSync, writeFileSync } from "node:fs"; import { slimPlayers } from "../live/js/sleeper.js";
const s = slimPlayers(JSON.parse(readFileSync(process.argv[2]))); writeFileSync(process.argv[3], JSON.stringify(Object.fromEntries(Object.entries(s).filter(([k]) => /^\d+$/.test(k)).map(([k, v]) => [k, v.slice(0, 3)]))));
