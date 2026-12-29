// Made-up numbers here are for testing the code only.
import test from "node:test"; import assert from "node:assert/strict"; import { line, cells, score, buildDoc, fillBlank, results, games, touchdowns, venues, weekLog } from "./live-data.js";
test("stat lines", () => { assert.equal(line({ pass_att: 28, pass_cmp: 17, pass_yd: 1200, pass_td: 1, rush_att: 2, rush_yd: 6 }, "QB"), "17/28, 1,200 yds, 1 TD · 2 car, 6 rush yds"); assert.equal(line({ rush_att: 14, rush_yd: 54, rec: 1, rec_yd: 8 }, "RB"), "14 car, 54 yds · 1 rec, 8 yds"); assert.equal(line({ rec_tgt: 3 }, "WR"), "0 rec, 0 yds"); assert.equal(line({ pts_allow: 13, sack: 1 }, "DEF"), "13 pts allowed, 1 sack"); assert.deepEqual(cells({ rec: 2, rec_yd: 16, rec_td: 1 }, "TE"), ["2", "16", "1"]); });
test("no stats yet means no stat line", () => { const raw = [{ roster_id: 1, matchup_id: 1, points: 0, players: ["9"], starters: ["9"], players_points: { 9: 0 } }, { roster_id: 2, matchup_id: 1, points: 5, custom_points: 6, players: [], starters: [] }], ids = { p: { 9: ["A B", "WR", "KC"] }, k: {}, d: {} }; const d = buildDoc({ w: 1, raw, stats: {}, proj: { 9: { stats: { rec: 2 } } }, own: {}, sc: { rec: 0.5 }, ids }); assert.deepEqual(d.ln, {}); assert.equal(d.pj[9], 1); assert.deepEqual(results(raw)[1], [0, 2, 6]); });
test("blank scores are worked out from the box scores, and only then", () => {
  const raw = (p, a) => [{ roster_id: 1, points: p, players: ["9", "8"], starters: ["9"], players_points: a }], st = { 9: { stats: { gp: 1, rec: 4, rec_yd: 50 } }, 8: { stats: { gp: 1, rec: 2 } } }, sc = { rec: 0.5, rec_yd: 0.1 }, r = fillBlank(raw(0, {}), st, sc)[0];
  assert.equal(r.points, 7); assert.deepEqual(r.players_points, { 9: 7, 8: 1 }); const ok = raw(3, { 9: 3 }), none = raw(0, {}); assert.equal(fillBlank(ok, st, sc), ok); assert.equal(fillBlank(none, { 9: { stats: { pos_rank_std: 999 } } }, sc), none); assert.equal(fillBlank(none, undefined, sc), none);
});
test("scoring", () => assert.equal(score({ rec: 4, rec_yd: 50 }, { rec: 0.5, rec_yd: 0.1 }), 7));
test("game states", () => assert.deepEqual(games({ events: [{ date: "2026-12-26T18:00Z", status: { type: { state: "in", shortDetail: "5:00 - 2nd" } }, competitions: [{ competitors: [{ homeAway: "home", score: "7", team: { abbreviation: "WSH" } }, { homeAway: "away", score: "3", team: { abbreviation: "PHI" } }] }] }] })[0], ["2026-12-26T18:00Z", "PHI", "WAS", 3, 7, 1, "5:00 - 2nd"]));
test("a touchdown is announced once, with its length when that is certain", () => {
  let r = touchdowns({}, ["1", "DET"], { 1: { stats: { rec_td: 1, rec_td_lng: 14 } } }); assert.deepEqual(r.ev, [{ i: "1", kind: "rec_td", yds: 14 }]);
  assert.equal(touchdowns(r.m, ["1"], { 1: { stats: { rec_td: 1, rec_td_lng: 14 } } }).ev.length, 0);
  const fix = touchdowns(r.m, ["1"], { 1: { stats: {} } }); assert.equal(fix.ev.length, 0); assert.equal(touchdowns(fix.m, ["1"], { 1: { stats: { rec_td: 1, rec_td_lng: 14 } } }).ev.length, 0);
  assert.equal(touchdowns(r.m, ["1"], { 1: { stats: { rec_td: 2, rec_td_lng: 14 } } }).ev[0].yds, 0); assert.equal(touchdowns(r.m, ["1"], { 1: { stats: { rec_td: 2, rec_td_lng: 60 } } }).ev[0].yds, 60);
  assert.deepEqual(touchdowns({}, ["DET"], { DET: { stats: { def_td: 1 } } }).ev, [{ i: "DET", kind: "def_td", yds: 0 }]);
});
test("where a game is played", () => assert.deepEqual(venues({ events: [{ competitions: [{ venue: { fullName: "Lucas Oil Stadium" }, neutralSite: false, competitors: [{ homeAway: "home", team: { abbreviation: "IND" } }] }] }] }), { IND: { name: "Lucas Oil Stadium", neutral: false } }));

test("this week's line in a player's game log", () => {
  const sched = [["2026-12-26T18:00Z", "WAS", "MIN", 3, 7, 1, "5:00 - 2nd"], ["2026-12-27T18:00Z", "KC", "DEN", 0, 0, 0, ""]], stats = { 9: { team: "WAS", player: { position: "RB" }, stats: { gp: 1, off_snp: 10, tm_off_snp: 20, rush_att: 4, rush_yd: 30 } }, 8: { team: "KC", player: { position: "WR" }, stats: { gp: 1, rec: 1 } } };
  const r = weekLog({ stats, sched, sc: { rush_yd: 0.1 }, raw: [{ players_points: { 9: 3.4 } }] }); assert.equal(r[9][0], "MIN"); assert.equal(r[9][1], 3.4); assert.equal(r[9][2], 50); assert.equal(r[8], undefined);
  assert.equal(weekLog({ stats, sched, sc: { rush_yd: 0.1 }, raw: [] })[9][1], 3);
});
