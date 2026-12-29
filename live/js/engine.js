// Runs the live feed: what to fetch, how often, what changed, and what to remember.
import { gameWindow, showWeek } from "./windows.js?r=2";
import { buildTeams, diff, lostScores, mergeSnaps, teamTotal } from "./compute.js?r=2";
const HOT = 15 * 60e3, BEAT = 5 * 60e3;
export class Engine extends EventTarget {
  constructor({ cfg, client, store, providers, clock = () => Date.now(), windowOf = gameWindow, hidden = () => document.hidden, online = () => navigator.onLine !== false, fetchImpl }) {
    super(); Object.assign(this, { cfg, client, store, providers, clock, windowOf, hidden, online }); this.fetch = fetchImpl || ((...a) => fetch(...a));
    this.s = { phase: "connecting", week: null, season: null, inSeason: true, raw: null, teams: [], players: null, playersAt: null, playersStale: false, base: null, baseStale: false, lastOk: null, lastTry: null, fails: 0, error: null, notes: [], changed: { players: {}, teams: {}, at: 0 }, hotUntil: 0, nextAt: null, fromCache: false, busy: false };
    this.weeks = {};
  }
  emit(type = "update") { this.dispatchEvent(new Event(type)); }
  key(w = this.s.week) { return `${this.cfg.leagueId}:${this.s.season}:${w}`; }
  mode() { const w = this.windowOf(new Date(this.clock())); return w.active || this.clock() < this.s.hotUntil ? "active" : w.minutesToNext != null && w.minutesToNext <= 30 ? "near" : "idle"; }
  interval() { const p = this.cfg.poll, m = this.mode(); if (this.s.fails) return Math.min(p.maxBackoff, p.active * 2 ** (this.s.fails - 1)); return this.hidden() && m === "active" ? Math.max(p.hidden, p.active) : p[m]; }
  health() { // what the indicator says
    const s = this.s, age = s.lastOk ? this.clock() - s.lastOk : Infinity, lim = this.cfg.staleAfter[this.mode() === "active" ? "active" : "idle"];
    if (!this.online()) return { id: "offline", text: "Offline" }; if (!s.lastOk && s.fails) return { id: "error", text: "Can't connect" }; if (!s.lastOk) return { id: "connecting", text: s.fromCache ? "Saved scores" : "Connecting" };
    if (age > lim) return { id: "stale", text: "Scores may be old" }; if (s.fails) return { id: "retry", text: "Reconnecting" }; return this.mode() === "active" ? { id: "live", text: "Live" } : { id: "idle", text: "Connected" };
  }
  start() {
    this.on = true; const wake = () => { if (this.on && !this.hidden() && (!this.s.lastOk || this.clock() - this.s.lastOk > this.cfg.poll.active)) this.refresh(); this.plan(); };
    if (typeof document !== "undefined") { document.addEventListener("visibilitychange", wake); addEventListener("online", () => { this.s.fails = 0; this.refresh(); }); addEventListener("offline", () => this.emit()); }
    return this.boot();
  }
  stop() { this.on = false; clearTimeout(this.timer); }
  plan() { clearTimeout(this.timer); if (!this.on) return; const d = this.interval(); this.s.nextAt = (this.s.lastTry || this.clock()) + d; this.timer = setTimeout(() => this.refresh(), Math.max(250, this.s.nextAt - this.clock())); }
  async boot() { await this.fromSaved(); await this.refresh(); this.loadPlayers(); }
  async fromSaved() { // show the last saved scores right away, marked as saved
    try { const k = await this.store.get("last"); if (!k) return; const b = {}; for (const n of ["league", "rosters", "users"]) { const r = await this.store.get(`${n}:${this.cfg.leagueId}`); if (!r) return; b[n] = r.v; } const s = this.s; s.base = b; s.week = k.v.week; s.season = k.v.season; s.raw = k.v.raw; s.fromCache = true; s.savedAt = k.t; const p = await this.store.get("players:v2"); if (p) { s.players = p.v; s.playersAt = p.t; } s.teams = buildTeams({ matchups: s.raw, ...b }); this.emit(); } catch { /* a bad saved copy is ignored */ }
  }
  async loadPlayers() { try { const r = await this.client.players(); this.s.players = r.data; this.s.playersAt = r.at; this.s.playersStale = r.stale; this.s.playersError = r.stale ? r.error : null; } catch (e) { this.s.playersError = e; clearTimeout(this.pt); this.pt = setTimeout(() => this.loadPlayers(), 5 * 60e3); } this.emit(); }
  async refresh(manual = false) {
    const s = this.s; if (s.busy) return s.busy; let done; s.busy = new Promise((r) => (done = r)); this.emit("busy"); s.lastTry = this.clock();
    try {
      if (!this.online()) throw Object.assign(new Error("You're offline"), { kind: "network" });
      const [st, lg, ro, us] = await Promise.all([this.client.state(manual), this.client.league(manual), this.client.rosters(manual), this.client.users(manual)]);
      const live = st.data.season_type === "regular" && String(st.data.season) === String(lg.data.season), last = lg.data.settings.last_scored_leg || 1, wk = live ? showWeek(st.data, new Date(this.clock())) : last;
      const rolled = s.week != null && (s.week !== wk || String(s.season) !== String(lg.data.season)); s.season = lg.data.season; s.inSeason = live; s.nflWeek = live ? st.data.week : last; s.base = { league: lg.data, rosters: ro.data, users: us.data }; s.baseStale = [st, lg, ro, us].some((x) => x.stale);
      const raw = await this.client.matchups(wk); if (!Array.isArray(raw) || !raw.length) throw Object.assign(new Error(`Sleeper has no matchups for Week ${wk} yet`), { kind: "empty" });
      if (!rolled && lostScores(s.raw, raw)) throw Object.assign(new Error("Sleeper sent back blank scores, so the last real ones are still up"), { kind: "blank" });
      s.week = wk; const d = diff(rolled ? null : s.raw, raw), now = this.clock(), seen = !s.fromCache && s.lastOk; // moves since a saved copy aren't "just now"
      if (d.any && seen) { s.changed = { players: d.players, teams: d.teams, at: now }; s.hotUntil = now + HOT; }
      s.raw = raw; s.teams = buildTeams({ matchups: raw, ...s.base }); s.fromCache = false; s.lastOk = now; s.fails = 0; s.error = null;
      await this.store.set("last", { week: wk, season: s.season, raw }); await this.record(raw, d, now);
    } catch (e) { s.fails++; s.error = e; }
    s.busy = null; done(); this.plan(); this.emit(); this.extras(); if (!s.fails) this.history(); return undefined;
  }
  async record(raw, d, now) { // a snapshot whenever a score moves, plus one every five minutes while games are on
    const tot = Object.fromEntries(raw.map((m) => [m.roster_id, teamTotal(m)])), k = this.key(), L = this.lastSnap; if (!Object.values(tot).some((v) => v)) return;
    const same = L && L.key === k && JSON.stringify(L.tot) === JSON.stringify(tot); if (same && (this.mode() !== "active" || now - L.t < BEAT)) return;
    if (!L) { const p = await this.store.snaps(k), z = p[p.length - 1]; if (z && JSON.stringify(z.tot) === JSON.stringify(tot) && this.mode() !== "active") { this.lastSnap = { ...z, key: k }; return; } }
    this.lastSnap = { key: k, t: now, tot }; await this.store.addSnap(k, { t: now, tot, d: d.players }); this.emit("snap");
  }
  recorder(w) { if (this.cfg.recorderUrl) return `${this.cfg.recorderUrl.replace(/\/$/, "")}/${this.s.season}/week-${w}.json`; if (typeof location === "undefined") return null; const o = /^([^.]+)\.github\.io$/.exec(location.hostname); if (!o) return null; const repo = location.pathname.split("/")[1] || `${o[1]}.github.io`; return `https://raw.githubusercontent.com/${o[1]}/${repo}/live-data/${this.s.season}/week-${w}.json`; }
  async progression(w) { // every recorded moment for a week
    const mine = await this.store.snaps(this.key(w)), u = this.recorder(w); let far = []; this.far = this.far || {}; const c = this.far[w];
    if (u && (!c || this.clock() - c.t > 5 * 60e3)) { try { const r = await this.fetch(u); if (r.ok) { const j = await r.json(); far = Array.isArray(j.snaps) ? j.snaps : []; } } catch { /* the recorder is optional */ } this.far[w] = { t: this.clock(), v: far.length ? far : (c && c.v) || [] }; }
    return mergeSnaps((this.far[w] && this.far[w].v) || [], mine);
  }
  async week(w) { if (w === this.s.week) return { teams: this.s.teams, stale: false }; if (this.weeks[w]) return this.weeks[w]; const r = await this.client.pastWeek(w); if (!Array.isArray(r.data) || !r.data.length) throw new Error(`Sleeper has no scores for Week ${w}`); const v = { teams: buildTeams({ matchups: r.data, ...this.s.base }), stale: r.stale, at: r.at }; if (!r.stale) this.weeks[w] = v; return v; }
  async history() { // finished weeks for the season all-play record, one at a time
    if (this.hist || !this.s.week) return; this.hist = true; const miss = []; for (let w = 1; w < this.s.week; w++) { try { await this.week(w); } catch { miss.push(w); } } this.s.missing = miss; this.histDone = true; if (miss.length) this.hist = false; this.emit();
  }
  async extras() { if (!this.providers || !this.providers.list.length) return; await this.providers.poll({ season: this.s.season, week: this.s.week, teams: this.s.teams, players: this.s.players }, this.clock()); this.emit(); }
}
