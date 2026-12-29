"""Build adv.json for the Advanced Analytics tab from nflverse data.
Sources: nflverse pbp, NGS, PFR advstats, snap counts, players, stats_player (history), Sleeper players.
"""
import json, re, math, datetime
import numpy as np, pandas as pd

SC = dict(rec=0.5, rec_yd=0.1, rec_td=6, rush_yd=0.1, rush_td=6, pass_yd=0.04, pass_td=4, pass_int=-2, fum_lost=-2, two=2)
POS = ["QB", "RB", "WR", "TE"]
SEASONS = [2024, 2025, 2026]

def norm(n):
    n = str(n or "").lower()
    n = re.sub(r"[.'`’]", "", n)
    n = re.sub(r"\b(jr|sr|ii|iii|iv|v)\b", "", n)
    return re.sub(r"[^a-z]", "", n)

players = pd.read_csv("players.csv", low_memory=False)
players = players[players.position.isin(POS) | players.position_group.isin(["QB", "RB", "WR", "TE"])]
pfr2g = dict(zip(players.pfr_id.dropna(), players.gsis_id[players.pfr_id.notna()]))
pinfo = players.set_index("gsis_id")

# ---------- Sleeper id map ----------
sl = json.load(open("sleeper_players.json"))
sl_by_gsis, sl_by_key = {}, {}
for sid, v in sl.items():
    if v.get("position") not in POS: continue
    if v.get("gsis_id"): sl_by_gsis[str(v["gsis_id"]).strip()] = sid
    k = norm(v.get("full_name") or (str(v.get("first_name", "")) + str(v.get("last_name", "")))) + "|" + v["position"]
    if v.get("active") or k not in sl_by_key: sl_by_key[k] = sid

# ---------- play by play ----------
cols = ["season", "week", "game_id", "posteam", "play_type", "yardline_100", "down", "qb_dropback", "qb_scramble", "sack",
        "pass_attempt", "rush_attempt", "complete_pass", "air_yards", "yards_after_catch", "yards_gained", "passing_yards", "receiving_yards", "rushing_yards",
        "epa", "qb_epa", "cp", "cpoe", "success", "first_down", "touchdown", "pass_touchdown", "rush_touchdown", "interception",
        "fumble_lost", "fumbled_1_player_id", "passer_player_id", "receiver_player_id", "rusher_player_id", "xyac_mean_yardage",
        "two_point_conv_result", "season_type"]
pbps = []
for y in SEASONS:
    d = pd.read_parquet(f"pbp_{y}.parquet", columns=[c for c in cols])
    pbps.append(d[d.season_type == "REG"])
P = pd.concat(pbps, ignore_index=True)
P = P[P.play_type.isin(["pass", "run"]) | (P.sack == 1)].copy()
P["yl"] = P.yardline_100
for c in ["air_yards", "yards_after_catch", "yards_gained", "passing_yards", "receiving_yards", "rushing_yards", "epa", "qb_epa", "cp", "cpoe", "xyac_mean_yardage"]:
    P[c] = pd.to_numeric(P[c], errors="coerce")
for c in ["qb_dropback", "qb_scramble", "sack", "pass_attempt", "rush_attempt", "complete_pass", "success", "first_down", "touchdown", "pass_touchdown", "rush_touchdown", "interception", "fumble_lost"]:
    P[c] = P[c].fillna(0).astype(float)

tgt = P[(P.pass_attempt == 1) & (P.sack == 0) & P.receiver_player_id.notna()].copy()
rush = P[(P.rush_attempt == 1) & P.rusher_player_id.notna()].copy()
rush["scr"] = rush.qb_scramble
drop = P[(P.qb_dropback == 1)].copy()
drop["qb"] = drop.passer_player_id.fillna(drop.rusher_player_id)

# fantasy points per play
tgt["fp_rec"] = tgt.complete_pass * SC["rec"] + tgt.receiving_yards.fillna(0) * SC["rec_yd"] + tgt.pass_touchdown * SC["rec_td"]
rush["fp"] = rush.rushing_yards.fillna(0) * SC["rush_yd"] + rush.rush_touchdown * SC["rush_td"]
tgt["fp_pass"] = tgt.passing_yards.fillna(0) * SC["pass_yd"] + tgt.pass_touchdown * SC["pass_td"] + tgt.interception * SC["pass_int"]

# ---------- expected fantasy points model (fit on 2024-26 pooled) ----------
def ab(a):
    a = np.nan_to_num(a, nan=0)
    return np.digitize(a, [-3, 0, 5, 10, 15, 20, 30, 40])
def yb(y):
    return np.digitize(np.nan_to_num(y, nan=50), [3, 6, 11, 21, 41, 61, 81])
tgt["ab"], tgt["yb"] = ab(tgt.air_yards), yb(tgt.yl)
rush["yb"] = yb(rush.yl)
rush["isqb"] = rush.scr  # scrambles separate table
mt = tgt.groupby(["ab", "yb"]).agg(x=("fp_rec", "mean"), xtd=("pass_touchdown", "mean"), xp=("fp_pass", "mean")).reset_index()
tgt = tgt.merge(mt, on=["ab", "yb"], how="left")
mr = rush.groupby(["yb", "scr"]).agg(xr=("fp", "mean"), xrtd=("rush_touchdown", "mean"), xry=("rushing_yards", "mean")).reset_index()
rush = rush.merge(mr, on=["yb", "scr"], how="left")
tgt["catch_oe"] = tgt.complete_pass - tgt.cp
tgt["yacoe"] = np.where(tgt.complete_pass == 1, tgt.yards_after_catch - tgt.xyac_mean_yardage, np.nan)

# ---------- games / team denominators ----------
snaps = []
for y in SEASONS:
    s = pd.read_csv(f"snap_{y}.csv")
    s = s[s.game_type == "REG"]
    s["gsis"] = s.pfr_player_id.map(pfr2g)
    snaps.append(s)
S = pd.concat(snaps, ignore_index=True)
S = S[S.gsis.notna() & (S.offense_snaps > 0)]
# team-game denominators
team_g = P.groupby(["season", "week", "posteam"]).agg(t_drop=("qb_dropback", "sum")).reset_index()
tg2 = tgt.groupby(["season", "week", "posteam"]).agg(t_tgt=("pass_attempt", "size"), t_air=("air_yards", "sum"), t_rz=("yl", lambda s: (s <= 20).sum())).reset_index()
rg2 = rush[rush.scr == 0].groupby(["season", "week", "posteam"]).agg(t_car=("rush_attempt", "size")).reset_index()
TG = team_g.merge(tg2, how="left").merge(rg2, how="left").fillna(0)
TG["posteam"] = TG.posteam.replace({"LA": "LAR"})  # play-by-play says LA, snap counts are mapped to LAR
week_of = P.groupby(["season", "game_id"]).week.first()
S["week"] = S.game_id.map(lambda g: int(g.split("_")[1]) if isinstance(g, str) else None)

through = int(P[P.season == 2026].week.max())
L5 = list(range(through - 4, through + 1))

def periods():
    for y in SEASONS:
        yield str(y), y, None
    yield "2026L5", 2026, L5

# player-week participation from snaps + touches
def pw_index():
    a = S[["season", "week", "gsis", "team", "offense_pct"]].rename(columns={"team": "tm"})
    a["tm"] = a.tm.replace({"LA": "LAR", "LV": "LV", "JAC": "JAX"})
    return a
PW = pw_index()

def agg_period(y, weeks):
    sel = lambda d: d[(d.season == y) & (d.week.isin(weeks) if weeks else True)]
    t, r, dr = sel(tgt), sel(rush), sel(drop)
    pw = sel(PW)
    out = {}
    # receiving
    g = t.groupby("receiver_player_id")
    R = pd.DataFrame({
        "tgt": g.size(), "rec": g.complete_pass.sum(), "recyd": g.receiving_yards.sum(), "rectd": g.pass_touchdown.sum(),
        "air": g.air_yards.sum(), "rec1d": g.first_down.sum(), "recepa": g.epa.sum(), "rcsucc": g.success.mean(), "coe": g.catch_oe.mean(),
        "yacoe_sum": g.yacoe.sum(), "rztgt": g.yl.apply(lambda s: (s <= 20).sum()),
        "eztgt": g.apply(lambda d: ((d.air_yards >= d.yl) & d.air_yards.notna()).sum(), include_groups=False),
        "xfp_rec": g.x.sum(), "fp_rec": g.fp_rec.sum(), "xtd_rec": g.xtd.sum(), "deep": g.air_yards.apply(lambda s: (s >= 20).sum()),
    })
    # rushing (designed + scrambles)
    g = r.groupby("rusher_player_id")
    U = pd.DataFrame({
        "car": g.size(), "ryd": g.rushing_yards.sum(), "rtd": g.rush_touchdown.sum(), "rsucc": g.success.mean(),
        "expl": g.rushing_yards.apply(lambda s: (s >= 10).mean()), "stuff": g.rushing_yards.apply(lambda s: (s <= 0).mean()),
        "repa": g.epa.mean(), "r1d": g.first_down.sum(), "gl": g.yl.apply(lambda s: (s <= 5).sum()), "rzc": g.yl.apply(lambda s: (s <= 20).sum()),
        "xfp_rush": g.xr.sum(), "fp_rush": g.fp.sum(), "xtd_rush": g.xrtd.sum(), "scr": g.scr.sum(),
    })
    # QB dropbacks
    g = dr.groupby("qb")
    Q = pd.DataFrame({
        "db": g.size(), "qepa": g.qb_epa.mean(), "qsucc": g.success.mean(), "sacks": g.sack.sum(), "ints": g.interception.sum(),
        "att": g.pass_attempt.sum(),
    })
    pa = t.groupby("passer_player_id")
    Q2 = pd.DataFrame({"cpoe": pa.cpoe.mean(), "padot": pa.air_yards.mean(), "pyd": pa.passing_yards.sum(), "ptd": pa.pass_touchdown.sum(),
                       "xfp_pass": pa.xp.sum(), "fp_pass": pa.fp_pass.sum(), "deeprate": pa.air_yards.apply(lambda s: (s >= 20).mean()), "cmp": pa.complete_pass.sum()})
    ids = set(R.index) | set(U.index) | set(Q.index)
    # games & team denominators per player
    games = {}
    tgw = TG.set_index(["season", "week", "posteam"])
    for gid, d in pw.groupby("gsis"):
        rows = [tgw.loc[(y, w, tm)] for w, tm in zip(d.week, d.tm) if (y, w, tm) in tgw.index]
        games[gid] = dict(g=len(d), snap=float(d.offense_pct.mean()), t_drop=sum(x.t_drop for x in rows), t_tgt=sum(x.t_tgt for x in rows),
                          t_air=sum(x.t_air for x in rows), t_car=sum(x.t_car for x in rows), t_rz=sum(x.t_rz for x in rows), tm=d.tm.iloc[-1])
    # fumbles lost
    fl = sel(P)[sel(P).fumble_lost == 1].groupby("fumbled_1_player_id").size()
    for pid in ids:
        if pid not in pinfo.index: continue
        pos = pinfo.loc[pid, "position"]
        if isinstance(pos, pd.Series): pos = pos.iloc[0]
        if pos not in POS: continue
        G = games.get(pid)
        if not G or G["g"] == 0: continue
        o = {"pos": pos, "g": G["g"], "snap": G["snap"] if G["snap"] <= 1.5 else G["snap"] / 100, "tm": G["tm"]}
        rr = R.loc[pid] if pid in R.index else None
        uu = U.loc[pid] if pid in U.index else None
        qq = Q.loc[pid] if pid in Q.index else None
        q2 = Q2.loc[pid] if pid in Q2.index else None
        z = lambda v: float(v) if v is not None and not (isinstance(v, float) and math.isnan(v)) else None
        fp = 0.0; xfp = 0.0; td = 0.0; xtd = 0.0
        if rr is not None:
            o.update(tgt=int(rr.tgt), rec=int(rr.rec), recyd=z(rr.recyd), rectd=int(rr.rectd), air=z(rr.air), rec1d=int(rr.rec1d))
            o["tshare"] = rr.tgt / G["t_tgt"] if G["t_tgt"] else None
            o["ashare"] = rr.air / G["t_air"] if G["t_air"] else None
            o["wopr"] = 1.5 * o["tshare"] + 0.7 * o["ashare"] if o["tshare"] is not None and o["ashare"] is not None else None
            o["adot"] = rr.air / rr.tgt if rr.tgt else None
            o["ypt"] = rr.recyd / rr.tgt if rr.tgt else None
            o["ctch"] = rr.rec / rr.tgt if rr.tgt else None
            o["coe"] = z(rr.coe)
            o["yacoe"] = rr.yacoe_sum / rr.rec if rr.rec else None
            o["recepa"] = rr.recepa / rr.tgt if rr.tgt else None
            o["rcsucc"] = z(rr.rcsucc)
            o["ypd"] = rr.recyd / G["t_drop"] if G["t_drop"] else None  # YPRR proxy
            o["tpd"] = rr.tgt / G["t_drop"] if G["t_drop"] else None   # TPRR proxy
            o["fdpd"] = rr.rec1d / G["t_drop"] if G["t_drop"] else None
            o["rzts"] = rr.rztgt / G["t_rz"] if G["t_rz"] else None
            o["eztgt"] = int(rr.eztgt); o["rztgt"] = int(rr.rztgt)
            o["deeppct"] = rr.deep / rr.tgt if rr.tgt else None
            fp += rr.fp_rec; xfp += rr.xfp_rec; td += rr.rectd; xtd += rr.xtd_rec
        if uu is not None:
            des = uu.car - uu.scr
            o.update(car=int(uu.car), ryd=z(uu.ryd), rtd=int(uu.rtd), rsucc=z(uu.rsucc), expl=z(uu.expl), stuff=z(uu.stuff), repa=z(uu.repa), gl=int(uu.gl), rzc=int(uu.rzc), scr=int(uu.scr))
            o["ypc"] = uu.ryd / uu.car if uu.car else None
            o["cshare"] = des / G["t_car"] if G["t_car"] and pos != "QB" else None
            o["desr"] = des / G["g"]
            fp += uu.fp_rush; xfp += uu.xfp_rush; td += uu.rtd; xtd += uu.xtd_rush
        if pos != "QB" and (G["t_car"] + G["t_tgt"]):
            o["oshare"] = ((o.get("car") or 0) - (o.get("scr") or 0) + (o.get("tgt") or 0)) / (G["t_car"] + G["t_tgt"])
            o["tch"] = ((o.get("car") or 0) + (o.get("rec") or 0)) / G["g"]
        if qq is not None and pos == "QB":
            o.update(db=int(qq.db), qepa=z(qq.qepa), qsucc=z(qq.qsucc), sackr=qq.sacks / qq.db if qq.db else None, intr=qq.ints / qq.att if qq.att else None)
            o["dbg"] = qq.db / G["g"]
            if q2 is not None:
                o.update(cpoe=z(q2.cpoe), padot=z(q2.padot), pyd=z(q2.pyd), ptd=int(q2.ptd), deeprate=z(q2.deeprate))
                o["tdr"] = q2.ptd / qq.att if qq.att else None
                o["pfpg"] = q2.fp_pass / G["g"]
                fp += q2.fp_pass; xfp += q2.xfp_pass; td += q2.ptd
            o["rfpg"] = (uu.fp_rush / G["g"]) if uu is not None else 0
        fpl = int(fl.get(pid, 0)); fp += fpl * SC["fum_lost"]
        o["fp"] = fp; o["fpg"] = fp / G["g"]; o["xfp"] = xfp; o["xfpg"] = xfp / G["g"]; o["fpoe"] = fp - xfp; o["fpoeg"] = (fp - xfp) / G["g"]
        o["tds"] = td; o["xtds"] = xtd; o["tdoe"] = td - xtd
        if (o.get("tgt") or 0) >= 5 or (o.get("car") or 0) >= 10 or (o.get("db") or 0) >= 30: out[pid] = o
    return out

# ---------- NGS + PFR season merges ----------
ngr, ngu, ngp = pd.read_csv("ngs_receiving.csv.gz"), pd.read_csv("ngs_rushing.csv.gz"), pd.read_csv("ngs_passing.csv.gz")
ngr, ngu, ngp = [d[(d.week == 0) & (d.season_type == "REG")] for d in (ngr, ngu, ngp)]
pr, pu, pp = pd.read_csv("advstats_season_rec.csv"), pd.read_csv("advstats_season_rush.csv"), pd.read_csv("advstats_season_pass.csv")
def tot_rows(d, tc):
    d = d.copy(); d["_tot"] = d[tc].astype(str).str.match(r"^\dTM$")
    has = d.groupby(["season", "pfr_id"])["_tot"].transform("any")
    return d[~has | d._tot].drop(columns="_tot")
pr, pu, pp = tot_rows(pr, "tm"), tot_rows(pu, "tm"), tot_rows(pp, "team")

def add_season_extras(y, D):
    for _, x in ngr[ngr.season == y].iterrows():
        o = D.get(x.player_gsis_id)
        if o: o.update(sep=x.avg_separation, cush=x.avg_cushion, ngyacoe=x.avg_yac_above_expectation)
    for _, x in ngu[ngu.season == y].iterrows():
        o = D.get(x.player_gsis_id)
        if o and x.rush_attempts:
            o.update(ryoe=x.rush_yards_over_expected_per_att, box8=x.percent_attempts_gte_eight_defenders / 100, ttlos=x.avg_time_to_los, rpoe=x.rush_pct_over_expected)
    for _, x in ngp[ngp.season == y].iterrows():
        o = D.get(x.player_gsis_id)
        if o: o.update(ttt=x.avg_time_to_throw, aggr=x.aggressiveness / 100, ngcpoe=x.completion_percentage_above_expectation)
    a = pr[pr.season == y].groupby("pfr_id")[["tgt", "rec", "drop", "brk_tkl"]].sum()
    for pid_, x in a.iterrows():
        o = D.get(pfr2g.get(pid_))
        if o and x.rec: o.update(drop=x["drop"] / x.tgt if x.tgt else None, brkr=x.brk_tkl / x.rec)
    a = pu[pu.season == y].groupby("pfr_id")[["att", "ybc", "yac", "brk_tkl"]].sum()
    for pid_, x in a.iterrows():
        o = D.get(pfr2g.get(pid_))
        if o and x.att: o.update(ybca=x.ybc / x.att, ycoa=x.yac / x.att, brka=x.brk_tkl / x.att)
    q = pp[pp.season == y].copy(); q["pt_w"] = q.pocket_time * q.pass_attempts
    a = q.groupby("pfr_id")[["pass_attempts", "times_pressured", "bad_throws", "on_tgt_throws", "pt_w", "drops"]].sum()
    for pid_, x in a.iterrows():
        o = D.get(pfr2g.get(pid_))
        if o and x.pass_attempts and o.get("db"):
            o.update(pressr=x.times_pressured / o["db"], badr=x.bad_throws / x.pass_attempts, ontgt=x.on_tgt_throws / max(1, x.pass_attempts - x.drops) if x.on_tgt_throws else None, ptime=x.pt_w / x.pass_attempts if x.pt_w else None)
            if x.times_pressured and o.get("sackr") is not None:
                o["p2s"] = (o["sackr"] * o["db"]) / x.times_pressured

DATA = {}
for key, y, wk in periods():
    D = agg_period(y, wk)
    if wk is None: add_season_extras(y, D)
    DATA[key] = D
    print(key, len(D))

# ---------- player info ----------
INFO = {}
allids = set().union(*[set(d) for d in DATA.values()])
def age_on(bd, ref):
    try: b = datetime.date.fromisoformat(str(bd)[:10]); return round((ref - b).days / 365.25, 1)
    except Exception: return None
import sys; REF = datetime.date.fromisoformat(sys.argv[1])
for pid in allids:
    r = pinfo.loc[pid]
    if isinstance(r, pd.DataFrame): r = r.iloc[0]
    sid = sl_by_gsis.get(pid) or sl_by_key.get(norm(r.display_name) + "|" + str(r.position))
    dr = f"{int(r.draft_year)} R{int(r.draft_round)} #{int(r.draft_pick)}" if not pd.isna(r.draft_round) else ("UDFA" if not pd.isna(r.rookie_season) else "")
    INFO[pid] = dict(n=r.display_name, pos=r.position, sid=sid, age=age_on(r.birth_date, REF), ht=None if pd.isna(r.height) else int(r.height), wt=None if pd.isna(r.weight) else int(r.weight),
                     exp=None if pd.isna(r.years_of_experience) else int(r.years_of_experience), dr=dr, rook=None if pd.isna(r.rookie_season) else int(r.rookie_season),
                     tm=r.latest_team if isinstance(r.latest_team, str) else "", col=r.college_name if isinstance(r.college_name, str) else "")

# ---------- backtest: does year-N metric predict year-N+1 FP/G (league scoring)? ----------
def lg_fp(d):
    return (d.receptions * SC["rec"] + d.receiving_yards * SC["rec_yd"] + d.receiving_tds * SC["rec_td"] + d.rushing_yards * SC["rush_yd"] + d.rushing_tds * SC["rush_td"]
            + d.passing_yards * SC["pass_yd"] + d.passing_tds * SC["pass_td"] + d.passing_interceptions * SC["pass_int"]
            - (d.rushing_fumbles_lost + d.receiving_fumbles_lost + d.sack_fumbles_lost) * 2)
hist = []
for y in range(2018, 2027):
    d = pd.read_csv(f"stats_player_reg_{y}.csv", low_memory=False)
    d = d[d.position.isin(POS)].fillna(0)
    d["fpg"] = lg_fp(d) / d.games.replace(0, np.nan)
    d["season"] = y
    hist.append(d)
H = pd.concat(hist)
H["ypt"] = H.receiving_yards / H.targets.replace(0, np.nan)
H["ypc"] = H.rushing_yards / H.carries.replace(0, np.nan)
H["tpg"] = H.targets / H.games.replace(0, np.nan)
H["cpg"] = H.carries / H.games.replace(0, np.nan)
H["epa_db"] = H.passing_epa / (H.attempts + H.sacks_suffered).replace(0, np.nan)
H["recepa_t"] = H.receiving_epa / H.targets.replace(0, np.nan)
ng_r = pd.read_csv("ngs_receiving.csv.gz"); ng_r = ng_r[(ng_r.week == 0) & (ng_r.season_type == "REG")][["season", "player_gsis_id", "avg_separation", "avg_yac_above_expectation"]]
ng_u = pd.read_csv("ngs_rushing.csv.gz"); ng_u = ng_u[(ng_u.week == 0) & (ng_u.season_type == "REG")][["season", "player_gsis_id", "rush_yards_over_expected_per_att"]]
ng_p = pd.read_csv("ngs_passing.csv.gz"); ng_p = ng_p[(ng_p.week == 0) & (ng_p.season_type == "REG")][["season", "player_gsis_id", "completion_percentage_above_expectation", "aggressiveness"]]
H = H.merge(ng_r, left_on=["season", "player_id"], right_on=["season", "player_gsis_id"], how="left").drop(columns="player_gsis_id")
H = H.merge(ng_u, left_on=["season", "player_id"], right_on=["season", "player_gsis_id"], how="left").drop(columns="player_gsis_id")
H = H.merge(ng_p, left_on=["season", "player_id"], right_on=["season", "player_gsis_id"], how="left").drop(columns="player_gsis_id")
nxt = H[["player_id", "season", "fpg", "games"]].copy(); nxt["season"] -= 1
J = H.merge(nxt, on=["player_id", "season"], suffixes=("", "_n"))
J = J[(J.games >= 8) & (J.games_n >= 8)]
BT = {}
MET = {
    "WR": [("fpg", "FP/G (this year)"), ("target_share", "Target share"), ("wopr", "WOPR"), ("air_yards_share", "Air yards share"), ("tpg", "Targets / game"), ("ypt", "Yards / target"), ("recepa_t", "Rec EPA / target"), ("racr", "RACR"), ("avg_separation", "Separation"), ("avg_yac_above_expectation", "YAC over exp.")],
    "TE": [("fpg", "FP/G (this year)"), ("target_share", "Target share"), ("wopr", "WOPR"), ("tpg", "Targets / game"), ("ypt", "Yards / target"), ("recepa_t", "Rec EPA / target"), ("avg_separation", "Separation"), ("avg_yac_above_expectation", "YAC over exp.")],
    "RB": [("fpg", "FP/G (this year)"), ("cpg", "Carries / game"), ("tpg", "Targets / game"), ("target_share", "Target share"), ("ypc", "Yards / carry"), ("rush_yards_over_expected_per_att", "RYOE / att"), ("rushing_epa", "Rush EPA (total)")],
    "QB": [("fpg", "FP/G (this year)"), ("epa_db", "EPA / dropback"), ("completion_percentage_above_expectation", "CPOE"), ("passing_cpoe", "CPOE (pbp)"), ("aggressiveness", "Aggressiveness"), ("cpg", "Rush att / game")],
}
for pos, ms in MET.items():
    jj = J[J.position == pos]
    rows = []
    for k, lbl in ms:
        a = jj[[k, "fpg_n"]].replace([np.inf, -np.inf], np.nan).dropna()
        a = a[a[k] != 0] if k not in ("fpg",) else a
        if len(a) < 25: continue
        r = float(np.corrcoef(a[k], a.fpg_n)[0, 1])
        rows.append([k, lbl, round(r, 3), int(len(a))])
    rows.sort(key=lambda x: -abs(x[2]))
    BT[pos] = rows
# year-over-year stability of key metrics (same metric next year)
STAB = {}
for pos, ms in MET.items():
    jj = H[(H.position == pos) & (H.games >= 8)].merge(H[(H.position == pos) & (H.games >= 8)].assign(season=lambda d: d.season - 1), on=["player_id", "season"], suffixes=("", "_n"))
    out = []
    for k, lbl in ms:
        if k == "fpg": continue
        a = jj[[k, k + "_n"]].replace([np.inf, -np.inf], np.nan).dropna()
        a = a[(a[k] != 0) & (a[k + "_n"] != 0)]
        if len(a) < 25: continue
        out.append([k, lbl, round(float(np.corrcoef(a[k], a[k + "_n"])[0, 1]), 3), int(len(a))])
    STAB[pos] = out

# ---------- pack ----------
KEYS = sorted({k for D in DATA.values() for o in D.values() for k in o if k not in ("pos", "tm")})
def r4(v):
    if v is None: return None
    try:
        if isinstance(v, (np.floating, float)) and (math.isnan(v) or math.isinf(v)): return None
    except Exception: pass
    if isinstance(v, (int, np.integer)): return int(v)
    v = float(v); return round(v, 3) if abs(v) < 10 else round(v, 1)
OUT = {"meta": {"through": through, "l5": L5, "built": str(datetime.date.today()), "scoring": "league (0.5 PPR)"},
       "keys": KEYS, "info": INFO, "per": {}, "bt": BT, "stab": STAB}
for per, D in DATA.items():
    OUT["per"][per] = {pid: [o.get("tm", "")] + [r4(o.get(k)) for k in KEYS] for pid, o in D.items()}
json.dump(OUT, open("adv.json", "w"), separators=(",", ":"))
import os; print("bytes", os.path.getsize("adv.json"), "keys", len(KEYS))
print(BT["WR"][:5]); print(BT["RB"][:5]); print(BT["QB"][:5])
