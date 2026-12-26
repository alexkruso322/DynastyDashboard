// Browser storage (IndexedDB). If the browser refuses it, the page still works from memory.
const open = () => new Promise((ok, no) => { const r = indexedDB.open("ddlive", 1); r.onupgradeneeded = () => { r.result.createObjectStore("kv"); r.result.createObjectStore("snaps", { keyPath: ["key", "t"] }); }; r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); r.onblocked = () => no(new Error("blocked")); });
const wait = (q) => new Promise((ok, no) => { q.onsuccess = () => ok(q.result); q.onerror = () => no(q.error); });
export class Store {
  constructor() { this.mem = new Map(); this.memSnaps = []; this.persistent = false; this.ready = (async () => { try { this.db = await open(); this.persistent = true; } catch { this.db = null; } })(); }
  async get(k) { await this.ready; if (this.mem.has(k)) return this.mem.get(k); if (!this.db) return null; try { const v = await wait(this.db.transaction("kv").objectStore("kv").get(k)); if (v) this.mem.set(k, v); return v || null; } catch { return null; } }
  async set(k, v) { await this.ready; const row = { t: Date.now(), v }; this.mem.set(k, row); if (this.db) try { await wait(this.db.transaction("kv", "readwrite").objectStore("kv").put(row, k)); } catch { /* storage full: memory copy still works */ } return row; }
  async addSnap(key, snap) { await this.ready; const row = { key, ...snap }; if (this.db) try { await wait(this.db.transaction("snaps", "readwrite").objectStore("snaps").put(row)); return; } catch { /* fall through */ } this.memSnaps.push(row); }
  async snaps(key) { await this.ready; let a = this.memSnaps.filter((s) => s.key === key); if (this.db) try { a = a.concat(await wait(this.db.transaction("snaps").objectStore("snaps").getAll(IDBKeyRange.bound([key, 0], [key, Infinity])))); } catch { /* none */ } return a.sort((x, y) => x.t - y.t); }
}
