#!/usr/bin/env python3
"""Builds the public website from the private dashboard.
usage: python3 -I build.py --page <folder with the dashboard's index.html and its other files> --db <export of its database> --ids <players_min.json> --private <names to swap and words that must never appear> --out <this repository>
The private copy holds things that must not go online. This script leaves them out and then checks; if any check fails nothing is written."""
import argparse, hashlib, json, os, re, shutil, sys
A = argparse.ArgumentParser(); [A.add_argument('--' + k, required=True) for k in ('page', 'db', 'ids', 'private', 'out')]; A.add_argument('--photos', default=''); A.add_argument('--backgrounds', default=''); a = A.parse_args(); here = os.path.dirname(os.path.abspath(__file__))
s = open(a.page + '/index.html', encoding='utf-8').read(); db = json.load(open(a.db, encoding='utf-8')); PV = json.load(open(a.private)); dumps = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
def swap(t):
    for x, y in PV['replace']: t = t.replace(x, y)
    return t
def sub(old, new, n=1):
    global s
    c = s.count(old); assert c == n, f'expected {n}, found {c}: {old[:90]}'; s = s.replace(old, new)
def rex(p, new, n=1, flags=0):
    global s
    s, c = re.subn(p, new if callable(new) else (lambda m: new), s, flags=flags); assert c == n, f'expected {n}, changed {c}: {p[:90]}'
# ---- 1. leave out player photos (the page falls back to initials) ----
rex(r'const PHOTOS = \{"[^\n]*?\};', 'const PHOTOS = {};'); rex(r'const SHERO_PICS = \{ "[^\n]*?\};', 'const SHERO_PICS = {};')
rex(r'<script src="photos-extra\.js"></script><script src="cpics\.js"></script>', '<script src="photos-extra.js?v=@V"></script>')  # only pictures the owner attached himself
# ---- 2. leave out the update button and everything that names a private task ----
rex(r'const TRIGGER_ID = "[^"]*";\nconst REFRESH_SERVER = "[^"]*";\nconst CHAT_PROMPT = "[^\n]*";', '')
rex(r'async function startRefresh\(scope\) \{.*?\n\}\n', 'async function startRefresh() {}\n', flags=re.S)
rex(r'function renderRefresh\(\) \{.*?\n\}\n', '''function renderRefresh() {
  const el = $("#refbar"); if (!el || !window.DDSITE) return; const dd = dataDates();
  el.innerHTML = window.DDSITE.panel(dataOpen, { ktc: ((LG && LG.valuesSource) || "").replace(/.*\\((.*)\\).*/, "$1"), rank: dd.rankings.asOf || "" });
  $("#databtn").onclick = (ev) => { ev.stopPropagation(); dataOpen = !dataOpen; renderRefresh(); }; const x = $("#dpx"); if (x) x.onclick = () => { dataOpen = false; renderRefresh(); };
}
window.addEventListener("dd-status", () => renderRefresh());
''', flags=re.S)
sub('Open the board from its claude.ai link while signed in.', 'Try reloading the page.'); sub("Ask Claude to pull your Sleeper rosters.", 'Try reloading the page.')
sub("Reset to Claude's plan", 'Reset placements')
rex(r'    <h2 class="sec" style="margin-top:26px">Add a source</h2>\n    <p class="lead">[^\n]*\n', ''); sub('id="addbox"', 'id="addbox" hidden')
# ---- 3. leave out league money ----
rex(r'const H_BUYIN = \{[^\n]*\};', 'const H_BUYIN = {};'); rex(r'// Extra money paid into[^\n]*\nconst H_EXTRA = \{[^\n]*\};\n//[^\n]*\n', 'const H_EXTRA = {};\n')
sub(', ["money", "Money"]', '', 2); sub(' money: hsMoney,', ''); rex(r'// ---- 5\. money ----.*?(?=// ---- 6\. )', '', flags=re.S)
rex(r'<div class="hs-pz"><span>Prize</span>.*?</b></div>', ''); sub(', ["Net money", "", "lb:net", k === "net"]]', ']'); sub(', `<b class="${hsUp(a.net)}">${hUsd(a.net, true)}</b>`] })), "lb")', '] })), "lb")')
sub(', ["Net money", hUsd(me.net, true), rk((a) => a.net)]]', ']'); sub(' Net money covers paid-out seasons.', ''); sub(' ["Net money", a.net, x.net, (v) => hUsd(v, true)],', '')
rex(r'\$\{stat\("Net money".*?hsUp\(a\.net\)\)\}', ''); sub('["Lineup", "m0"], ["Money"]]', '["Lineup", "m0"]]'); rex(r', m\.by\[f\.y\]\.done \? `<b class.*?Pending</span>`\] \}\)\)\);', '] })));'); sub('hs-strip six"', 'hs-strip five"')
# ---- 4. news: headlines and links only ----
def headlines(m):
    x = m[0]; return re.sub(r'(\["\d{4}-\d\d-\d\d","[^"]*",\d,"(?:[^"\\]|\\.)*"),"(?:[^"\\]|\\.)*"', r'\1,""', x)
rex(r'const SHERO_NEWS = \{[^\n]*', headlines); rex(r'esc\(r\.m \? r\.x : r\.h\)', 'esc((r.m && r.x) || r.h)')
s = s.replace(', photos via Sleeper', '').replace(' · photos via Sleeper', ''); s = re.sub(r'pulled \$\{esc\(fmtDate\(CSTATS_UPDATED\)\)\}', 'games through ${esc(fmtDate(statsThrough()))}', s)
# ---- 5. names, scores and the live badge ----
s = swap(s)
sub('<div class="refbar" id="refbar"></div>', '<div id="livebar"></div><div class="refbar" id="refbar"></div>')
rex(r'<p class="mt-fresh">Scores as of \$\{[^\n]*?\}\. Moves here are saved on this page only', '<p class="mt-fresh">Scores come straight from Sleeper. <a href="live/#matchup">See how this week\'s scores have moved</a>. Moves here are saved in your browser only')
sub('</head>', '<link rel="icon" type="image/png" href="brand/favicon.png?v=@V"><link rel="apple-touch-icon" href="brand/icon-180.png?v=@V"><link rel="manifest" href="brand/app.webmanifest"><meta name="theme-color" content="#10141f"><meta name="apple-mobile-web-app-title" content="Dynasty"><meta property="og:title" content="Dynasty Dashboard"><meta property="og:description" content="Live scores, matchups, rankings and stats for the league."><meta property="og:image" content="https://alexkruso322.github.io/DynastyDashboard/brand/share.jpg?v=2"><meta name="twitter:card" content="summary_large_image">' + '\n<meta name="robots" content="noindex">\n<link rel="stylesheet" href="site.css?v=@V">\n</head>'); sub('<script src="logos.js"></script>', '<script src="photos.js?v=@V"></script><script src="backgrounds.js?v=@V"></script><script src="site.js?v=@V"></script><script src="logos.js?v=@V"></script>')
rex(r'src="data:image/webp;base64,[^"]+"( width="760" height="266" alt="Dynasty Dashboard")', r'src="brand/logo.webp?v=@V"\1')
for f in ('cstats-extra', 'nflx', 'nfladv', 'ages'): sub(f'<script src="{f}.js"></script>', f'<script src="{f}.js?v=@V"></script>')
rex(r'const r = await fetch\("adv\.json"\); AAX = await r\.json\(\);', 'AAX = await window.DDSITE.adv();'); sub('fetch("rookie-hist.json")', 'fetch("rookie-hist.json?v=@V")')
i = s.rindex('</body>'); s = s[:i] + '<script type="module" src="live.js?v=@V"></script>\n' + s[i:]
# ---- data ----
keep = lambda k, v: v.get('outlet') == 'NFL Mock Draft Database' or (v.get('kind') == 'mock' and v.get('outlet') in ('Dynasty League Football', 'Dynasty Nerds', 'RotoBaller')); D = {}
D['_sources'] = {k: {x: y for x, y in v.items() if x != 'addedBy'} for k, v in db['sources'].items() if keep(k, v)}; D['_gweek'] = db['gweek']; D['_gnew'] = db['gnew']
for c in ('tds', 'weekly', 'txns', 'nprof', 'nfllog', 'nflstats', 'nfl', 'ncol', 'nadv', 'hist', 'league', 'cnews', 'nnews', 'meta'):
    for k, v in db[c].items(): D[f'{c}.{k}'] = json.loads(json.dumps(v))
for k, v in D.items():
    if k.startswith('cnews.a'): v['items'] = [r[:4] + [''] + r[5:] for r in v.get('items', [])]
    if k.startswith('nnews.'): v['players'] = {p: [r[:3] + [''] + r[4:] for r in L if len(r) > 2] for p, L in v.get('players', {}).items()}
for p in D['nflstats.mine']['players'].values(): p.pop('news', None)
r = D['meta.refresh']; D['meta.refresh'] = {'scopes': r.get('scopes'), 'finishedAt': r.get('finishedAt')}
pl = json.load(open(a.ids)); norm = lambda x: re.sub(r'(jr|iii|ii)$', '', re.sub(r'[^a-z0-9]', '', x.lower())); ks = {norm(p[2]): str(p[0]) for t in D['league.rosters']['teams'] for p in t['players'] if p[3] == 'K'}
own = {str(p[0]): [p[2], p[3], p[4]] for t in D['league.rosters']['teams'] for p in t['players']}  # two-way players have no fantasy position in the short list
D['_ids'] = {'p': {**{k: v for k, v in own.items() if not (pl.get(k) or ['', ''])[1]}, **{k: v for k, v in pl.items() if v[1]}}, 'k': {k: ks[norm(v[0])] for k, v in pl.items() if v[1] == 'K' and norm(v[0]) in ks and ks[norm(v[0])] != k}, 'd': {k[4:]: v[0] for w in db['weekly'].values() for k, v in w.get('n', {}).items() if k.startswith('def-')}}
out = {f'data/{k}.json': swap(dumps(v)) for k, v in D.items()}; out['data/_index.json'] = dumps(sorted(k for k in D if k[0] != '_'))
rd = lambda f: open(f'{a.page}/{f}', encoding='utf-8').read()
x = rd('nflx.js'); x, c = re.subn(r'"pics":\[[^\]]*\]', '"pics":[]', x); assert c == 1; out['nflx.js'] = x
for f in ('logos.js', 'photos-extra.js', 'cstats-extra.js', 'nfladv.js', 'ages.js', 'adv.json', 'rookie-hist.json'): out[f] = swap(rd(f))
for f in ('site.js', 'site.css', 'live.js', 'live-data.js', 'live-league.js'): out[f] = open(f'{here}/{f}', encoding='utf-8').read()
pic = {f[:-5]: f for f in sorted(os.listdir(a.photos)) if f.endswith('.webp')} if a.photos and os.path.isdir(a.photos) else {}  # headshots the owner loaded himself
out['photos.js'] = 'window.DDPHOTOS=' + dumps({k: f'photos/{f}?h=' + hashlib.sha256(open(f'{a.photos}/{f}', 'rb').read()).hexdigest()[:8] for k, f in pic.items()}) + ';'
bgd = json.load(open(a.backgrounds + '/profiles.json')) if a.backgrounds and os.path.exists(a.backgrounds + '/profiles.json') else {'b': [], 't': {}}  # team backgrounds the owner loaded and picked
out['backgrounds.js'] = 'window.DDBG=' + dumps({'b': {k: f'backgrounds/{k}.webp?h=' + hashlib.sha256(open(f'{a.backgrounds}/{k}.webp', 'rb').read()).hexdigest()[:8] for k in bgd['b']}, 'n': bgd.get('n', {}), 's': bgd.get('s', {}), 'y': bgd.get('y', {}), 'tm': bgd.get('tm', {}), 't': bgd['t']}) + ';'
v = hashlib.sha256(''.join(out[k] for k in sorted(out)).encode() + s.encode()).hexdigest()[:10]; out['index.html'] = s.replace('?v=@V', '?v=' + v)
out['live-league.js'] = out['live-league.js'].replace('./live-data.js', './live-data.js?v=' + v); out['live.js'] = out['live.js'].replace('./live-data.js', './live-data.js?v=' + v).replace('./live-league.js', './live-league.js?v=' + v)
# ---- checks: stop if anything private is still there ----
bad = []; banned = [r'trig_\w', r'[\w.+-]+@(?:gmail|outlook|yahoo|icloud|hotmail)\.', r'\$\d+ extra', r'cpics/\d', r'nflpics/\d', r'Claude Code', r'"addedBy"', *PV['ban']]
for f, t in out.items():
    for b in banned:
        m = re.search(b, t, re.I)
        if m: bad.append(f'{f}: {b}: {t[max(0, m.start() - 50):m.end() + 50]!r}')
    if f not in ('logos.js', 'index.html', 'photos-extra.js') and 'data:image' in t: bad.append(f + ': picture inside')
if any(k.startswith(('data/sandbox', 'data/myboard', 'data/draftsim', 'data/analysis')) for k in out): bad.append('private plans')
if bad: print('STOPPED, nothing written:\n' + '\n'.join(bad)); sys.exit(1)
shutil.rmtree(a.out + '/photos', ignore_errors=True)
if pic: shutil.copytree(a.photos, a.out + '/photos')
B = os.path.join(os.path.dirname(os.path.abspath(a.db)), 'logo'); os.makedirs(a.out + '/brand', exist_ok=True)
for f in ('logo.webp', 'favicon.png', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'share.jpg'): shutil.copy(f'{B}/{f}', a.out + '/brand/')
json.dump({'name': 'Dynasty Dashboard', 'short_name': 'Dynasty', 'start_url': '../', 'scope': '../', 'display': 'browser', 'background_color': '#10141f', 'theme_color': '#10141f', 'icons': [{'src': f'icon-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png'} for n in (192, 512)]}, open(a.out + '/brand/app.webmanifest', 'w'))
shutil.rmtree(a.out + '/backgrounds', ignore_errors=True)
if bgd['b']: shutil.copytree(a.backgrounds, a.out + '/backgrounds', ignore=shutil.ignore_patterns('*.json'))
shutil.rmtree(a.out + '/data', ignore_errors=True); os.makedirs(a.out + '/data')
for f, t in out.items(): open(f'{a.out}/{f}', 'w', encoding='utf-8').write(t)
pics = {m[:24] for m in re.findall(r'"([^"]{0,60})":\s*"data:image', out['index.html'])}
print('built', v, len(out), 'files', round(sum(len(t.encode()) for t in out.values()) / 1e6, 1), 'MB; sources', len(D['_sources']), '; pictures still in the page:', len(pics), sorted(pics)[:12])
