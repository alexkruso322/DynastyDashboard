// Sleeper's public API: timeouts, retries and caching. It never invents a value: a failure is reported as a failure.
export class ApiError extends Error { constructor(msg, kind, status) { super(msg); this.kind = kind; this.status = status; } }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
export class Sleeper {
  constructor({ api, leagueId, ttl, store, fetchImpl, tries = 3, timeout = 12e3, wait = sleep }) { Object.assign(this, { api, leagueId, ttl, store, tries, timeout, wait }); this.fetch = fetchImpl || ((...a) => fetch(...a)); this.calls = 0; }
  async request(path, { timeout = this.timeout, tries = this.tries } = {}) {
    let err;
    for (let i = 0; i < tries; i++) {
      if (i) await this.wait(Math.max(err.retryAfter || 0, 700 * 2 ** (i - 1) + Math.random() * 400));
      const c = new AbortController(), t = setTimeout(() => c.abort(), timeout); this.calls++;
      try {
        const r = await this.fetch(this.api + path, { signal: c.signal, cache: "no-cache" });
        if (r.ok) { const j = await r.json(); if (j == null) throw new ApiError("Sleeper sent an empty answer", "empty", r.status); return j; }
        err = new ApiError(r.status === 429 ? "Sleeper asked us to slow down" : `Sleeper answered with error ${r.status}`, r.status === 429 ? "busy" : "http", r.status); const ra = +r.headers.get("retry-after"); if (ra) err.retryAfter = Math.min(ra * 1000, 30e3);
        if (r.status < 500 && r.status !== 429 && r.status !== 408) throw err; // a wrong address won't fix itself
      } catch (e) {
        if (e instanceof ApiError && e === err) throw e;
        err = e instanceof ApiError ? e : new ApiError(c.signal.aborted ? "Sleeper took too long to answer" : e instanceof SyntaxError ? "Sleeper sent an unreadable answer" : "Couldn't reach Sleeper", c.signal.aborted ? "timeout" : "network");
      } finally { clearTimeout(t); }
    }
    throw err;
  }
  // fresh copy if we have one, otherwise the network, otherwise an old copy clearly marked stale
  async cached(key, path, ttl, { shape = (x) => x, force = false, ...o } = {}) {
    const hit = await this.store.get(key); if (hit && !force && Date.now() - hit.t < ttl) return { data: hit.v, at: hit.t, stale: false };
    try { const row = await this.store.set(key, shape(await this.request(path, o))); return { data: row.v, at: row.t, stale: false }; }
    catch (error) { if (hit) return { data: hit.v, at: hit.t, stale: true, error }; throw error; }
  }
  state(force) { return this.cached("state", "/state/nfl", this.ttl.state, { force }); }
  league(force) { return this.cached(`league:${this.leagueId}`, `/league/${this.leagueId}`, this.ttl.league, { force }); }
  rosters(force) { return this.cached(`rosters:${this.leagueId}`, `/league/${this.leagueId}/rosters`, this.ttl.league, { force }); }
  users(force) { return this.cached(`users:${this.leagueId}`, `/league/${this.leagueId}/users`, this.ttl.league, { force }); }
  // about 15 MB, so it is trimmed to what we show and kept for 24 hours
  players() { return this.cached("players:v2", "/players/nfl", this.ttl.players, { timeout: 60e3, tries: 2, shape: slimPlayers }); }
  matchups(week) { return this.request(`/league/${this.leagueId}/matchups/${week}`); }
  pastWeek(week) { return this.cached(`week:${this.leagueId}:${week}`, `/league/${this.leagueId}/matchups/${week}`, this.ttl.pastWeek); }
}
export function slimPlayers(all) {
  const o = {}; for (const [id, p] of Object.entries(all)) { const F = ["QB", "RB", "WR", "TE", "K", "DEF"], pos = [p.position, ...(p.fantasy_positions || [])].find((x) => F.includes(x) || x === "FB") || ""; /* two-way players use their fantasy position */ if (!pos) continue; o[id] = [p.full_name || [p.first_name, p.last_name].filter(Boolean).join(" ") || id, pos === "FB" ? "RB" : pos, p.team || "", p.injury_status || ""]; }
  if (!Object.keys(o).length) throw new ApiError("The player list came back empty", "empty"); return o;
}
