#!/usr/bin/env python3
"""Rebuilds the parts of the dashboard that come from open data: NFL stats, college stats, league history, news and draft order.
usage: python3 nightly.py --site <repository> --prev <last run's files> --out <new files> [--only nfl,college,...] [--today YYYY-MM-DD]
Each part runs on its own. If a source fails, or an answer looks wrong, that part keeps its last good files and its old date."""
import argparse, collections, concurrent.futures as cf, csv, datetime as dt, gzip, hashlib, io, json, os, re, shutil, subprocess, sys, time, traceback, urllib.error, urllib.parse, urllib.request
A = argparse.ArgumentParser(); [A.add_argument('--' + k, required=True) for k in ('site', 'prev', 'out')]; A.add_argument('--only', default=''); A.add_argument('--today', default='')
a = A.parse_args(); NOW = dt.datetime.now(dt.timezone.utc); STAMP = NOW.strftime('%Y-%m-%dT%H:%M:%SZ'); TODAY = a.today or (NOW - dt.timedelta(hours=6)).strftime('%Y-%m-%d')  # league time is US Central
LG, SL, SC2, ES = '1356456985964331008', 'https://api.sleeper.app/v1', 'https://api.sleeper.com', 'https://site.web.api.espn.com/apis'
def get(u, raw=False, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'dynasty-live nightly update (github.com/alexkruso322/dynasty-live)', 'Accept-Encoding': 'gzip'}), timeout=90) as r:
                b = r.read(); b = gzip.decompress(b) if r.headers.get('Content-Encoding') == 'gzip' else b; return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429: raise
            err = e
        except Exception as e: err = e
        time.sleep(3 * (i + 1))
    raise err
def many(f, L, n=4):
    with cf.ThreadPoolExecutor(n) as ex: return list(ex.map(f, L))
base = lambda n: json.load(open(f'{a.site}/data/{n}.json', encoding='utf-8'))
def js(f): s = open(f'{a.site}/{f}', encoding='utf-8').read(); return json.loads(s[s.index('=') + 1:].strip().rstrip(';'))
def before(n):  # last night's copy, or the one built into the site
    for p in (f'{a.prev}/{n}.json', f'{a.site}/data/{n}.json'):
        if os.path.exists(p): return json.load(open(p, encoding='utf-8'))
OUT, STATE, PARTS = {}, {}, {}
def part(name):
    def deco(f): PARTS[name] = f; return f
    return deco
class Skip(Exception): pass
def need(ok, msg):
    if not ok: raise AssertionError(msg)
_c = {}
def once(k, f):
    if k not in _c: _c[k] = f()
    return _c[k]
state = lambda: once('state', lambda: get(SL + '/state/nfl'))
league = lambda: once('league', lambda: get(f'{SL}/league/{LG}'))
players = lambda: once('players', lambda: get(SL + '/players/nfl'))
SEASON = int(base('weekly.idx')['season'])
def week_now():  # the week being played; 19 once the regular season is over
    s = state()
    if int(s['season']) != SEASON or s['season_type'] not in ('regular', 'post', 'off'): raise Skip('new season')
    return int(s['week']) if s['season_type'] == 'regular' else 19
fmt = lambda v: (lambda x: str(int(x)) if x == int(x) else str(x))(round(v, 1))

# ---------------------------------------------------------------- NFL weekly stats
NS = ['pass_cmp', 'pass_att', 'pass_yd', 'pass_td', 'pass_int', 'rush_att', 'rush_yd', 'rush_td', 'rec_tgt', 'rec', 'rec_yd', 'rec_td', 'fgm', 'fga', 'xpm']
def st(t):
    o = [fmt(x) if x else '' for x in t]
    while o and o[-1] == '': o.pop()
    return ','.join(o)
played = lambda s: bool(s.get('off_snp') or s.get('gp') and (s.get('snp') or s.get('st_snp') or any(s.get(k) for k in NS)))
def finals(): # weeks whose games are all over, plus every finished game of the week in progress
    def f():
        done = {}
        for w in range(1, min(week_now(), 18) + 1):
            for e in get(f'{ES}/site/v2/sports/football/nfl/scoreboard?seasontype=2&week={w}&dates={SEASON}').get('events', []):
                for c in e['competitions'][0]['competitors']:
                    t = c['team']['abbreviation']; t = {'WSH': 'WAS', 'LA': 'LAR', 'JAC': 'JAX'}.get(t, t); done[(w, t)] = (e['status']['type']['state'] == 'post', int(float(c.get('score') or 0)))
        return done
    return once('finals', f)
def weekly():
    def f():
        W, F, sc = collections.defaultdict(list), finals(), {k: v for k, v in league()['scoring_settings'].items() if v}
        weeks = sorted({w for (w, t), (d, s) in F.items() if d}); need(weeks, 'no finished games')
        for w, rows in zip(weeks, many(lambda w: get(f'{SC2}/stats/nfl/{SEASON}/{w}?season_type=regular'), weeks)):
            need(len(rows) > 300, f'week {w} has only {len(rows)} stat rows'); seen = set()
            for r in rows:
                pid, tm, s = r['player_id'], r.get('team'), r.get('stats') or {}
                if pid in seen or not s or not F.get((w, tm if not pid.isalpha() else (tm or pid)), (False,))[0]: continue  # only finished games
                seen.add(pid); W[pid].append((w, tm, r.get('opponent'), round(sum(s.get(k, 0) * v for k, v in sc.items()) + 1e-9, 2), s, (r.get('player') or {}).get('position')))
        return W, max(w for w in weeks if all(d for (x, t), (d, s) in F.items() if x == w)) if any(all(d for (x, t), (d, s) in F.items() if x == w) for w in weeks) else 0
    return once('weekly', f)
def gstr(g):
    o = []
    for w, tm, opp, fp, s, p in g:
        if not played(s) and not (p == 'DEF' and s.get('gp')): continue
        sn = round(100 * s['off_snp'] / s['tm_off_snp']) if s.get('off_snp') and s.get('tm_off_snp') else ''
        o.append(f"{w}|{opp or ''}|{fmt(fp)}|{sn}|{st([s.get(k, 0) for k in NS])}")
    return ';'.join(o)
def totals():
    def f():
        W, _ = weekly(); T, R, by = {}, {}, collections.defaultdict(list)
        for pid, g in W.items():
            pos = next((x[5] for x in reversed(g) if x[5]), None) or ('DEF' if pid.isalpha() else None); n = sum(1 for x in g if x[4].get('gp') or x[4].get('off_snp')); T[pid] = (pos, round(sum(x[3] for x in g), 1), n); by[pos].append((round(sum(x[3] for x in g), 2), pid))
        for L in by.values():
            for i, (v, pid) in enumerate(sorted(L, key=lambda x: -x[0])): R[pid] = i + 1
        return T, R
    return once('totals', f)

@part('nfl')
def nfl():
    W, thru = weekly(); T, R = totals(); P = players(); L = base('nflstats.league'); f = L['fields'].split(','); done = max(w for g in W.values() for w, *_ in g)
    old = {p: dict(zip(f, r.split(','))) for p, r in L['players'].items()}; new = {}
    for pid, d in old.items():
        if pid in T: d.update(fpts26=str(T[pid][1]), gp26=str(T[pid][2]), posRank26=str(R[pid]))
        new[pid] = ','.join(d[k] for k in f)
    for pid in {str(x) for t in once('ros', lambda: get(f'{SL}/league/{LG}/rosters')) for x in t['players'] or []}:  # anyone picked up since
        if pid not in new and pid in T: new[pid] = f'{T[pid][1]},{T[pid][2]},{R[pid]},,,'
    L.update(players=new, through=done, updated=TODAY); OUT['nflstats.league'] = L
    M = base('nflstats.mine')
    for pid, d in M['players'].items():
        if W.get(pid): d['g'] = gstr(W[pid])
    M.update(through=done, updated=TODAY); OUT['nflstats.mine'] = M
    logs = js('nflx.js')['logs']; ids = set(logs)
    for f_ in os.listdir(f'{a.site}/data'):
        if f_.startswith('nprof.'): D = json.load(open(f'{a.site}/data/{f_}')); ids |= set(D['p']); logs.update({k: v for k, v in D['p'].items() if k not in logs})
    ids |= {str(x) for t in once('ros', lambda: get(f'{SL}/league/{LG}/rosters')) for x in t['players'] or [] if str(x).isdigit()}  # including anyone added since the site was built
    ov = {}
    for pid in ids:
        o, q, k = {}, P.get(pid) or {}, logs.get(pid, {})
        if W.get(pid):
            o['g'] = gstr(W[pid]); prev = (k.get('lr') or ',,,,,').split(',')[3:]; o['lr'] = f'{fmt(T[pid][1])},{T[pid][2]},{R[pid]},' + ','.join((prev + ['', '', ''])[:3])
        if q:
            tm = q.get('team') or ''; o['inj'] = (q.get('injury_status') or '') if tm else ''; o['num'] = q.get('number') if tm else None; o['team'] = {'LA': 'LAR', 'JAC': 'JAX'}.get(tm, tm)
        o = {x: y for x, y in o.items() if x in ('inj', 'num', 'team') or y}; o and ov.__setitem__(pid, o)
    AL = collections.defaultdict(lambda: collections.defaultdict(float)); GP = collections.defaultdict(set); fx = lambda t: {'LA': 'LAR', 'JAC': 'JAX', 'WSH': 'WAS'}.get(t, t)  # fantasy points each team gives up a game, by position
    for pid, g in W.items():
        for w, tm, opp, fp, st_, pos in g:
            q = 'DEF' if pid.isalpha() else 'RB' if pos == 'FB' else pos
            if q not in ('QB', 'RB', 'WR', 'TE', 'K', 'DEF') or not opp: continue
            AL[fx(opp)][q] += fp; GP[fx(opp)].add(w)
    fpa = {t: {q: round(v / len(GP[t]), 1) for q, v in x.items()} for t, x in AL.items() if len(t) <= 3}; need(len(fpa) == 32, f'{len(fpa)} teams in points allowed')
    need(sum('g' in o for o in ov.values()) >= 350, 'too few game logs'); OUT['_nfl'] = {'through': done, 'full': thru, 'updated': TODAY, 'p': ov, 'fpa': fpa}; return f'through week {done}'

@part('advprof')  # the advanced numbers inside player profiles
def advprof():
    W, _ = weekly(); F = finals(); A0 = js('nfladv.js'); KEYS = A0['keys']; TK = ('rush_att', 'rec_tgt', 'rec_air_yd', 'rush_rz_att', 'rec_rz_tgt'); TW = collections.defaultdict(collections.Counter); pos = {p: next((x[5] for x in reversed(g) if x[5]), None) for p, g in W.items()}
    for pid, g in W.items():
        if pid.isalpha() or not pid.isdigit(): continue  # skip Sleeper's own team totals, or shares would be halved
        for w, tm, opp, fp, s, p in g:
            for k in TK: TW[(w, tm)][k] += s.get(k, 0)
    d = lambda x, y: x / y if y else None; r4 = lambda v: None if v is None else round(v, 4) if abs(v) < 10 else round(v, 2) if abs(v) < 100 else round(v, 1)
    def adv(pid):
        P = pos[pid]; g = [x for x in W[pid] if played(x[4]) or P == 'DEF' and x[4].get('gp')]; n = len(g)
        if not n or P not in ('QB', 'RB', 'WR', 'TE', 'K', 'DEF'): return None
        S = collections.Counter(); [S.update({k: v for k, v in x[4].items() if isinstance(v, (int, float))}) for x in g]; T = collections.Counter(); [T.update(TW[(x[0], x[1])]) for x in g]
        fps = [x[3] for x in g]; fl, bo = {'QB': (15, 25), 'K': (8, 12), 'DEF': (5, 10)}.get(P, (10, 20)); pool = n >= 4
        M = {'gp': n, 'ppg': sum(fps) / n, 'floor': sum(f >= fl for f in fps) / n, 'boom': sum(f >= bo for f in fps) / n, 'snap': (lambda L: sum(L) / len(L) if L else None)([x[4]['off_snp'] / x[4]['tm_off_snp'] for x in g if x[4].get('off_snp') and x[4].get('tm_off_snp')])}; at, ra, tg, rc = S['pass_att'], S['rush_att'], S['rec_tgt'], S['rec']
        if P == 'QB':
            if not at: return None
            c = lambda v: max(0, min(2.375, v)); cm, yp, td, it = S['pass_cmp'] / at, S['pass_yd'] / at, S['pass_td'] / at, S['pass_int'] / at; pool = pool and at >= 80
            M.update(ypa=yp, aya=(S['pass_yd'] + 20 * S['pass_td'] - 45 * S['pass_int']) / at, cmp=cm, rtg=(c((cm - .3) * 5) + c((yp - 3) * .25) + c(td * 20) + c(2.375 - it * 25)) / 6 * 100, cay=S['pass_air_yd'] / at, fdr=S['pass_fd'] / at, tdr=td, intr=it, sackr=S['pass_sack'] / (at + S['pass_sack']), rypg=S['rush_yd'] / n, rapg=ra / n, rtd=S['rush_td'], rzpg=(S['pass_rz_att'] + S['rush_rz_att']) / n, apg=at / n, g300=sum(x[4].get('pass_yd', 0) >= 300 for x in g) / n)
        elif P == 'RB':
            pool = pool and ra + tg >= 40
            M.update(rshare=d(ra, T['rush_att']), tshare=d(tg, T['rec_tgt']), rzshare=d(S['rush_rz_att'] + S['rec_rz_tgt'], T['rush_rz_att'] + T['rec_rz_tgt']), opg=(ra + tg) / n, ypc=d(S['rush_yd'], ra), yco=d(S['rush_yac'], ra), btk=d(S['rush_btkl'], ra), stuff=d(S['rush_tkl_loss'], ra), rfdr=d(S['rush_fd'], ra), r40=S['rush_40p'], tpg=tg / n, catch=d(rc, tg), ypt=d(S['rec_yd'], tg), yac=d(S['rec_yar'], rc), fpo=d(sum(fps), ra + tg), g100=sum(x[4].get('rush_yd', 0) + x[4].get('rec_yd', 0) >= 100 for x in g) / n)
        elif P in ('WR', 'TE'):
            pool = pool and tg >= 20; ts, ay = d(tg, T['rec_tgt']), d(S['rec_air_yd'], T['rec_air_yd'])
            M.update(tshare=ts, ayshare=ay, wopr=1.5 * ts + .7 * ay if ts is not None and ay is not None else None, rzshare=d(S['rec_rz_tgt'], T['rec_rz_tgt']), tpg=tg / n, catch=d(rc, tg), ypt=d(S['rec_yd'], tg), ypr=d(S['rec_yd'], rc), yac=d(S['rec_yar'], rc), ayr=d(S['rec_air_yd'], rc), fdpt=d(S['rec_fd'], tg), drop=d(S['rec_drop'], tg), tdr=d(S['rec_td'], tg), big=(S['rec_20_29'] + S['rec_30_39'] + S['rec_40p']) / n, g100=sum(x[4].get('rec_yd', 0) >= 100 for x in g) / n)
        elif P == 'K': f5 = S['fgm_50p'] or S['fgm_50_59'] + S['fgm_60p']; M.update(fgp=d(S['fgm'], S['fga']), fga=S['fga'] / n, fg50=f5, fg40=S['fgm_40_49'] + f5, xpp=d(S['xpm'], S['xpa']))
        else: M.update(pa=S['pts_allow'] / n, ya=S['yds_allow'] / n, skpg=S['sack'] / n, tapg=(S['int'] + S['fum_rec']) / n, dtd=S['def_td'] + S['def_st_td'])
        return M, pool
    y = str(SEASON); keep = {r[0] for rows in A0['S'][y].values() for r in rows} | {r[0] for rows in base(f'nadv.y{y}')['S'].values() for r in rows}; S = {}
    for pid in W:
        P = pos[pid] or ('DEF' if pid.isalpha() else None); m = adv(pid)
        if m and P in KEYS and (m[1] or pid in keep): S.setdefault(P, []).append([pid, int(m[1])] + [r4(m[0].get(k)) for k in KEYS[P]])
    need(sum(map(len, S.values())) >= .9 * sum(len(r) for r in A0['S'][y].values()), 'too few rows'); w = max(w for g in W.values() for w, *_ in g); OUT['_adv26'] = {'y': y, 'S': S, 'thru': w, 'asof': TODAY}; return f'through week {w}'

# ---------------------------------------------------------------- league: scoring by position, history
def matchups(): return once('mu', lambda: dict(zip(range(1, 19), many(lambda w: get(f'{SL}/league/{LG}/matchups/{w}') or [], range(1, 19)))))
def done_week(): # the last week with every NFL game final
    F = finals(); return max([w for w in range(1, 19) if any(x == w for x, t in F) and all(d for (x, t), (d, s) in F.items() if x == w)] or [0])
@part('league')
def lg():
    P, K = players(), base('_ids'); w1 = done_week(); need(w1 >= base('league.prod')['through'] or a.today, 'fewer finished weeks than before'); PO = ['DEF', 'K', 'QB', 'RB', 'TE', 'WR']; last = w1
    nm = lambda i: i if i.isalpha() else K['p'].get(i, [None])[0] or f"{P[i]['first_name']} {P[i]['last_name']}"; T = {}; top = {}
    po = lambda i: 'DEF' if i.isalpha() else (K['p'].get(i) or [0, ''])[1] or ((P.get(i) or {}).get('fantasy_positions') or [''])[0]
    agg = collections.defaultdict(lambda: [0, 0])
    for w in range(1, last + 1):
        for m in matchups()[w]:
            for i, v in (m['players_points'] or {}).items(): agg[(m['roster_id'], str(i))][0 if i in m['starters'] else 1] += v
    for (r, i), (s, b) in agg.items():
        p = po(i)
        if p not in PO: continue
        x = T.setdefault(str(r), {q: [0, 0] for q in PO})[p]; x[0] += s; x[1] += b
        if s or b: top.setdefault(str(r), {q: [] for q in PO})[p].append([nm(i), round(s, 1), round(b, 1)])
    for r in top:
        for q in PO: top[r][q] = sorted(top[r][q], key=lambda z: -(z[1] + z[2]))[:4]
    OUT['league.prod'] = {**base('league.prod'), 'teams': {r: {q: [round(z, 1) for z in v] for q, v in x.items()} for r, x in T.items()}, 'top': top, 'through': last, 'updated': TODAY}
    fp = {'QB', 'RB', 'WR', 'TE', 'K'}; who = {i: [f"{p.get('first_name', '')} {p.get('last_name', '')}".strip(), 'RB' if q == 'FB' else q, {'LA': 'LAR', 'JAC': 'JAX'}.get(p.get('team') or '', p.get('team') or ''), p.get('age'), p.get('years_exp')] for i, p in P.items() if i.isdigit() and (p.get('team') or i in K['p']) for q in [next((x for x in [p.get('position'), *(p.get('fantasy_positions') or [])] if x in fp or x == 'FB'), None)] if q}
    need(len(who) >= .5 * len(K['p']), 'the player list is too short'); OUT['_ids'] = {**K, 'p': {**K['p'], **who}}
    # ---- history: finished weeks, playoff bracket, trades and moves ----
    H = base('hist.current'); D = H['data']; px = H['px']; ix = {p: i for i, p in enumerate(px)}; B = '0123456789abcdefghijklmnopqrstuvwxyz'; DN = K['d']
    def b36(n):
        s = ''
        while n: n, r = divmod(n, 36); s = B[r] + s
        return s or '0'
    def code(i):
        i = str(i); name = f'{DN[i]}|DEF' if i.isalpha() else f'{nm(i)}|{po(i)}'
        if name not in ix: ix[name] = len(px); px.append(name)
        return b36(ix[name])
    t10 = lambda v: int(round((v or 0) * 10))
    for w in range(len(D['g']) + 1, last + 1):
        rows = []
        for m in sorted(matchups()[w], key=lambda m: m['roster_id']):
            pp = m['players_points'] or {}; bn = sorted(((v, i) for i, v in pp.items() if i not in m['starters']), reverse=True); rows.append(f"{m['roster_id']},{m['matchup_id'] or 0},{t10(m['points'])},{t10(sum(v for v, i in bn))},{code(bn[0][1])}:{t10(bn[0][0])}," + '.'.join(f'{code(i)}:{t10(pp.get(i, 0))}' for i in m['starters'] if i != '0'))
        rows and D['g'].append(';'.join(rows))
    D['wb'] = [[m['r'], m['m'], m.get('t1'), m.get('t2'), m.get('w'), m.get('l'), m.get('p') or 0] for m in get(f'{SL}/league/{LG}/winners_bracket')]; D['lb'] = [[m['r'], m['m'], m.get('t1'), m.get('t2'), m.get('w'), m.get('l'), m.get('p') or 0] for m in get(f'{SL}/league/{LG}/losers_bracket')]; D['st'] = league()['status']
    TX = [t for L in many(lambda w: get(f'{SL}/league/{LG}/transactions/{w}') or [], range(0, 19)) for t in L if t['status'] == 'complete']; have = collections.Counter(D['mv'].split(';')); c = lambda t, k: '+'.join(code(i) for i in (t[k] or {})) or '-'
    now = collections.Counter(' '.join([{'waiver': 'w', 'free_agent': 'f', 'commissioner': 'c'}[t['type']], str(t['leg']), str(r), c(t, 'adds'), c(t, 'drops'), str((t['settings'] or {}).get('waiver_bid') or 0)]) for t in sorted(TX, key=lambda t: t['created']) if t['type'] != 'trade' for r in t['roster_ids'][:1])
    need(not have - now, f'{sum((have - now).values())} saved moves are missing from Sleeper'); D['mv'] = ';'.join(D['mv'].split(';') + list((now - have).elements())); STATE['trades'] = [sum(t['type'] == 'trade' for t in TX), len(D['tr'])]
    for t in sorted((t for t in TX if t['type'] == 'trade'), key=lambda t: t['created'])[len(D['tr']):]:
        s = ''; n = t['created'] // 1000
        while n: n, r = divmod(n, 36); s = B[r] + s
        faab = [[w['sender'], w['receiver'], w['amount']] for w in t.get('waiver_budget') or []]; mv = ';'.join(f"{code(i)}>{r}" for i, r in (t['adds'] or {}).items()); D['tr'].append([t['leg'], s, t['roster_ids'], mv, [[p['season'], p['round'], p['roster_id'], p['previous_owner_id'], p['owner_id']] for p in t.get('draft_picks') or []], faab])
    H['updated'] = STAMP; OUT['hist.current'] = H; return f'through week {last}'

# ---------------------------------------------------------------- college stats
def prospects():  # name -> ESPN id, from everything the site already tracks
    def f():
        s = open(f'{a.site}/index.html', encoding='utf-8').read(); i = s.index('let CSTATS = ') + 13; C, _ = json.JSONDecoder().raw_decode(s[i:]); ids = {n: str(v[0]) for n, v in C.items() if v[0]}
        t = open(f'{a.site}/cstats-extra.js', encoding='utf-8').read(); docs = list(base('_gnew').values()) + json.JSONDecoder().raw_decode(t[t.index('concat(') + 7:])[0]
        for d in docs:
            if d.get('cs'): ids[d['name']] = str(d['cs'][0])
        for w in base('_gweek').values():
            for n, r in w.get('season_rows', {}).items(): ids[n] = str(r[0])
        return ids
    return once('prospects', f)
NUM = lambda v: float((re.search(r'-?\d+(\.\d+)?', str(v).replace(',', '')) or [0])[0])
ORD = ['completions', 'passingAttempts', 'passingYards', 'passingTouchdowns', 'interceptions', 'sacks', 'adjQBR', 'rushingAttempts', 'rushingYards', 'rushingTouchdowns', 'longRushing', 'receptions', 'receivingYards', 'receivingTouchdowns', 'longReception']
def glog(pid, y):  # one player's finished games of one season: (date, saved form, numbers, team id)
    num = NUM
    try: j = get(f'{ES}/common/v3/sports/football/college-football/athletes/{pid}/gamelog?season={y}')
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
    names = j.get('names') or []; ev = j.get('events') or {}; rows = {}
    if not isinstance(ev, dict): return None
    for s in j.get('seasonTypes') or []:
        if str(y) not in s.get('displayName', ''): continue
        post = bool(re.search('post|bowl', s.get('displayName', ''), re.I))
        for c in s['categories']:
            if c.get('type') == 'total': continue
            for e in c.get('events', []):
                if e['eventId'] in ev: rows[e['eventId']] = {**dict(zip(names, e['stats'])), '_post': post}
    out = []
    for k, v in rows.items():
        e = ev[k]; opp = e.get('opponent') or {}; own = (e.get('team') or {}); r = e.get('gameResult') or ''
        if r not in ('W', 'L', 'T'): continue
        d = dt.datetime.fromisoformat(e['gameDate'].replace('Z', '+00:00')) - dt.timedelta(hours=5); mine, his = (int(num(e['homeTeamScore'])), int(num(e['awayTeamScore']))) if str(own.get('id')) == str(e.get('homeTeamId')) else (int(num(e['awayTeamScore'])), int(num(e['homeTeamScore']))); g = [num(v.get(x, 0)) for x in ORD]
        o = [fmt(x) if x else '' for x in g]
        while o and o[-1] == '': o.pop()
        out.append((d.strftime('%Y%m%d'), f"{d.strftime('%m%d')}|{'@' if e.get('atVs') == '@' else ''}{opp.get('abbreviation', '')}|{r}{max(mine, his)}-{min(mine, his)}|{'P|' if v['_post'] else ''}F|{','.join(o)}", g, own.get('id')))
    return sorted(out)
def tstat(t, y):  # a college team's season totals
    num = NUM; C = get(f'{ES}/site/v2/sports/football/college-football/teams/{t}/statistics?season={y}')['results']['stats']['categories']; s = {x['name']: x for c in sorted(C, key=lambda c: c['name'] in ('passing', 'rushing')) for x in c['stats']}; v = lambda *k: next((int(num(s[x].get('value', s[x].get('displayValue')))) for x in k if x in s), 0)
    return [v('passingAttempts'), v('completions'), v('netPassingYards', 'passingYards'), v('passingTouchdowns'), v('rushingAttempts'), v('rushingYards'), v('rushingTouchdowns'), v('sacks')]
def srow(y, tm, g):  # a season line from its games
    z = [sum(x[2][i] for x in g) for i in range(15)]; iv = lambda i: int(z[i])
    return [y, tm, len(g), iv(0), iv(1), iv(2), iv(3), iv(4), iv(7), iv(8), iv(9), iv(11), iv(12), iv(13), sum(x[2][8] >= 200 for x in g), sum(x[2][12] >= 200 for x in g), sum(x[2][2] >= 400 for x in g)]
@part('college')
def college():
    y = SEASON; ids = prospects(); num = lambda v: float((re.search(r'-?\d+(\.\d+)?', str(v).replace(',', '')) or [0])[0])
    ab = {t['team']['id']: t['team']['abbreviation'] for t in get(f'{ES}/site/v2/sports/football/college-football/teams?limit=1000')['sports'][0]['leagues'][0]['teams']}
    one = lambda n: (n, glog(ids[n], y))
    R = dict(many(one, sorted(ids), 6)); act = {n: g for n, g in R.items() if g}; saved = {n for w in base('_gweek').values() for n in w['season_rows']}; need(len(act) >= .8 * len(saved), f'only {len(act)} players answered'); G, SR, TT, SAVED = {}, {}, {}, {}; [SAVED.update(w['season_rows']) for k, w in sorted(base('_gweek').items())]
    team = lambda t: (t, tstat(t, y))
    TS = dict(many(team, sorted({g[-1][3] for g in act.values() if g[-1][3]}), 4))
    for n, g in act.items():
        T = g[-1][3]; G[n] = [x[1] for x in g]
        SR[n] = [ids[n], srow(y, ab.get(T, ''), g)]
        old = SAVED.get(n)
        if old and old[1][0] == y and old[1][2] > len(g): SR[n] = old  # ESPN's log is missing a game we already have
        if T in TS and TS[T][0]: TT[n] = TS[T]
    W = base('_gweek'); W['auto'] = {'kind': 'gweek', 'season': y, 'games': G, 'season_rows': SR, 'team': TT, 'tfix': True, 'through': TODAY}; OUT['_gweek'] = W; return f"games through {max(g[-1][0] for g in act.values())}, {len(act)} players"

pn = lambda x: re.sub(r'(jr|sr|iii|ii|iv|v)$', '', re.sub(r'[^a-z]', '', x.lower()))
@part('newc')  # ranked prospects the dashboard has no college numbers for yet: find them on ESPN and take their whole history
def newc():
    have = {pn(n) for n in prospects()}; L = [t for t in json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/tracked.json')) if pn(t[0]) not in have]; prev = before('_gnew') or {}; G = {**base('_gnew')}; why = {}; ab = {t['team']['id']: t['team']['abbreviation'] for t in get(f'{ES}/site/v2/sports/football/college-football/teams?limit=1000')['sports'][0]['leagues'][0]['teams']}; TS = {}
    CS = f'{ES}/common/v3/sports/football/college-football/athletes'; sch = lambda x: re.sub(r'[^a-z]', '', {'Cal': 'California', 'UC-Davis': 'UC Davis'}.get(x, re.sub(r' \(.*', '', x)).lower())
    def find(t):  # the name, the position and the school all have to match
        name, pos, school = t[:3]; seen = []
        if len(t) > 3 and str(t[3]).isdigit(): return str(t[3]), None
        for q in dict.fromkeys([name, re.sub(r'\s+(Jr\.?|Sr\.?|I{1,3}|IV|V)$', '', name), name.replace("'", ''), *t[3:]]):
            try: R = get(f'{ES}/search/v2?limit=10&query=' + urllib.parse.quote(q), tries=2).get('results', [])
            except Exception: continue
            for pid in dict.fromkeys(m[1] for r in R for c in r.get('contents', []) for m in [re.search(r'~l:23~a:(\d+)', c.get('uid', ''))] if m):
                try: b = get(f'{CS}/{pid}')['athlete']
                except Exception: continue
                tm, po = (b.get('team') or {}).get('displayName', ''), (b.get('position') or {}).get('abbreviation', ''); seen.append([pid, b.get('displayName'), po, tm])
                if pn(b.get('displayName', '')) in {pn(x) for x in (name, *t[3:])} and sch(tm).startswith(sch(school)) and po in (pos, 'ATH', 'FB'): return pid, b
        return None, seen
    def one(t):
        name = t[0]; k = re.sub(r'[^a-z]+', '-', name.lower()).strip('-'); old = prev.get(k); pid, b = (str(old['cs'][0]), None) if old and old.get('cs') else find(t)
        if not pid: return name, k, None, b
        b = b or get(f'{CS}/{pid}')['athlete']; g, c, tt = {}, [], {}
        for y in range(SEASON - 4, SEASON + 1):
            r = glog(pid, y)
            if not r: continue
            T = r[-1][3]; g[str(y)] = [x[1] for x in r]; c.append(srow(y, ab.get(str(T), (b.get('team') or {}).get('abbreviation', '')), r))
            try: v = TS.setdefault((T, y), None) or tstat(T, y); TS[(T, y)] = v
            except Exception: v = None
            if v and v[0]: tt[str(y)] = v
        if not c: return name, k, None, 'no college games: ' + pid
        return name, k, {'kind': 'gfull', 'tfix': True, 'name': name, 'cs': [pid, c], 'gl': {'b': [b.get('displayHeight') or '', re.sub(r'\s*lbs$', '', b.get('displayWeight') or ''), b.get('displayExperience') or ''], 'u': '', 'g': g, 't': tt}}, None
    for name, k, d, w in many(one, L, 5):
        if d: G[k] = d
        else: why[name] = w
    OUT['_gnew'] = G; OUT['_newc'] = {'updated': TODAY, 'missing': why}; return f'{len(L) - len(why)} added, {len(why)} not found'

# ---------------------------------------------------------------- news: headlines and links only
CUT = lambda days: (dt.date.fromisoformat(TODAY) - dt.timedelta(days=days)).isoformat()
rel = lambda u: re.sub(r'^https?://(www\.)?espn\.com', '', u or '').split('?')[0]
def tags(h):
    x = h.lower(); o = [t for t, p in (('inj', r'injur|surgery|out for|torn|acl|concussion|ruled out|questionable'), ('draft', r'\bdraft|mock|combine|prospect'), ('portal', r'transfer|portal|commit'), ('award', r'heisman|award|all-america|player of the'), ('off', r'arrest|suspend|charged|lawsuit')) if re.search(p, x)]; return ','.join(o) or 'news'
@part('news')
def news():
    y = int(TODAY[:4]); n0 = [0, 0]
    # NFL: every rostered player
    ros = {str(x) for t in once('ros', lambda: get(f'{SL}/league/{LG}/rosters')) for x in t['players'] or []}; P = players(); al = {v: k for k, v in base('nflstats.mine').get('alias', {}).items()}; X = js('nflx.js')['logs']; sh = {f'b{i}': before(f'nnews.b{i}') for i in range(10)}
    try: IDS = {r['sleeper_id']: r['espn_id'] for r in csv.DictReader(io.StringIO(get('https://raw.githubusercontent.com/dynastyprocess/data/master/files/db_playerids.csv', raw=True).decode())) if r['sleeper_id'].isdigit() and r['espn_id'].isdigit()}
    except Exception: IDS = {}  # the public id list only fills gaps
    eid = lambda i: (X.get(i) or {}).get('espn') or (P.get(i) or {}).get('espn_id') or IDS.get(i)
    def nf(i):
        e = eid(i)
        if not e: return i, []
        try: return i, get(f'{ES}/fantasy/v2/games/ffl/news/players?playerId={e}&limit=25', tries=2).get('feed', [])
        except urllib.error.HTTPError as e: return i, [] if e.code == 404 else None
        except Exception: return i, None
    def nt(i):  # stories ESPN has tagged to him, the same source the prospects use
        e = eid(i)
        if not e: return i, []
        try: return i, get(f'https://now.core.api.espn.com/v1/sports/news?athletes={e}&limit=30', tries=2).get('headlines', [])
        except Exception: return i, []
    tagged = dict(many(nt, sorted(i for i in ros if i.isdigit()), 4)); L = many(nf, sorted(i for i in ros if i.isdigit()), 4); need(sum(v is None for i, v in L) < .2 * len(L), 'ESPN refused too many news requests')
    for i, feed in L:
        b = sh['b' + i[-1]]; cur = b['players'].get(i, []); seen = {r[4] for r in cur if len(r) > 4}
        for f in (feed or []) + (tagged.get(i) or []):
            u = rel(((f.get('links') or {}).get('web') or {}).get('href')); 
            if f.get('type') in ('Rotowire', 'Media') or (f.get('published') or '')[:10] < CUT(183) or not u.startswith('/') or '/story/' not in u or not f.get('headline') or u in seen: continue
            me = ((P.get(i) or {}).get('last_name') or '~~').lower() in f['headline'].lower(); cur.append([f['published'][5:10], 0 if me else 1, f['headline'], '', u, f.get('byline') or '']); seen.add(u); n0[0] += 1
        if eid(i): b.setdefault('espn', {})[i] = str(eid(i))
        md = lambda r: ('0' if r[0] > CUT(-3)[5:] else '1') + r[0]; cur = sorted(cur, key=md, reverse=True); own = [r for r in cur if len(r) < 3 or not r[1]][:20]; oth = [r for r in cur if len(r) > 2 and r[1]][:max(10, 25 - len(own))]; b['players'][i] = sorted(own + oth, key=md, reverse=True)
    for k, b in sh.items(): b['updated'] = TODAY; b['yr'] = b.get('yr', y); OUT['nnews.' + k] = b
    # college: every tracked prospect, plus football headlines that name them
    M = before('cnews.main'); ids = {**M.get('ids', {}), **prospects()}; feed = get(f'{ES}/site/v2/sports/football/college-football/news?limit=100').get('articles', []) + get(f'{ES}/site/v2/sports/football/nfl/news?limit=100').get('articles', [])
    def cn(n):
        try: return n, get(f'https://now.core.api.espn.com/v1/sports/news?athletes={ids[n]}&limit=20', tries=2).get('headlines', [])
        except urllib.error.HTTPError as e: return n, [] if e.code == 404 else None  # 404: ESPN has no stories tagged to him
        except Exception: return n, None
    L = many(cn, sorted(ids), 4); need(sum(v is None for i, v in L) < .2 * len(L), 'ESPN refused too many college news requests')
    for n, H in L:
        i = str(ids[n]); D = before(f'cnews.a{i}') or {'id': i, 'kind': 'cnews2', 'name': n, 'items': []}; seen = {r[5] for r in D['items']}; full = re.sub(r'\s+(jr\.?|sr\.?|i{1,3}|iv)$', '', n, flags=re.I).lower(); add = 0
        for f, m in [(x, 0) for x in H or []] + [(x, 1) for x in feed if full in (x.get('headline', '') + ' ' + x.get('description', '')).lower()]:
            u = rel(((f.get('links') or {}).get('web') or {}).get('href')); d = (f.get('published') or '')[:10]
            if '/story/' not in u or u in seen or d < CUT(183) or f.get('type') == 'Media': continue
            D['items'].append([d, tags(f['headline']), 0 if full.split()[-1] in f['headline'].lower() else 1, f['headline'], '', u, f.get('byline') or '']); seen.add(u); add += 1
        D['items'] = sorted((r for r in D['items'] if r[0] >= CUT(200)), key=lambda r: r[0], reverse=True)[:40]; D['updated'] = TODAY; n0[1] += add; OUT[f'cnews.a{i}'] = D
        if D['items']: M['idx'][n] = [i, len(D['items']), D['items'][0][0]]
        mine = [r for r in D['items'] if not r[2]][:1]
        if mine: M['players'][n] = [f'{mine[0][0]}|{mine[0][3]}']
    M['ids'] = ids; M['updated'] = TODAY; OUT['cnews.main'] = M; return f'{n0[0]} new NFL and {n0[1]} new college headlines'

# ---------------------------------------------------------------- NFL draft order, worked out from the standings
@part('order')
def order():
    D = base('nfl.draft'); wk = week_now(); T = {'WSH': 'WAS', 'LA': 'LAR', 'JAC': 'JAX'}; ab = lambda x: T.get(x, x); games = []
    if wk > 18: raise Skip('regular season over: playoff results now set the order, so the last order stays')
    for w in range(1, 19):
        for e in get(f'{ES}/site/v2/sports/football/nfl/scoreboard?seasontype=2&week={w}&dates={SEASON}').get('events', []): c = e['competitions'][0]['competitors']; games.append((ab(c[0]['team']['abbreviation']), float(c[0].get('score') or 0), ab(c[1]['team']['abbreviation']), float(c[1].get('score') or 0), e['status']['type']['state'] == 'post', e['date']))
    def pct(gs):
        R = collections.defaultdict(lambda: [0, 0])
        for x, s, y, t, d, _ in gs:
            if d: R[x][1] += 1; R[y][1] += 1; R[x][0] += 1 if s > t else .5 if s == t else 0; R[y][0] += 1 if t > s else .5 if s == t else 0
        return {t: v[0] / v[1] for t, v in R.items()}
    def ranked(gs):
        W = pct(gs); opp = collections.defaultdict(list); [(opp[x].append(y), opp[y].append(x)) for x, s, y, t, d, _ in games]; sos = {t: sum(W[o] for o in opp[t]) / len(opp[t]) for t in W}; inn = set()
        for conf in SEED: inn |= set(conf)
        return sorted(W, key=lambda t: (t in inn, W[t], sos[t]))
    ST = get(f'{ES}/v2/sports/football/nfl/standings?season={SEASON}'); SEED = []
    for c in ST['children']:
        E = [(next((s['value'] for s in x['stats'] if s['name'] == 'playoffSeed'), 99), ab(x['team']['abbreviation'])) for x in (c['standings']['entries'] if 'standings' in c else [z for d in c['children'] for z in d['standings']['entries']])]; SEED.append([t for s, t in sorted(E)[:7]])
    now = ranked(games); need(len(now) == 32, f'{len(now)} teams in the standings'); own = D.get('orig')
    if not own:  # work out whose pick each one was first: teams with the same record share a run of slots, so match owners to them inside each run
        G0 = [g for g in games if g[5] < D['updated']]; R0 = ranked(G0); W0 = pct(G0); inn = set(sum(SEED, [])); run = []; own = []
        for t in R0:
            if run and run[-1][0] == (t in inn, W0[t]): run[-1][1].append(t)
            else: run.append(((t in inn, W0[t]), [t]))
        for x, z in D['roundBounds']:
            O = [ab(o) for o in D['order'][x - 1:z]]; i = 0; res = []
            for _, mem in run:
                o = O[i:i + len(mem)]; left = list(mem); m = [None] * len(o)
                for q, w in enumerate(o):
                    if w in left: m[q] = w; left.remove(w)
                m = [v or left.pop(0) for v in m]; res += [[v, w, 0] for v, w in zip(m, o)]; i += len(mem)
            own += res + [[w, w, 1] for w in O[32:]]
        need(len(own) == len(D['order']), 'could not match the saved order'); STATE['r1'] = [p for p in own[:32] if p[0] != p[1]]; STATE['moved'] = [sum(p[0] != p[1] for p in own[x - 1:z]) for x, z in D['roundBounds']]
    pos = {t: i for i, t in enumerate(now)}; out = []
    for r, (x, z) in enumerate(D['roundBounds']):
        L = own[x - 1:z]; reg = [p for p in L if not p[2]]; reg.sort(key=lambda p: pos[p[0]]); it = iter(reg); out += [p if p[2] else next(it) for p in L]
    D['order'] = [p[1] for p in out]; D['orig'] = out; D['updated'] = STAMP; D['orderSource'] = 'Worked out from the NFL standings: record, then strength of schedule. Approximate until the league sets it.'; OUT['nfl.draft'] = D; return ' '.join(now[:5])

# ---------------------------------------------------------------- advanced analytics (play-by-play)
@part('adv')
def adv():
    d = os.path.abspath(a.out) + '/../adv-work'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); here = os.path.dirname(os.path.abspath(__file__)); subprocess.run([sys.executable, here + '/adv_files.py', d, str(SEASON)], check=True, timeout=1500); subprocess.run([sys.executable, here + '/build_adv.py', TODAY], cwd=d, check=True, timeout=1500); N = json.load(open(d + '/adv.json')); O = json.load(open(a.site + '/adv.json')); y = str(SEASON)
    need(N['keys'] == O['keys'], 'the columns changed'); need(len(N['per'][y]) >= .9 * len(O['per'][y]), 'too few players'); need(N['meta']['through'] >= O['meta']['through'] or a.today, 'older than what the site has')
    for k in ('dv',): N[k] = O[k]
    OUT['_adv'] = N; return f"through week {N['meta']['through']}"

if __name__ == '__main__':
    os.makedirs(a.out, exist_ok=True); only = [x for x in a.only.split(',') if x]; M = json.load(open(a.prev + '/manifest.json')) if os.path.exists(a.prev + '/manifest.json') else {}; res = {}; bv = re.search(r'site\.js\?v=(\w+)', open(a.site + '/index.html').read())[1]
    if M.get('base') != bv: M = {}  # the site itself was updated since: start from its data
    for n, f in PARTS.items():
        if only and n not in only: continue
        t = time.time(); had = set(OUT)
        try: msg = f(); res[n] = {'ok': True, 'at': STAMP, 'note': msg, 'files': sorted(set(OUT) - had)}
        except Exception as e:
            [OUT.pop(k) for k in set(OUT) - had]; res[n] = {**(M.get('parts', {}).get(n) or {}), 'ok': isinstance(e, Skip), 'tried': STAMP, 'error': f'{type(e).__name__}: {e}'[:200]}
            if not isinstance(e, Skip): traceback.print_exc()
        print(n, 'ok' if res[n]['ok'] else 'FAILED', res[n].get('note') if res[n].get('at') == STAMP else res[n].get('error'), f'{time.time() - t:.0f}s', flush=True)
    files = {}
    for n, r in res.items():
        for k in r.get('files', []):
            if k in OUT: open(f'{a.out}/{k}.json', 'w', encoding='utf-8').write(json.dumps(OUT[k], ensure_ascii=False, separators=(',', ':')))
            elif os.path.exists(f'{a.prev}/{k}.json'): shutil.copy(f'{a.prev}/{k}.json', f'{a.out}/{k}.json')  # last good copy
            else: continue
            files[k] = hashlib.sha256(open(f'{a.out}/{k}.json', 'rb').read()).hexdigest()[:10]
    json.dump({'base': bv, 'at': STAMP, 'parts': res, 'files': files}, open(a.out + '/manifest.json', 'w'), indent=1); bad = [n for n, r in res.items() if not r['ok']]
    if len(bad) == len(res): sys.exit('every part failed')
