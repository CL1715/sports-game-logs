"""New NBA model ("n1"): a regression on ~65 box-score stats, retrained every run on every game before the slate.

Usage: python scripts/model2.py site

What it does
  * Builds line-free features for every player-game (only games BEFORE that game are used).
  * For each slate day it fits a ridge regression per stat (PTS, REB, AST, 3PM, PRA) on all earlier games,
    then turns the projection into odds with the league-wide spread of real results around projections of
    that size (5 buckets per stat, from the same training games).
  * PrizePicks lines are read ONLY to say which player/stat to project and to compute the odds of the over at
    that line. They are never a model input.
  * Writes site/m2_nba.json. Upcoming games are re-projected every run until tip-off, then frozen.
    Nights since lines were first saved that have no projections yet are back-filled once, with the model
    trained only on games before that night (marked src=0, "replayed").
"""
import bisect, collections, datetime as dt, json, os, sys
from zoneinfo import ZoneInfo
import numpy as np

SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
ET = ZoneInfo("America/New_York")
VERSION = "n1"
STATS = ["PTS", "REB", "AST", "3PM", "PRA"]
ALPHA = 10.0
FIRST_LINE_DAY = "2026-11-29"

D = json.load(open(os.path.join(SITE, "nba.json")))
C = {k: i + 7 for i, k in enumerate(D["cols"])}
GD = [g[0] for g in D["games"]]; GS = [g[1] for g in D["games"]]
CUR = D["season"]
def sv(r):
    return {"PTS": r[C["PTS"]], "REB": r[C["REB"]], "AST": r[C["AST"]], "3PM": r[C["3PM"]],
            "PRA": r[C["PTS"]] + r[C["REB"]] + r[C["AST"]]}
day = lambda s: dt.date.fromisoformat(s).toordinal()

# ---------------------------------------------------------------- box-score indexes
team_game = {}
for p in D["players"]:
    for r in p["g"]:
        t, gi = r[1], r[0]
        tg = team_game.setdefault((t, gi), dict(FGA=0, FTA=0, TO=0, OREB=0, pts=r[5], opp_pts=r[6], date=GD[gi], season=GS[gi]))
        if len(r) > 7 and r[C["MIN"]] > 0:
            for k in ("FGA", "FTA", "TO", "OREB"): tg[k] += r[C[k]]
for tg in team_game.values():
    tg["poss"] = tg["FGA"] + .44 * tg["FTA"] + tg["TO"] - tg["OREB"]
team_sched = collections.defaultdict(list)
for (t, gi), tg in team_game.items(): team_sched[t].append((tg["date"], gi))
for t in team_sched: team_sched[t].sort()
bucket = {str(p["id"]): p["b"] for p in D["players"]}
prow = {str(p["id"]): sorted([r for r in p["g"] if len(r) > 7 and r[C["MIN"]] > 0], key=lambda r: GD[r[0]]) for p in D["players"]}
pdate = {pid: [GD[r[0]] for r in rs] for pid, rs in prow.items()}
allow = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(float)))
for pid, rs in prow.items():
    b = bucket[pid]
    for r in rs:
        a = allow[(r[2], r[0])][b]
        for k, v in sv(r).items(): a[k] += v
def_sched = collections.defaultdict(list)
for (t, gi) in allow: def_sched[t].append((GD[gi], gi))
for t in def_sched: def_sched[t].sort()

def team_prior(t, date, n):
    s = team_sched[t]; i = bisect.bisect_left(s, (date, -1)); return [team_game[(t, gi)] for _, gi in s[max(0, i - n):i]]
lg_cache, lp_cache = {}, {}
def league_allow(b, season, date):
    k = (b, season, date[:7])
    if k not in lg_cache:
        tot = collections.defaultdict(float); n = 0
        for (t, gi), bb in allow.items():
            if GS[gi] == season and GD[gi] < date and b in bb:
                n += 1
                for s, v in bb[b].items(): tot[s] += v
        lg_cache[k] = {s: tot[s] / n for s in STATS} if n > 50 else None
    return lg_cache[k]
def league_pace(season, date):
    k = (season, date[:7])
    if k not in lp_cache:
        xs = [tg["poss"] for tg in team_game.values() if tg["season"] == season and tg["date"] < date]
        lp_cache[k] = float(np.mean(xs)) if len(xs) > 50 else 99.0
    return lp_cache[k]
def ew(vals, hl):
    if not len(vals): return np.nan
    w = 0.5 ** (np.arange(len(vals))[::-1] / hl); return float(np.dot(w, vals) / w.sum())

# ---------------------------------------------------------------- features (games before `date` only)
def features(pid, season, team, opp, home, date):
    ds = pdate.get(pid, []); i = bisect.bisect_left(ds, date); prior = prow[pid][:i]
    cur = [r for r in prior if GS[r[0]] == season]; last = [r for r in prior if GS[r[0]] == season - 1]
    if len(cur) < 5: return None
    two = [r for r in prior if GS[r[0]] >= season - 1]
    f = {"n_cur": len(cur), "home": home}
    mins = np.array([r[C["MIN"]] for r in two], float); mcur = np.array([r[C["MIN"]] for r in cur], float)
    f["MIN_L1"] = mins[-1]; f["MIN_L3"] = mins[-3:].mean(); f["MIN_L5"] = mins[-5:].mean(); f["MIN_L10"] = mins[-10:].mean(); f["MIN_S"] = mcur.mean()
    for hl in (3, 6, 12): f[f"MIN_EW{hl}"] = ew(mins[-40:], hl)
    f["MIN_SD10"] = mins[-10:].std()
    f["rest"] = min(day(date) - day(GD[prior[-1][0]]), 5)
    f["g7"] = sum(1 for r in prior if day(date) - day(GD[r[0]]) <= 7)
    fga = np.array([r[C["FGA"]] + .44 * r[C["FTA"]] + r[C["TO"]] for r in two], float)
    f["USG_L10"] = fga[-10:].sum() / max(mins[-10:].sum(), 1)
    f["USG_S"] = sum(r[C["FGA"]] + .44 * r[C["FTA"]] + r[C["TO"]] for r in cur) / max(mcur.sum(), 1)
    def ts(rs):
        p = sum(r[C["PTS"]] for r in rs); a = sum(r[C["FGA"]] + .44 * r[C["FTA"]] for r in rs); return p / (2 * a) if a > 0 else np.nan
    f["TS_L8"] = ts(two[-8:]); f["TS_2S"] = ts(two)
    a3 = sum(r[C["3PA"]] for r in two[-8:]); f["3P_L8"] = sum(r[C["3PM"]] for r in two[-8:]) / a3 if a3 >= 8 else np.nan
    a3p = sum(r[C["3PA"]] for r in two); f["3P_2S"] = sum(r[C["3PM"]] for r in two) / a3p if a3p > 20 else np.nan
    f["3PA_L10"] = float(np.mean([r[C["3PA"]] for r in two[-10:]])); f["FTA_L10"] = float(np.mean([r[C["FTA"]] for r in two[-10:]]))
    f["PF_L10"] = float(np.mean([r[C["PF"]] for r in two[-10:]]))
    tp, op = team_prior(team, date, 10), team_prior(opp, date, 10); lp = league_pace(season, date)
    f["pace_t"] = np.mean([x["poss"] for x in tp]) / lp if len(tp) >= 3 else 1.0
    f["pace_o"] = np.mean([x["poss"] for x in op]) / lp if len(op) >= 3 else 1.0
    f["margin_t"] = float(np.mean([x["pts"] - x["opp_pts"] for x in tp])) if tp else 0.0
    f["margin_o"] = float(np.mean([x["pts"] - x["opp_pts"] for x in op])) if op else 0.0
    f["blowout"] = abs(f["margin_t"] - f["margin_o"])
    f["oppdef"] = (np.sum([x["opp_pts"] for x in op]) / max(np.sum([x["poss"] for x in op]), 1)) if op else np.nan
    b = bucket[pid]; s_ = def_sched[opp]; j = bisect.bisect_left(s_, (date, -1)); dg = [g for _, g in s_[max(0, j - 15):j] if GS[g] == season]
    la = league_allow(b, season, date)
    for s in STATS:
        vals = np.array([sv(r)[s] for r in two], float); vc = np.array([sv(r)[s] for r in cur], float)
        f[f"{s}_L1"] = vals[-1]; f[f"{s}_L3"] = vals[-3:].mean(); f[f"{s}_L5"] = vals[-5:].mean(); f[f"{s}_L10"] = vals[-10:].mean(); f[f"{s}_L20"] = vals[-20:].mean()
        f[f"{s}_S"] = vc.mean(); f[f"{s}_LS"] = float(np.mean([sv(r)[s] for r in last])) if len(last) >= 6 else np.nan
        f[f"{s}_2S"] = vals.mean()
        for hl in (3, 6, 12, 25): f[f"{s}_EW{hl}"] = ew(vals[-60:], hl)
        f[f"{s}_MED10"] = float(np.median(vals[-10:])); f[f"{s}_MED20"] = float(np.median(vals[-20:]))
        f[f"{s}_SD20"] = vals[-20:].std()
        f[f"{s}_R5"] = vals[-5:].sum() / max(mins[-5:].sum(), 1); f[f"{s}_R10"] = vals[-10:].sum() / max(mins[-10:].sum(), 1)
        f[f"{s}_RS"] = vc.sum() / max(mcur.sum(), 1); f[f"{s}_R2S"] = vals.sum() / max(mins.sum(), 1)
        f[f"{s}_REW8"] = ew(vals[-60:], 8) / max(ew(mins[-60:], 8), 1)
        f[f"{s}_dvp"] = float(np.mean([allow[(opp, g)][b][s] for g in dg]) / la[s]) if (la and len(dg) >= 4 and la[s] > 0) else 1.0
    return f

SHARED = ["MIN_L1", "MIN_L3", "MIN_L5", "MIN_L10", "MIN_S", "MIN_EW3", "MIN_EW6", "MIN_EW12", "MIN_SD10", "rest", "g7", "USG_L10", "USG_S",
          "TS_L8", "TS_2S", "3P_L8", "3P_2S", "3PA_L10", "FTA_L10", "PF_L10", "pace_t", "pace_o", "margin_t", "margin_o", "blowout", "oppdef", "home", "n_cur"]
PER = ["L1", "L3", "L5", "L10", "L20", "S", "LS", "2S", "EW3", "EW6", "EW12", "EW25", "MED10", "MED20", "SD20", "R5", "R10", "RS", "R2S", "REW8", "dvp"]
# how the hover groups the ~50 inputs of each stat
GROUP = {"avg": ["S", "LS", "2S", "EW25", "MED20", "L20"], "rec": ["L1", "L3", "L5", "L10", "EW3", "EW6", "EW12", "MED10"],
         "rate": ["R5", "R10", "RS", "R2S", "REW8"], "vol": ["SD20", "MIN_SD10"],
         "min": ["MIN_L1", "MIN_L3", "MIN_L5", "MIN_L10", "MIN_S", "MIN_EW3", "MIN_EW6", "MIN_EW12"],
         "use": ["USG_L10", "USG_S", "TS_L8", "TS_2S", "3P_L8", "3P_2S", "3PA_L10", "FTA_L10"],
         "opp": ["pace_t", "pace_o", "oppdef", "margin_o", "dvp"], "sched": ["rest", "g7", "home", "n_cur", "margin_t", "blowout", "PF_L10"]}
GROUP_OF = {c: g for g, cs in GROUP.items() for c in cs}
def cols_for(s): return SHARED + [f"{s}_{c}" for c in PER]
def grp(col): return GROUP_OF.get(col.split("_", 1)[1] if col.split("_", 1)[0] in STATS else col)

def fill(f, oppdef_mean):
    for s in STATS:
        if not np.isfinite(f[f"{s}_LS"]): f[f"{s}_LS"] = f[f"{s}_S"]
    if not np.isfinite(f["3P_2S"]): f["3P_2S"] = .35
    if not np.isfinite(f["3P_L8"]): f["3P_L8"] = f["3P_2S"]
    if not np.isfinite(f["TS_2S"]): f["TS_2S"] = .57
    if not np.isfinite(f["TS_L8"]): f["TS_L8"] = f["TS_2S"]
    if not np.isfinite(f["oppdef"]): f["oppdef"] = oppdef_mean
    return f

# ---------------------------------------------------------------- training rows: every player-game we can describe
TR = []
for pid, rs in prow.items():
    for r in rs:
        gi = r[0]
        if GS[gi] < CUR - 1 or (D["games"][gi][2] != 2 and GS[gi] != CUR): continue
        f = features(pid, GS[gi], r[1], r[2], r[3], GD[gi])
        if f is None: continue
        f["_date"] = GD[gi]; f["_act"] = sv(r); TR.append(f)
TR.sort(key=lambda f: f["_date"])
TR_DATES = [f["_date"] for f in TR]
ODM = float(np.nanmean([f["oppdef"] for f in TR]))
for f in TR: fill(f, ODM)
XALL = {s: np.nan_to_num(np.array([[f[c] for c in cols_for(s)] for f in TR], float)) for s in STATS}
YALL = {s: np.array([f["_act"][s] for f in TR], float) for s in STATS}

def fit(s, before):
    n = bisect.bisect_left(TR_DATES, before); X, y = XALL[s][:n], YALL[s][:n]
    xm, ym = X.mean(0), y.mean(); Xc = X - xm
    w = np.linalg.solve(Xc.T @ Xc + ALPHA * np.eye(X.shape[1]), Xc.T @ (y - ym))
    mu = np.maximum(Xc @ w + ym, .05)
    edges = np.quantile(mu, [0, .2, .4, .6, .8, 1.]); edges[0] = -1; edges[-1] = 1e9
    bins = [np.sort(y[(mu > edges[i]) & (mu <= edges[i + 1])] / mu[(mu > edges[i]) & (mu <= edges[i + 1])]) for i in range(5)]
    return dict(w=w, xm=xm, ym=ym, edges=edges, bins=bins, n=n)

def odds(m, mu, line):
    b = m["bins"][min(4, max(0, int(np.searchsorted(m["edges"], mu)) - 1))]; t = line / mu
    po = 1 - np.searchsorted(b, t, side="right") / len(b); pu = np.searchsorted(b, t, side="left") / len(b)
    p = po / (po + pu) if po + pu > 0 else .5
    q = lambda a: float(mu * b[min(len(b) - 1, int(a * (len(b) - 1)))])
    return float(min(.97, max(.03, p))), q(.1), q(.9)

def detail(g, f, s):
    r1 = lambda v: round(float(v), 1)
    if g == "avg": return f"season {r1(f[s+'_S'])} · last season {r1(f[s+'_LS'])} · 2-yr {r1(f[s+'_2S'])}"
    if g == "rec": return f"last 3 {r1(f[s+'_L3'])} · last 5 {r1(f[s+'_L5'])} · last 10 {r1(f[s+'_L10'])}"
    if g == "rate": return f"per 36 min: season {r1(f[s+'_RS']*36)} · last 10 {r1(f[s+'_R10']*36)}"
    if g == "min": return f"last game {r1(f['MIN_L1'])} · last 3 {r1(f['MIN_L3'])} · last 10 {r1(f['MIN_L10'])} · season {r1(f['MIN_S'])}"
    if g == "use": return f"usage {r1(f['USG_L10']*36)}/36 · TS {round(f['TS_L8']*100)}% last 8 vs {round(f['TS_2S']*100)}% · 3PA {r1(f['3PA_L10'])}"
    if g == "opp": return f"they allow {round(f[s+'_dvp']*100)}% of normal to his position · pace {round(f['pace_t']*f['pace_o']*100)}% · {round(f['oppdef']*100)} pts/100 poss"
    if g == "sched": return f"{int(f['rest'])} day{'s' if f['rest'] != 1 else ''} rest · {int(f['g7'])} game{'s' if f['g7'] != 1 else ''} in 7 days · {'home' if f['home'] else 'away'} · team margin {r1(f['margin_t'])}"
    if g == "vol": return f"game-to-game spread {r1(f[s+'_SD20'])} · minutes spread {r1(f['MIN_SD10'])}"
    return ""

def project(m, f, s, line):
    x = np.nan_to_num(np.array([f[c] for c in cols_for(s)], float)); contrib = m["w"] * (x - m["xm"])
    mu = max(float(contrib.sum() + m["ym"]), .05)
    groups = collections.defaultdict(float)
    for c, v in zip(cols_for(s), contrib): groups[grp(c)] += v
    p, q10, q90 = odds(m, mu, line)
    return mu, p, q10, q90, [[g, round(groups[g], 2), detail(g, f, s)] for g in GROUP], round(float(m["ym"]), 2)

# ---------------------------------------------------------------- what to project
lines = json.load(open(os.path.join(SITE, "lines_nba.json")))["rows"]
out_path = os.path.join(SITE, "m2_nba.json")
old = json.load(open(out_path)) if os.path.exists(out_path) else {"rows": []}
old_rows = {(r[0], r[1], r[2]): r for r in old.get("rows", [])}
now = dt.datetime.now(dt.timezone.utc); today = now.astimezone(ET).date().isoformat()
injury = {}
try:
    news = json.load(open(os.path.join(SITE, "news.json")))
    for t, rows in (news.get("nba", news).get("inj", {}) or {}).items():
        for i in rows: injury[str(i.get("id"))] = (i.get("s") or "").lower()
except Exception:  # noqa: BLE001
    pass
team_ix = {t["a"]: i for i, t in enumerate(D["teams"])}
tip = {}  # (team, ET date) -> (start utc, opp, home)
for g in D["sched"]:
    d_ = dt.datetime.fromisoformat(g[0].replace("Z", "+00:00")); ed = d_.astimezone(ET).date().isoformat()
    tip[(g[1], ed)] = (d_, g[2], 1); tip[(g[2], ed)] = (d_, g[1], 0)
pteam = {str(p["id"]): p["t"] for p in D["players"]}
box = {(pid, GD[r[0]]): r for pid, rs in prow.items() for r in rs}

todo = collections.defaultdict(list)
have_days = {r[0] for r in old_rows.values()}
for k, l in lines.items():
    d, pid, s, src = k.split("|")
    if src != "pp" or s not in STATS or d < FIRST_LINE_DAY or pid not in prow: continue
    key = (d, pid, s)
    if d < today:
        if key in old_rows: continue   # frozen
        if d in have_days: continue    # a night already tracked: lines that showed up after tip-off aren't added later
        r = box.get((pid, d))
        if not r: continue  # didn't play: void
        todo[d].append((pid, s, l[4], r[1], r[2], r[3], 0))
    else:
        t = pteam.get(pid); g = tip.get((t, d))
        if not g: continue
        if g[0] <= now and key in old_rows: continue  # game started: keep the pre-game projection
        if g[0] <= now: continue
        if injury.get(pid, "").startswith(("out", "doubt", "suspend")): continue
        todo[d].append((pid, s, l[4], t, g[1], g[2], 1))

new_rows = dict(old_rows)
for d in sorted(todo):
    models = {s: fit(s, d) for s in STATS}
    for pid, s, line, team, opp, home, live in todo[d]:
        season = CUR
        f = features(pid, season, team, opp, home, d)
        if f is None: continue
        fill(f, ODM)
        mu, p, q10, q90, groups, start = project(models[s], f, s, line)
        new_rows[(d, pid, s)] = [d, pid, s, round(mu, 2), round(p, 4), line, round(q10, 1), round(q90, 1), live,
                                 round(f["MIN_L10"], 1), opp, int(home), round(f[f"{s}_S"], 2), groups, start, VERSION]
    print(f"model2: {d} {len(todo[d])} lines projected (trained on {models['PTS']['n']} games)")
rows = sorted(new_rows.values(), key=lambda r: (r[0], r[1], r[2]))
json.dump({"v": VERSION, "built": now.isoformat(timespec="seconds"), "rows": rows}, open(out_path, "w"), separators=(",", ":"))
print(f"model2: {len(rows)} rows saved")
