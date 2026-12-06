"""Daily miss research for the NBA model.

Usage: python3 scripts/miss_research.py YYYY-MM-DD [--log research/log.md]

1. Takes every graded PrizePicks pick from the given day that MISSED.
2. Computes a set of line-free candidate stats for every projection on record (the season
   back-test plus every live projection), using only games played BEFORE that projection's date.
3. Tests each candidate against ALL previous projections, not just the day's misses:
   - does it predict where the model's projection was wrong (actual minus projection)?
   - is that relationship the same sign in every third of the season (early / middle / late)?
   - does nudging the projection by it, fitted on the first two thirds, shrink the error on the last third?
   - would it have flipped graded PrizePicks picks from misses to hits more often than hits to misses?
4. Reports which candidates would have flagged the day's misses, and which pass every check.

PrizePicks lines are only used to grade (step 3d, 4). No candidate uses a line.
"""
import bisect, collections, json, math, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DAY = sys.argv[1]
LOG = sys.argv[sys.argv.index("--log") + 1] if "--log" in sys.argv else None

D = json.load(open(os.path.join(ROOT, "site/nba.json")))
H = json.load(open(os.path.join(ROOT, "site/history_nba.json")))
ROWS = H["rows"] if isinstance(H, dict) else H
LINES = json.load(open(os.path.join(ROOT, "site/lines_nba.json")))["rows"]
C = {k: i + 7 for i, k in enumerate(D["cols"])}
GD = [g[0] for g in D["games"]]
STATS = {"PTS": lambda r: r[C["PTS"]], "REB": lambda r: r[C["REB"]], "AST": lambda r: r[C["AST"]],
         "3PM": lambda r: r[C["3PM"]], "PRA": lambda r: r[C["PTS"]] + r[C["REB"]] + r[C["AST"]]}

# ---------------------------------------------------------------- index the box scores
played = {}                     # pid -> list of rows with stats, sorted by date
for p in D["players"]:
    rs = sorted((r for r in p["g"] if len(r) > 7), key=lambda r: GD[r[0]])
    played[str(p["id"])] = rs
pdates = {pid: [GD[r[0]] for r in rs] for pid, rs in played.items()}
bucket = {str(p["id"]): p.get("b") for p in D["players"]}

team_game = collections.defaultdict(lambda: collections.defaultdict(float))  # (team, gi) -> totals
allowed = collections.defaultdict(list)   # (opp team, bucket) -> [(date, {stat: value}), ...] per player-game
rot = collections.defaultdict(set)        # (team, gi) -> players who played
for pid, rs in played.items():
    for r in rs:
        t, gi = r[1], r[0]
        tg = team_game[(t, gi)]
        for k in ("FGA", "FTA", "TO", "OREB", "MIN"):
            tg[k] += r[C[k]]
        tg["date"] = GD[gi]
        tg["opp"] = r[2]
        tg["margin"] = r[5] - r[6]
        rot[(t, gi)].add(pid)
        if bucket.get(pid) and r[C["MIN"]] >= 15:
            allowed[(r[2], bucket[pid])].append((GD[gi], {k: f(r) / max(r[C["MIN"]], 1) * 36 for k, f in STATS.items()}))
team_games = collections.defaultdict(list)  # team -> [(date, gi)]
for (t, gi), tg in team_game.items():
    team_games[t].append((tg["date"], gi))
for t in team_games:
    team_games[t].sort()
for k in allowed:
    allowed[k].sort(key=lambda x: x[0])


def poss(tg):
    return tg["FGA"] + 0.44 * tg["FTA"] + tg["TO"] - tg["OREB"]


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def team_prior(t, d, n=10):
    gs = [gi for dd, gi in team_games[t] if dd < d][-n:]
    return [team_game[(t, gi)] for gi in gs]


LEAGUE_PACE = mean([poss(tg) for tg in team_game.values()])
LEAGUE_ALLOW = {}
for b in ("G", "F", "C"):
    vals = [v for (o, bb), xs in allowed.items() if bb == b for _, v in xs]
    LEAGUE_ALLOW[b] = {k: mean([v[k] for v in vals]) for k in STATS}


# ---------------------------------------------------------------- candidate stats (line-free, pre-game only)
def features(pid, stat, d, proj):
    rs = played.get(pid)
    if not rs:
        return None
    i = bisect.bisect_left(pdates[pid], d)
    prior = rs[:i]
    if len(prior) < 6:
        return None
    f = STATS[stat]
    szn = [r for r in prior if GD[r[0]][:4] >= str(int(d[:4]) - (0 if d[5:7] >= "08" else 1)) and GD[r[0]] >= ("%s-08-01" % (int(d[:4]) - (0 if d[5:7] >= "08" else 1)))]
    if len(szn) < 4:
        szn = prior[-15:]
    l3, l5, l10 = prior[-3:], prior[-5:], prior[-10:]
    g = lambda rows, k: sum(r[C[k]] for r in rows)
    out = {}
    m_s = mean([r[C["MIN"]] for r in szn]) or 1
    out["minutes_trend"] = (mean([r[C["MIN"]] for r in l3]) - m_s) / m_s
    out["shot_volume_trend"] = (mean([r[C["FGA"]] for r in l5]) - mean([r[C["FGA"]] for r in szn])) / max(mean([r[C["FGA"]] for r in szn]), 1)
    fg_s = g(szn, "FGM") / max(g(szn, "FGA"), 1)
    out["fg_pct_luck"] = g(l5, "FGM") / max(g(l5, "FGA"), 1) - fg_s
    out["three_pct_luck"] = (g(l5, "3PM") / max(g(l5, "3PA"), 1) - g(szn, "3PM") / max(g(szn, "3PA"), 1)) if g(l5, "3PA") >= 5 else 0.0
    out["free_throw_rate_trend"] = g(l5, "FTA") / max(g(l5, "FGA"), 1) - g(szn, "FTA") / max(g(szn, "FGA"), 1)
    last = prior[-1]
    out["rest_days"] = min((dd(d) - dd(GD[last[0]])), 4)
    out["games_last_7_days"] = sum(1 for r in prior if 0 < dd(d) - dd(GD[r[0]]) <= 7)
    out["foul_rate"] = g(l10, "PF") / max(g(l10, "MIN"), 1) * 36
    vals = [f(r) for r in l10]
    mu = mean(vals) or 0
    out["volatility"] = (math.sqrt(mean([(v - mu) ** 2 for v in vals])) / mu) if mu > 0 else 0
    out["hot_hand_vs_proj"] = (mean([f(r) for r in l3]) - proj) / max(proj, 1)
    t, o = last[1], last[2]
    # tonight's opponent: the history row has it; fall back to last opponent
    return out, t


def dd(s):
    y, m, d_ = map(int, s[:10].split("-"))
    return (y * 372 + m * 31 + d_) if False else __import__("datetime").date(y, m, d_).toordinal()


def context(r, t):
    """Team / opponent context for the history row r (date, pid, stat, ..., opp at 14, home at 15)."""
    d, stat, opp = r[0], r[2], r[14] if len(r) > 14 else None
    out = {}
    tp = team_prior(t, d)
    out["team_pace"] = (mean([poss(x) for x in tp]) / LEAGUE_PACE - 1) if tp else 0
    if isinstance(opp, int):
        op = team_prior(opp, d)
        out["opp_pace"] = (mean([poss(x) for x in op]) / LEAGUE_PACE - 1) if op else 0
        out["blowout_risk"] = abs(mean([x["margin"] for x in tp] or [0]) - mean([x["margin"] for x in op] or [0]))
        b = bucket.get(r[1])
        if b:
            xs = [v for dd_, v in allowed[(opp, b)] if dd_ < d][-60:]
            out["opp_allows_position"] = (mean([v[stat] for v in xs]) / max(LEAGUE_ALLOW[b][stat], .1) - 1) if len(xs) >= 15 else 0
    out["home"] = 1 if (len(r) > 15 and r[15]) else 0
    # usage vacuum: rotation minutes of teammates who missed the team's last game
    tg = [gi for dd_, gi in team_games[t] if dd_ < d]
    if len(tg) >= 5:
        last_gi = tg[-1]
        regs = collections.Counter()
        for gi in tg[-10:]:
            for p in rot[(t, gi)]:
                regs[p] += 1
        out["teammates_missing"] = sum(1 for p, n in regs.items() if n >= 7 and p != r[1] and p not in rot[(t, last_gi)])
    return out


# ---------------------------------------------------------------- build the table
actual_by = {}
for pid, rs in played.items():
    for r in rs:
        actual_by[(pid, GD[r[0]])] = r
table = []
for r in ROWS:
    d, pid, stat, proj = r[0], str(r[1]), r[2], r[4]
    if stat not in STATS or d > DAY or not proj:
        continue
    a = actual_by.get((pid, d))
    if a is None:
        continue
    fx = features(pid, stat, d, proj)
    if not fx:
        continue
    feat, t = fx
    feat.update(context(r, t))
    line = LINES.get(f"{d}|{pid}|{stat}|pp")
    table.append({"d": d, "pid": pid, "stat": stat, "proj": proj, "act": STATS[stat](a), "live": r[13] == 1,
                  "q": r[20] if len(r) > 20 else None, "line": line[4] if line else None, "f": feat})

FEATS = sorted({k for x in table for k in x["f"]})


def pover(q, line):  # same as the site's pOverQ
    if not q:
        return None
    if line < q[0]:
        return .97
    if line >= q[10]:
        return .03
    i = 0
    while i < 10 and q[i + 1] <= line:
        i += 1
    lo, hi = q[i], q[i + 1]
    fr = (line - lo) / (hi - lo) if hi > lo else 0
    return min(.97, max(.03, 1 - (i + fr) / 10))


# graded PrizePicks picks (same rule as Top calls' threshold sweep: any side at 55%+)
picks = []
for x in table:
    if x["line"] is None or not x["q"] or x["act"] == x["line"]:
        continue
    po = pover(x["q"], x["line"])
    side = 1 if po >= .5 else -1
    conf = max(po, 1 - po)
    if conf < .55:
        continue
    x.update(side=side, conf=conf, hit=(x["act"] > x["line"]) == (side == 1))
    picks.append(x)


def corr(xs, ys):
    n = len(xs)
    if n < 30:
        return 0, 0
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a in xs))
    sy = math.sqrt(sum((b - my) ** 2 for b in ys))
    if not sx or not sy:
        return 0, 0
    r = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (sx * sy)
    t = r * math.sqrt((n - 2) / max(1 - r * r, 1e-9))
    return r, t


def resid(x):
    return (x["act"] - x["proj"]) / max(x["proj"], 1)


dates = sorted({x["d"] for x in table})
cut1, cut2 = dates[len(dates) // 3], dates[2 * len(dates) // 3]
folds = [[x for x in table if x["d"] < cut1], [x for x in table if cut1 <= x["d"] < cut2], [x for x in table if x["d"] >= cut2]]

results = []
for k in FEATS:
    per_stat = {}
    for st in STATS:
        sub = [x for x in table if x["stat"] == st]
        r_all, t_all = corr([x["f"].get(k, 0) for x in sub], [resid(x) for x in sub])
        signs = []
        for fo in folds:
            s = [x for x in fo if x["stat"] == st]
            rr, _ = corr([x["f"].get(k, 0) for x in s], [resid(x) for x in s])
            signs.append(rr)
        # nudge: fit slope on first two thirds, test MAE on last third
        tr = [x for x in folds[0] + folds[1] if x["stat"] == st]
        te = [x for x in folds[2] if x["stat"] == st]
        xs, ys = [x["f"].get(k, 0) for x in tr], [resid(x) for x in tr]
        vx = sum((a - sum(xs) / len(xs)) ** 2 for a in xs) if xs else 0
        slope0 = (sum((a - sum(xs) / len(xs)) * (b - sum(ys) / len(ys)) for a, b in zip(xs, ys)) / vx) if vx else 0
        # size the nudge to minimise absolute error on the training thirds (what decides over/under is the
        # typical game, not the average), then judge it only on the held-out last third
        def mae(rows, sl):
            return mean([abs(x["act"] - x["proj"] * (1 + sl * x["f"].get(k, 0))) for x in rows]) or 1
        slope = min((slope0 * m for m in (0, .25, .5, .75, 1, 1.5, 2)), key=lambda sl: mae(tr, sl)) if tr else 0
        base = mae(te, 0)
        new = mae(te, slope)
        # PrizePicks picks: where the nudge disagrees with our side, how did the side do?
        pk = [x for x in picks if x["stat"] == st]
        sl = slope or slope0
        dis = [x for x in pk if sl * x["f"].get(k, 0) * x["side"] < -0.03]
        agr = [x for x in pk if sl * x["f"].get(k, 0) * x["side"] > 0.03]
        per_stat[st] = {"r": r_all, "t": t_all, "folds": signs, "slope": slope or slope0, "fitted": slope, "mae_gain": 1 - new / base,
                        "disagree": (sum(x["hit"] for x in dis), len(dis)), "agree": (sum(x["hit"] for x in agr), len(agr))}
    results.append((k, per_stat))


def verdict(ps):
    stable = abs(ps["t"]) >= 3 and all(f * ps["r"] > 0 for f in ps["folds"])
    gains = ps["mae_gain"] >= 0.003
    hw, hn = ps["disagree"]
    pp_ok = hn < 15 or hw / hn < 0.5   # when it disagrees with our side, our side should lose more than it wins
    return stable and gains and pp_ok, stable, gains


# ---------------------------------------------------------------- the day's misses
miss = [x for x in picks if x["d"] == DAY and not x["hit"]]
hits = [x for x in picks if x["d"] == DAY and x["hit"]]
names = {str(p["id"]): p["n"] for p in D["players"]}

lines = [f"## {DAY}", "",
         f"Graded picks at 55%+: {len(hits)}-{len(miss)} that day. Tested against {len(table):,} past projections "
         f"({sum(1 for x in table if x['live']):,} live, the rest replayed) and {len(picks):,} graded PrizePicks picks.", ""]
passed, flags = [], collections.Counter()
for k, per in results:
    for st, ps in per.items():
        ok, stable, gains = verdict(ps)
        if ok:
            passed.append((k, st, ps))
        if stable:
            for x in miss:
                if x["stat"] == st and ps["slope"] * x["f"].get(k, 0) * x["side"] < -0.03:
                    flags[(k, st)] += 1
lines.append("**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; "
             "our side lost more than it won when the stat disagreed with it):")
if passed:
    for k, st, ps in sorted(passed, key=lambda z: -z[2]["mae_gain"]):
        hw, hn = ps["disagree"]
        lines.append(f"- {k} on {st}: error −{ps['mae_gain']*100:.1f}% on held-out games, "
                     f"t={ps['t']:.1f}; picks it disagreed with went {hw}-{hn-hw}")
else:
    lines.append("- None today.")
lines += ["", "**Stable stats that would have flagged that day's misses** (count of misses flagged):"]
if flags:
    for (k, st), n in flags.most_common(8):
        ps = dict(results)[k][st]
        ok = verdict(ps)[0]
        lines.append(f"- {k} on {st}: {n} miss(es){' (passes all checks)' if ok else ' (does not pass every check yet)'}")
else:
    lines.append("- None.")
lines += ["", "**Each miss:**"]
for x in sorted(miss, key=lambda z: -z["conf"]):
    why = []
    for k, per in results:
        ps = per[x["stat"]]
        if verdict(ps)[1] and ps["slope"] * x["f"].get(k, 0) * x["side"] < -0.03:
            why.append(k)
    lines.append(f"- {names.get(x['pid'], x['pid'])} {'OVER' if x['side'] > 0 else 'UNDER'} {x['line']} {x['stat']} "
                 f"({round(x['conf']*100)}%, proj {x['proj']:.1f}, actual {x['act']}): "
                 + (", ".join(why) if why else "no stable stat pointed the other way"))
report = "\n".join(lines) + "\n"
print(report)
print(json.dumps({"day": DAY, "passed": [[k, st, round(ps["mae_gain"], 4), round(ps["t"], 1)] for k, st, ps in passed]}))
if LOG:
    os.makedirs(os.path.dirname(os.path.join(ROOT, LOG)), exist_ok=True)
    with open(os.path.join(ROOT, LOG), "a") as fh:
        fh.write(report + "\n")
