"""Game-winner model: projected margin, win chance and total for every NBA and NFL game.

Run after build_data.py and build_spreads.py:  python scripts/winners.py site
Writes site/winners_nba.json and site/winners_nfl.json.

Every projection uses only games played before that game's date (walk-forward), so the record
on finished games is an honest test. The formula's weights are fitted on PREVIOUS seasons only
and then applied unchanged to the current season. Sportsbook spreads, totals and moneylines
are never inputs; they're stored next to each game only to compare against afterwards.

The formula (home team's projected margin, in points):

  margin =  strength gap              (R_home - R_away)           opponent-adjusted rating, last season as a prior
          + w_form   * form gap       (last-N adjusted margin minus season rating, home minus away)
          + w_eff    * efficiency gap (NBA: points per 100 possessions; NFL: yards per play, both opponent-adjusted)
          + HCA                       home advantage, fitted
          + w_rest   * rest gap       (days since last game, capped)
          + w_b2b    * back-to-backs  (NBA: playing the second night of a back-to-back)
          + w_abs    * missing value  (box-score value of regulars who sit; NFL: starting QB out)
  win chance = Normal CDF(margin / sigma)
  total      = league average + offense ratings + defense ratings of both sides (opponent-adjusted)
"""
import collections
import datetime as dt
import json
import math
import os
import sys

import numpy as np

SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
CFG = {
    "nba": {"ridge": 10.0, "prior_keep": 0.55, "form_n": 10, "rest_cap": 3, "sigma0": 12.5, "hca0": 2.5},
    "nfl": {"ridge": 3.0, "prior_keep": 0.45, "form_n": 4, "rest_cap": 14, "sigma0": 13.5, "hca0": 1.5},
}


def ncdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def days_between(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def load(lg):
    D = json.load(open(os.path.join(SITE, f"{lg}.json")))
    C = {k: i + 7 for i, k in enumerate(D["cols"])}
    games = {}
    for p in D["players"]:
        pid = str(p["id"])
        for r in p["g"]:
            if len(r) < 7 or r[5] is None or r[6] is None:
                continue
            gi, t, o, home = r[0], r[1], r[2], r[3]
            g = games.setdefault(gi, {"gi": gi, "date": D["games"][gi][0], "season": D["games"][gi][1],
                                      "teams": {}})
            tm = g["teams"].setdefault(t, {"opp": o, "home": home, "pts": r[5], "opp_pts": r[6],
                                           "box": collections.defaultdict(float), "players": {}})
            if len(r) > 7:
                for k, i in C.items():
                    if i < len(r) and isinstance(r[i], (int, float)):
                        tm["box"][k] += r[i]
                tm["players"][pid] = r
    out = []
    for g in games.values():
        ts = list(g["teams"].items())
        if len(ts) != 2:
            continue
        (a, ta), (b, tb) = ts
        h, aw = (a, b) if ta["home"] else (b, a)
        if g["teams"][h]["home"] == g["teams"][aw]["home"]:
            continue  # neutral site or bad flag
        g["home"], g["away"] = h, aw
        out.append(g)
    out.sort(key=lambda g: (g["date"], g["gi"]))
    return D, C, out


def value_of(lg, C, r):
    """Box-score value of one player-game above replacement (NBA: Game Score minus a minutes baseline)."""
    if lg == "nba":
        v = lambda k: r[C[k]] if C[k] < len(r) and r[C[k]] is not None else 0  # noqa: E731
        gs = (v("PTS") + 0.4 * v("FGM") - 0.7 * v("FGA") - 0.4 * (v("FTA") - v("FTM")) + 0.7 * v("OREB")
              + 0.3 * (v("REB") - v("OREB")) + v("STL") + 0.7 * v("AST") + 0.7 * v("BLK") - 0.4 * v("PF") - v("TO"))
        return gs - 0.18 * v("MIN"), v("MIN")
    v = lambda k: r[C[k]] if C[k] < len(r) and r[C[k]] is not None else 0  # noqa: E731
    return v("ATT"), v("ATT")  # NFL: pass attempts, used to find the starting QB


def poss(box):
    return box["FGA"] + 0.44 * box["FTA"] - box["OREB"] + box["TO"]


def ridge(pairs, teams, prior, lam):
    """Least-squares team ratings from (home, away, value) with a ridge pull toward prior ratings."""
    idx = {t: i for i, t in enumerate(teams)}
    n = len(teams)
    A = np.zeros((len(pairs) + n, n))
    y = np.zeros(len(pairs) + n)
    for j, (h, a, val) in enumerate(pairs):
        A[j, idx[h]] += 1
        A[j, idx[a]] -= 1
        y[j] = val
    s = math.sqrt(lam)
    for t, i in idx.items():
        A[len(pairs) + i, i] = s
        y[len(pairs) + i] = s * prior.get(t, 0.0)
    sol, *_ = np.linalg.lstsq(A, y, rcond=None)
    return {t: float(sol[i]) for t, i in idx.items()}


def run(lg):
    cfg = CFG[lg]
    D, C, games = load(lg)
    teams = list(range(len(D["teams"])))
    seasons = sorted({g["season"] for g in games})
    cur = D["season"] if "season" in D else seasons[-1]
    by_season = collections.defaultdict(list)
    for g in games:
        by_season[g["season"]].append(g)

    def final_ratings(season):
        gs = by_season.get(season, [])
        if not gs:
            return {}, {}, {}, {}
        return ratings(gs, {}, {}, {}, {})

    def ratings(gs, p_m, p_e, p_o, p_d):
        hca = cfg["hca0"]
        m = ridge([(g["home"], g["away"], g["teams"][g["home"]]["pts"] - g["teams"][g["away"]]["pts"] - hca) for g in gs],
                  teams, p_m, cfg["ridge"])
        if lg == "nba":
            eff_rows = []
            for g in gs:
                th, ta = g["teams"][g["home"]], g["teams"][g["away"]]
                pp = (poss(th["box"]) + poss(ta["box"])) / 2
                if pp > 60:
                    eff_rows.append((g["home"], g["away"], (th["pts"] - ta["pts"]) / pp * 100 - hca * 100 / 99))
        else:
            eff_rows = []
            for g in gs:
                th, ta = g["teams"][g["home"]], g["teams"][g["away"]]
                ph = th["box"]["ATT"] + th["box"]["CAR"] + th["box"]["SK"]
                pa = ta["box"]["ATT"] + ta["box"]["CAR"] + ta["box"]["SK"]
                if ph > 30 and pa > 30:
                    yh = (th["box"]["PYD"] + th["box"]["RYD"]) / ph
                    ya = (ta["box"]["PYD"] + ta["box"]["RYD"]) / pa
                    eff_rows.append((g["home"], g["away"], yh - ya))
        e = ridge(eff_rows, teams, p_e, cfg["ridge"]) if eff_rows else {}
        # offense / defense for totals: points for and against, opponent-adjusted
        lgavg = np.mean([g["teams"][t]["pts"] for g in gs for t in (g["home"], g["away"])]) if gs else 0
        o_rows, d_rows = [], []
        idx = {t: i for i, t in enumerate(teams)}
        n = len(teams)
        A = np.zeros((2 * len(gs) + 2 * n, 2 * n))
        y = np.zeros(2 * len(gs) + 2 * n)
        j = 0
        for g in gs:
            for t, o in ((g["home"], g["away"]), (g["away"], g["home"])):
                A[j, idx[t]] = 1          # offense of t
                A[j, n + idx[o]] = 1      # defense of o (points allowed above average)
                y[j] = g["teams"][t]["pts"] - lgavg
                j += 1
        s = math.sqrt(cfg["ridge"])
        for t, i in idx.items():
            A[j, i] = s; y[j] = s * p_o.get(t, 0.0); j += 1
            A[j, n + i] = s; y[j] = s * p_d.get(t, 0.0); j += 1
        sol, *_ = np.linalg.lstsq(A, y, rcond=None)
        o = {t: float(sol[idx[t]]) for t in teams}
        d = {t: float(sol[n + idx[t]]) for t in teams}
        return m, e, o, d

    # ---------------- walk forward, one date at a time
    rows = []
    prior_cache = {}
    played_by_team = collections.defaultdict(list)   # team -> [game]
    pvals = collections.defaultdict(list)             # (season, pid) -> [(value, minutes)]
    pteam = {}
    dates = sorted({g["date"] for g in games})
    by_date = collections.defaultdict(list)
    for g in games:
        by_date[g["date"]].append(g)

    def prior_for(season):
        if season not in prior_cache:
            m, e, o, d = final_ratings(season - 1)
            k = cfg["prior_keep"]
            prior_cache[season] = ({t: v * k for t, v in m.items()}, {t: v * k for t, v in e.items()},
                                   {t: v * k for t, v in o.items()}, {t: v * k for t, v in d.items()})
        return prior_cache[season]

    rat_cache = {}

    def ratings_before(season, date):
        key = (season, date)
        if key not in rat_cache:
            gs = [g for g in by_season[season] if g["date"] < date]
            pm, pe, po, pd_ = prior_for(season)
            rat_cache[key] = ratings(gs, pm, pe, po, pd_) + (gs,)
        return rat_cache[key]

    def features(season, date, h, a, absent_h, absent_a):
        m, e, o, d, gs = ratings_before(season, date)
        lgavg = np.mean([g["teams"][t]["pts"] for g in gs for t in (g["home"], g["away"])]) if gs else (225 / 2 if lg == "nba" else 22)
        f = {}
        if lg == "nba":
            def pace(t):
                mine = [g for g in played_by_team[t] if g["season"] == season and g["date"] < date][-15:]
                ps = [(poss(g["teams"][t]["box"]) + poss(g["teams"][g["teams"][t]["opp"]]["box"])) / 2 for g in mine]
                ps = [x for x in ps if x > 60]
                return float(np.mean(ps)) if ps else 99.0
            pp = (pace(h) + pace(a)) / 2
            f["strength"] = (e.get(h, 0) - e.get(a, 0)) * pp / 100   # net points per 100 possessions, at tonight's pace
            f["_pace"] = pp
        else:
            f["strength"] = m.get(h, 0) - m.get(a, 0)

        def form(t):
            mine = [g for g in played_by_team[t] if g["season"] == season and g["date"] < date][-cfg["form_n"]:]
            if len(mine) < 3:
                return 0.0
            adj = []
            for g in mine:
                me, op = g["teams"][t], g["teams"][g["teams"][t]["opp"]]
                hfix = -cfg["hca0"] if me["home"] else cfg["hca0"]
                adj.append(me["pts"] - op["pts"] + hfix + m.get(me["opp"], 0))
            return float(np.mean(adj)) - m.get(t, 0)
        f["form"] = form(h) - form(a)
        if lg == "nba":
            def luck(t):
                """3-point shooting luck over the last 10: own 3P% above season norm minus opponents' 3P% above norm,
                in made threes per game. Hot shooting tends to cool off, so the fitted weight should be negative."""
                mine = [g for g in played_by_team[t] if g["season"] == season and g["date"] < date]
                if len(mine) < 12:
                    return 0.0
                def pct(gs, side):
                    mk = sum(g["teams"][t if side == "own" else g["teams"][t]["opp"]]["box"]["3PM"] for g in gs)
                    at = sum(g["teams"][t if side == "own" else g["teams"][t]["opp"]]["box"]["3PA"] for g in gs)
                    return (mk / at if at else 0.36), at / max(len(gs), 1)
                (s_own, _), (s_opp, _) = pct(mine, "own"), pct(mine, "opp")
                (r_own, a_own), (r_opp, a_opp) = pct(mine[-10:], "own"), pct(mine[-10:], "opp")
                return (r_own - s_own) * a_own - (r_opp - s_opp) * a_opp
            f["luck"] = luck(h) - luck(a)
            f["efficiency"] = 0.0
        else:
            f["efficiency"] = e.get(h, 0) - e.get(a, 0)
            def tos(t):
                mine = [g for g in played_by_team[t] if g["season"] == season and g["date"] < date]
                if len(mine) < 3:
                    return 0.0
                give = np.mean([g["teams"][t]["box"]["INT"] + g["teams"][t]["box"]["FUML"] for g in mine])
                take = np.mean([g["teams"][g["teams"][t]["opp"]]["box"]["INT"] + g["teams"][g["teams"][t]["opp"]]["box"]["FUML"] for g in mine])
                return float(take - give)
            f["luck"] = tos(h) - tos(a)

        def rest(t):
            prev = [g for g in played_by_team[t] if g["date"] < date]
            if not prev:
                return cfg["rest_cap"]
            return min(days_between(prev[-1]["date"], date), cfg["rest_cap"])
        rh, ra = rest(h), rest(a)
        f["rest"] = rh - ra
        f["b2b"] = (1 if ra == 1 else 0) - (1 if rh == 1 else 0) if lg == "nba" else 0
        f["missing"] = absent_a - absent_h
        tot = 2 * lgavg + o.get(h, 0) + d.get(a, 0) + o.get(a, 0) + d.get(h, 0)
        return f, tot

    def regulars(t, season, date):
        """Regular contributors so far this season: pid -> per-game value (NBA) or pass attempts (NFL)."""
        prev = [g for g in played_by_team[t] if g["season"] == season and g["date"] < date]
        if len(prev) < 3:
            return {}
        cnt, val = collections.Counter(), collections.defaultdict(list)
        for g in prev[-15:]:
            for pid, r in g["teams"][t]["players"].items():
                v, mins = value_of(lg, C, r)
                cnt[pid] += 1
                val[pid].append((v, mins))
        out = {}
        for pid, n in cnt.items():
            if n < max(2, 0.5 * min(len(prev), 15)):
                continue
            vs = val[pid]
            if lg == "nba":
                mpg = np.mean([x[1] for x in vs])
                if mpg >= 15:
                    out[pid] = max(0.0, float(np.mean([x[0] for x in vs])))
            else:
                att = np.mean([x[1] for x in vs[-4:]])
                if att >= 15:
                    out[pid] = 1.0  # a passer who throws 15+ a game: the starting QB
        if lg == "nfl" and len(out) > 1:   # keep only the QB with the most recent volume
            best = max(out, key=lambda p: np.mean([x[1] for x in val[p][-3:]]))
            out = {best: 1.0}
        return out

    feats_hist = []
    for date in dates:
        for g in by_date[date]:
            s = g["season"]
            if s == seasons[0]:
                continue  # first season has no prior; used only to seed the next one
            h, a = g["home"], g["away"]
            rh, ra = regulars(h, s, date), regulars(a, s, date)
            miss_h = sum(v for p, v in rh.items() if p not in g["teams"][h]["players"])
            miss_a = sum(v for p, v in ra.items() if p not in g["teams"][a]["players"])
            f, tot = features(s, date, h, a, miss_h, miss_a)
            th, ta = g["teams"][h], g["teams"][a]
            feats_hist.append({"g": g, "f": f, "tot": tot, "margin": th["pts"] - ta["pts"], "total": th["pts"] + ta["pts"],
                               "absent": ([p for p in rh if p not in th["players"]], [p for p in ra if p not in ta["players"]])})
        for g in by_date[date]:
            for t in (g["home"], g["away"]):
                played_by_team[t].append(g)

    # ---------------- fit the weights on previous seasons only
    keys = (["strength", "form", "luck", "rest", "b2b", "missing"] if lg == "nba"
            else ["strength", "efficiency", "form", "luck", "rest", "missing"])
    train = [x for x in feats_hist if x["g"]["season"] < cur]
    if len(train) < 100:
        train = [x for x in feats_hist if x["g"]["season"] <= cur]
    X = np.array([[1.0] + [x["f"][k] for k in keys] for x in train])
    y = np.array([x["margin"] for x in train])
    lam = np.eye(X.shape[1]) * 5.0
    lam[0, 0] = 0
    w = np.linalg.solve(X.T @ X + lam, X.T @ y)
    coef = {"home": float(w[0]), **{k: float(w[i + 1]) for i, k in enumerate(keys)}}
    resid = y - X @ w
    sigma = float(np.std(resid)) or cfg["sigma0"]
    tb = np.array([x["total"] - x["tot"] for x in train])
    tot_bias = float(np.mean(tb)) if len(tb) else 0.0

    names = {"strength": "Team strength", "form": "Recent form", "efficiency": "Yards per play",
             "luck": "Shooting luck" if lg == "nba" else "Turnover margin",
             "rest": "Rest", "b2b": "Back-to-back", "missing": "Missing players"}
    expl = {
        "strength": ("net points per 100 possessions, opponent-adjusted, at tonight's pace, with last season as a starting point"
                     if lg == "nba" else "opponent-adjusted scoring margin this season, with last season as a starting point"),
        "luck": ("3-point shooting over the last 10 games vs each team's norm, for and against (hot shooting tends to cool off)"
                 if lg == "nba" else "takeaways minus giveaways per game"),
        "form": f"last {cfg['form_n']} games compared with the season rating",
        "efficiency": "yards per play, opponent-adjusted",
        "rest": "days since each team's last game",
        "b2b": "second night of a back-to-back",
        "missing": "box-score value of regulars who sit" if lg == "nba" else "starting quarterback out",
    }

    def project(f, tot):
        comps = [["Home court" if lg == "nba" else "Home field", round(coef["home"], 2), "fitted home edge"]]
        mg = coef["home"]
        for k in keys:
            c = coef[k] * f[k]
            mg += c
            comps.append([names[k], round(c, 2), f"{expl[k]} (gap {f[k]:+.2f} × weight {coef[k]:.2f})"])
        return mg, ncdf(mg / sigma), tot + tot_bias, comps

    out = []
    for x in feats_hist:
        g = x["g"]
        if g["season"] != cur:
            continue
        mg, p, tot, comps = project(x["f"], x["tot"])
        out.append({"d": g["date"], "h": g["home"], "a": g["away"], "m": round(mg, 2), "p": round(p, 4), "t": round(tot, 1),
                    "c": comps, "hs": g["teams"][g["home"]]["pts"], "as": g["teams"][g["away"]]["pts"]})

    # ---------------- upcoming games, with tonight's injury report for absences
    news = {}
    try:
        news = json.load(open(os.path.join(SITE, "news.json"))).get(lg, {}).get("inj", {})
    except Exception:  # noqa: BLE001
        pass
    abbr = {i: t["a"] for i, t in enumerate(D["teams"])}
    pname = {str(p["id"]): p["n"].lower() for p in D["players"]}
    horizon = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=10)).date().isoformat()
    for sg in D.get("sched", []):
        iso, h, a = sg[0], sg[1], sg[2]
        date = dt.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(
            dt.timezone(dt.timedelta(hours=-5))).date().isoformat()
        if date > horizon:
            continue
        if any(o["d"] == date and o["h"] == h and o["a"] == a for o in out):
            continue

        def missing(t):
            regs = regulars(t, cur, date)
            inj = news.get(abbr[t], [])
            tot = 0.0
            for pid, v in regs.items():
                for i in inj:
                    if str(i.get("id")) == pid or i.get("n", "").lower() == pname.get(pid, ""):
                        st = (i.get("s") or "").lower()
                        tot += v * (1.0 if st in ("out", "injured reserve", "doubtful") else 0.5 if st == "questionable" else 0)
            return tot
        f, tot = features(cur, date, h, a, missing(h), missing(a))
        mg, p, tot, comps = project(f, tot)
        out.append({"d": date, "h": h, "a": a, "m": round(mg, 2), "p": round(p, 4), "t": round(tot, 1), "c": comps})

    # ---------------- attach the book's lines (comparison only) and print the record
    sp = {}
    try:
        sp = json.load(open(os.path.join(SITE, f"spreads_{lg}.json"))).get("rows", {})
    except Exception:  # noqa: BLE001
        pass
    for o in out:
        row = sp.get(f"{o['d']}|{abbr[o['h']]}")
        if row:
            o["line"] = {"sp": row[3], "tot": row[4], "ml": row[8] if len(row) > 8 else None,
                         "mla": (sp.get(f"{o['d']}|{abbr[o['a']]}") or [None] * 9)[8] if len(sp.get(f"{o['d']}|{abbr[o['a']]}") or []) > 8 else None,
                         "pre": row[6]}
    done = [o for o in out if "hs" in o and o["hs"] != o["as"]]
    su = sum((o["m"] > 0) == (o["hs"] > o["as"]) for o in done)
    wl = [o for o in done if o.get("line") and o["line"]["sp"] not in (None, 0)]
    fav = sum(((o["line"]["sp"] < 0) == (o["hs"] > o["as"])) for o in wl)
    su_wl = sum(((o["m"] > 0) == (o["hs"] > o["as"])) for o in wl)
    ats = [o for o in wl if (o["hs"] - o["as"] + o["line"]["sp"]) != 0 and (o["m"] + o["line"]["sp"]) != 0]
    ats_w = sum(((o["m"] + o["line"]["sp"]) > 0) == ((o["hs"] - o["as"] + o["line"]["sp"]) > 0) for o in ats)
    tl = [o for o in done if o.get("line") and o["line"]["tot"] and (o["hs"] + o["as"]) != o["line"]["tot"] and o["t"] != o["line"]["tot"]]
    ou_w = sum(((o["t"] > o["line"]["tot"]) == ((o["hs"] + o["as"]) > o["line"]["tot"])) for o in tl)
    summary = {"games": len(done), "winners": [su, len(done) - su], "book_fav": [fav, len(wl) - fav], "winners_lined": [su_wl, len(wl) - su_wl],
               "ats": [ats_w, len(ats) - ats_w], "totals": [ou_w, len(tl) - ou_w], "sigma": round(sigma, 2),
               "coef": {k: round(v, 3) for k, v in coef.items()}, "trained_on": sorted({x["g"]["season"] for x in train}),
               "updated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}
    json.dump({"summary": summary, "games": out}, open(os.path.join(SITE, f"winners_{lg}.json"), "w"), separators=(",", ":"),
              default=lambda v: v.item() if hasattr(v, "item") else str(v))
    print(f"winners {lg}: {summary}")


if __name__ == "__main__":
    for lg in ("nba", "nfl"):
        try:
            run(lg)
        except Exception as e:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            print(lg, "winners failed:", e)
