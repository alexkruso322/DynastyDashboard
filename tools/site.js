// Stands in for the data connection the dashboard has inside Claude. Shared data comes from files in data/.
// Anything a visitor changes (trade ideas, their own rankings, mock drafts) is saved only in their own browser.
(() => {
  const V = (document.currentScript.src.split("?v=")[1] || ""), BUNDLED = { sources: 1, gweek: 1, gnew: 1 }, MINE = /^(sandbox|myboard|draftsim)\//;
  const subs = {}, live = {}, files = {}; let hook = null;
  const file = (n) => (files[n] = files[n] || fetch(`data/${n}.json?v=${V}`).then((r) => { if (r.ok) return r.json(); if (r.status === 404) return null; throw new Error("HTTP " + r.status); }).catch((e) => { delete files[n]; throw e; }));
  const doc = (id, v) => ({ id, exists: v != null, data: () => v, metadata: { fromCache: false, hasPendingWrites: false } });
  const lsKey = (p) => "site:" + p, mine = (p) => { try { return JSON.parse(localStorage.getItem(lsKey(p)) || "null"); } catch (e) { return null; } };
  let index = null; const known = () => (index = index || file("_index"));
  async function read(p) {
    if (MINE.test(p)) return mine(p); if (p in live) return live[p]; if (hook) { const v = await hook(p); if (v !== undefined) return v; }
    const names = await known(), n = p.replace("/", "."); return names.includes(n) ? file(n) : null;
  }
  const ref = (p) => ({ id: p.split("/").pop(), path: p, get: async () => doc(p.split("/").pop(), await read(p)),
    onSnapshot(cb, err) { let on = true; const f = (v) => on && cb(doc(p.split("/").pop(), v)); (subs[p] = subs[p] || new Set()).add(f); read(p).then(f, (e) => on && err && err(e)); return () => { on = false; subs[p].delete(f); }; },
    async set(v) { if (!MINE.test(p)) throw Object.assign(new Error("read only"), { code: "invalid_argument" }); try { localStorage.setItem(lsKey(p), JSON.stringify(v)); } catch (e) {} },
    async update() { throw Object.assign(new Error("read only"), { code: "invalid_argument" }); }, async delete() { throw Object.assign(new Error("read only"), { code: "invalid_argument" }); } });
  const db = { doc: ref, collection: (c) => ({ doc: (id) => ref(c + "/" + id), onSnapshot(cb, err) { (BUNDLED[c] ? file("_" + c) : Promise.resolve({})).then((m) => cb({ docs: Object.entries(m || {}).map(([id, v]) => doc(id, v)), metadata: { fromCache: false } }), (e) => err && err(e)); return () => {}; } }) };
  const downloads = { async save({ filename, data }) { const u = URL.createObjectURL(data instanceof Blob ? data : new Blob([data])), a = document.createElement("a"); a.href = u; a.download = filename; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 3e4); } };
  window.claude = { use: async (k) => ({ db, downloads, user: { can: async () => true } }[k] || null) };
  window.DDSITE = { v: V, file, put: (p, v) => { live[p] = v; }, emit: (p, v) => { live[p] = v; (subs[p] || []).forEach((f) => { try { f(v); } catch (e) { console.error(p, e); } }); }, onRead: (f) => { hook = f; } };
})();
