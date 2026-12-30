// Stands in for the data connection the dashboard has inside Claude. Shared data comes from files in data/.
// Anything a visitor changes (trade ideas, their own rankings, mock drafts) is saved only in their own browser.
(() => {
  const V = (document.currentScript.src.split("?v=")[1] || ""), BUNDLED = { sources: 1, gweek: 1, gnew: 1 }, MINE = /^(sandbox|myboard|draftsim|profiles)\//;
  const subs = {}, live = {}, files = {}; let hook = null;
  // the nightly job keeps newer copies on the "auto-data" branch; anything missing or unreadable falls back to the copy built into the site
  const gh = /^([^.]+)\.github\.io$/.exec(location.hostname), AUTO = gh ? `https://raw.githubusercontent.com/${gh[1]}/${location.pathname.split("/")[1] || gh[0]}/auto-data` : "auto";
  const quick = (u, ms) => { const c = new AbortController(), t = setTimeout(() => c.abort(), ms); return fetch(u, { signal: c.signal }).then((r) => { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); }).finally(() => clearTimeout(t)); };
  const auto = quick(`${AUTO}/manifest.json?t=${Math.floor(Date.now() / 3e5)}`, 6000).then((m) => (m.base === V ? m : null)).catch(() => null);
  const newer = async (n) => { const m = await auto; if (!m || !m.files[n]) return undefined; try { return await quick(`${AUTO}/${n}.json?h=${m.files[n]}`, 25000); } catch (e) { console.warn("nightly copy unavailable, using the built-in one:", n); return undefined; } };
  const file = (n) => (files[n] = files[n] || newer(n).then((v) => (v !== undefined ? v : built(n))).catch((e) => { delete files[n]; throw e; }));
  const built = (n) => (files["b:" + n] = files["b:" + n] || fetch(`data/${n}.json?v=${V}`).then((r) => { if (r.ok) return r.json(); if (r.status === 404) return null; throw new Error("HTTP " + r.status); }).catch((e) => { delete files["b:" + n]; throw e; }));
  const doc = (id, v) => ({ id, exists: v != null, data: () => v, metadata: { fromCache: false, hasPendingWrites: false } });
  const lsKey = (p) => "site:" + p, mine = (p) => { try { return JSON.parse(localStorage.getItem(lsKey(p)) || "null"); } catch (e) { return null; } };
  let index = null; const known = () => (index = index || Promise.all([built("_index"), auto]).then(([a, m]) => new Set([...a, ...Object.keys((m && m.files) || {})])));
  // ---- nightly NFL numbers: this season's game logs, ranks, injuries and advanced stats, laid over the built-in player files ----
  let O = null; const lay = (id, L, nx) => { const o = O && O.p[id]; if (!o || !L) return L; if (o.g) L.g = o.g; if (o.lr) L.lr = o.lr; if ("inj" in o) L.inj = o.inj; if ("num" in o) L.num = o.num; if (nx && "team" in o && typeof L.tm === "string" && o.team) L.tm = o.team; return L; };
  const ready = Promise.all([newer("_nfl"), newer("_adv26")]).then(([n, a]) => {
    if (n && n.p) { O = n; const X = window.NFLX; if (X && X.logs) { Object.keys(X.logs).forEach((id) => lay(id, X.logs[id], true)); X.through = n.through; X.updated = n.updated; if (n.fpa) X.fpa = n.fpa; } }
    const A = window.NFLADV; if (a && a.S && A) { A.S[a.y] = a.S; A.thru[a.y] = a.thru; A.asof = a.asof; O = O || { p: {} }; O.adv = a.y; }
  }).catch((e) => console.warn("nightly NFL numbers", e));
  const shape = (n, v) => { if (!v || !O) return v; if (n.startsWith("nprof.") && v.p) Object.keys(v.p).forEach((id) => lay(id, v.p[id])); if (O.adv && n === "nadv.y" + O.adv) return { ...v, S: {} }; return v; };
  async function read(p) {
    if (MINE.test(p)) return mine(p); if (p in live) return live[p]; if (hook) { const v = await hook(p); if (v !== undefined) return v; }
    const names = await known(), n = p.replace("/", "."); return names.has(n) ? shape(n, await file(n)) : null;
  }
  const ref = (p) => ({ id: p.split("/").pop(), path: p, get: async () => doc(p.split("/").pop(), await read(p)),
    onSnapshot(cb, err) { let on = true; const f = (v) => on && cb(doc(p.split("/").pop(), v)); (subs[p] = subs[p] || new Set()).add(f); read(p).then(f, (e) => on && err && err(e)); return () => { on = false; subs[p].delete(f); }; },
    async set(v) { if (!MINE.test(p)) throw Object.assign(new Error("read only"), { code: "invalid_argument" }); try { localStorage.setItem(lsKey(p), JSON.stringify(v)); } catch (e) { if (p.startsWith("profiles/")) throw new Error("This browser is blocking saved settings, so that didn't save."); } },
    async update() { throw Object.assign(new Error("read only"), { code: "invalid_argument" }); }, async delete() { throw Object.assign(new Error("read only"), { code: "invalid_argument" }); } });
  const db = { doc: ref, collection: (c) => ({ doc: (id) => ref(c + "/" + id), onSnapshot(cb, err) { (BUNDLED[c] ? file("_" + c) : Promise.resolve({})).then((m) => cb({ docs: Object.entries(m || {}).map(([id, v]) => doc(id, v)), metadata: { fromCache: false } }), (e) => err && err(e)); return () => {}; } }) };
  const downloads = { async save({ filename, data }) { const u = URL.createObjectURL(data instanceof Blob ? data : new Blob([data])), a = document.createElement("a"); a.href = u; a.download = filename; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 3e4); } };
  window.claude = { use: async (k) => { if (k === "db") await ready; return {  db, downloads, user: { can: async () => true } }[k] || null; } };
  // ---- the "what's current" panel ----
  const day = (s) => { const d = new Date(/^\d{4}-\d\d-\d\d$/.test(s) ? s + "T12:00:00" : s); return isNaN(d) ? "–" : d.toLocaleDateString([], { month: "short", day: "numeric" }); }, clock = (t) => new Date(t).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }), esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let man = null; const hand = { ktc: "", rank: "" };
  function rows() {
    const P = (man && man.parts) || {}, L = window.DDSITE.live, n = (k, l, d) => { const p = P[k]; return [l, d, p && p.at ? day(p.at) : "Built in", !p || !p.at ? "waiting for the nightly update" : p.ok ? "updates nightly" : "last try failed, showing the last good copy", p && p.ok ? "ok" : p ? "bad" : ""]; };
    const lv = (t, l, d) => [l, d, t ? clock(t) : "Loading", t ? "live" : "", t ? "live" : ""];
    return [["Live", [lv(L.scores, "Scores and lineups", "Sleeper and ESPN"), lv(L.league, "Rosters, records, trades and picks", "Sleeper"), ["Chicago weather", "For the stadium background. National Weather Service or Open-Meteo", L.wx ? clock(L.wx) : "–", L.wx ? "live" : "not answering, using the date", L.wx ? "live" : ""]]], ["Every night", [n("nfl", "NFL player stats", "Sleeper box scores"), n("adv", "Advanced analytics", "nflverse play-by-play"), n("college", "College stats", "ESPN"), n("news", "News headlines", "ESPN"), n("order", "NFL draft order", "Worked out from the standings, approximate"), n("league", "League history", "Sleeper")]],
      ["Updated by hand", [["Trade values", `KeepTradeCut${L.noValue && L.noValue.length ? `. No value yet: ${L.noValue.join(", ")}` : ""}`, day(hand.ktc), "", ""], ["Rookie rankings and mock drafts", "NFL Mock Draft Database and others", day(hand.rank), "", ""]]]];
  }
  function panel(open, dates) { hand.ktc = dates.ktc; hand.rank = dates.rank; const P = (man && man.parts) || {}, last = Object.values(P).map((p) => p.at).filter(Boolean).sort().pop(), bad = Object.values(P).some((p) => !p.ok);
    return `<button class="btn ref" id="databtn" aria-expanded="${open}"><span class="ic">●</span>${last ? `Stats updated ${day(last)}` : `Data from ${day(dates.rank)}`} <span class="car">▾</span></button>${open ? `<div class="dpanel st-p" id="dpanel"><div class="dph"><b>How current everything is</b><button class="x2" id="dpx" aria-label="Close">✕</button></div>${rows().map(([h, R]) => `<h5>${h}</h5>${R.map(([l, d, w, s, c]) => `<div class="st-r"><div><b>${esc(l)}</b><span>${esc(d)}</span></div><div class="${c}"><b>${esc(w)}</b><span>${esc(s)}</span></div></div>`).join("")}`).join("")}</div>` : ""}`; }
  auto.then((m) => { man = m; window.dispatchEvent(new Event("dd-status")); });
  window.DDSITE = { v: V, file, auto, log: (id) => (O && O.p[id] && O.p[id].g) || "", adv: () => newer("_adv").then((v) => v || fetch(`adv.json?v=${V}`).then((r) => r.json())), live: {}, panel, put: (p, v) => { live[p] = v; }, emit: (p, v) => { live[p] = v; (subs[p] || []).forEach((f) => { try { f(v); } catch (e) { console.error(p, e); } }); }, onRead: (f) => { hook = f; } };
})();
