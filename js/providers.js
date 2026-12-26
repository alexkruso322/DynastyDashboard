// Plug-in points for data Sleeper's API doesn't give us. Nothing is connected yet, so the page says "not available" and shows no estimates.
//
// To add a source, write an object like this and register it in app.js:
//   { id: "my-feed", provides: ["clock"], every: 30e3, async poll({ season, week, teams, players, signal }) { return { clock: {...} } } }
//
// What each kind returns:
//   clock        { KC: { state: "pre"|"live"|"final", text: "3rd 8:42", opp: "@ DEN", kickoff: ms } }     keyed by NFL team
//   plays        [ { id, at: ms, team: "KC", players: ["4046"], text: "..." } ]                          newest first
//   projections  { "4046": 21.4 }                                                                       final points, keyed by Sleeper player id
//   winProb      { 10: 0.42, 7: 0.58 }                                                                  0 to 1, keyed by roster id
// If the page has a content security policy, add the new address to connect-src in index.html.
export const KINDS = { clock: "Game clocks", plays: "Play-by-play", projections: "Projections", winProb: "Win probability" };
export class Providers {
  constructor(list = []) { this.list = []; this.data = {}; this.info = {}; list.forEach((p) => this.register(p)); }
  register(p) { if (!p.id || !Array.isArray(p.provides) || typeof p.poll !== "function") throw new Error("A provider needs id, provides and poll()"); if (p.provides.some((k) => !KINDS[k])) throw new Error(`Unknown kind in ${p.id}`); this.list.push({ every: 30e3, next: 0, ...p }); }
  status(kind) { const p = this.list.find((x) => x.provides.includes(kind)); return !p ? "none" : !this.info[p.id] ? "waiting" : this.info[p.id].error ? (this.data[kind] ? "stale" : "error") : "ok"; }
  get(kind) { return this.data[kind] ? this.data[kind].value : null; }
  async poll(ctx, now = Date.now()) { // one broken source never stops the scores
    await Promise.all(this.list.filter((p) => now >= p.next).map(async (p) => { p.next = now + p.every; try { const r = (await p.poll(ctx)) || {}; p.provides.forEach((k) => { if (r[k] != null) this.data[k] = { value: r[k], source: p.id, at: now }; }); this.info[p.id] = { at: now }; } catch (error) { this.info[p.id] = { at: now, error }; } }));
  }
}
