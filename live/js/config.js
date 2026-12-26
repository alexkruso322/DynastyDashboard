// Everything you might want to change lives here.
export const CONFIG = {
  leagueId: "1356456985964331008",
  myRosterId: 10,                 // the team the page opens on
  api: "https://api.sleeper.app/v1",
  poll: { active: 15e3, near: 60e3, idle: 5 * 60e3, hidden: 60e3, maxBackoff: 2 * 60e3 },
  ttl: { state: 10 * 60e3, league: 10 * 60e3, players: 24 * 3600e3, pastWeek: 24 * 3600e3 },
  staleAfter: { active: 60e3, idle: 15 * 60e3 }, // when the page starts warning that scores are old
  recorderUrl: "",                // optional: folder of recorded snapshots. Blank = worked out from a GitHub Pages address
};
