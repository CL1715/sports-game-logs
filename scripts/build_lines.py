"""Save pre-game PrizePicks player prop lines so the Accuracy page can grade picks against them.

The lines are only used for grading. The model and the projections never read them.

Writes site/lines_nba.json and site/lines_nfl.json:
  {"rows": {"date|pid|stat|src": [date, pid, stat, src, line, ladder_or_null, saved_at]}}
  src "pp" = PrizePicks standard line; "ks" = Kalshi, where line is the 50% point of the price ladder and
  ladder is [[strike, yes_bid, yes_ask], ...] (strike = "more than this" threshold).
Each run overwrites a line only while its game hasn't started, so the saved value is the last pre-game one.

Run after build_data.py:  python scripts/build_lines.py site
"""
import json
import os
import re
import sys
import time
import unicodedata
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
ET = ZoneInfo("America/New_York")
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
      "Accept": "application/json"}

PP_LEAGUE = {"nba": 7, "nfl": 9}
PP_STAT = {"nba": {"Points": "PTS", "Rebounds": "REB", "Assists": "AST", "3-PT Made": "3PM", "Pts+Rebs+Asts": "PRA",
                   "Pts+Rebs": "P+R", "Pts+Asts": "P+A", "Rebs+Asts": "R+A", "Blks+Stls": "STL+BLK", "Steals": "STL",
                   "Blocked Shots": "BLK", "Turnovers": "TO", "3-PT Attempted": "3PA", "Free Throws Attempted": "FTA",
                   "FG Attempted": "FGA"},
           "nfl": {"Pass Yards": "PYD", "Pass TDs": "PTD", "Rush Yards": "RYD", "Receiving Yards": "RECYD",
                   "Receptions": "REC", "Rush+Rec Yds": "R+R YDS", "Pass Attempts": "ATT", "Pass Completions": "CMP",
                   "Rush Attempts": "CAR", "INT": "INT", "Pass INTs": "INT", "Interceptions": "INT", "Rec Targets": "TGT",
                   "Pass+Rush Yds": "P+R YDS"}}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z ]", "", s)
    s = re.sub(r"\b(jr|sr|ii|iii|iv)\b", "", s)
    return re.sub(r"\s+", " ", s).strip()


def load_base(lg):
    with open(os.path.join(SITE, f"{lg}.json")) as f:
        d = json.load(f)
    by_name = {}
    for p in d["players"]:
        by_name.setdefault(norm(p["n"]), []).append(p)
    abbr = [t["a"] for t in d["teams"]]
    # game start for each (team abbr, ET date)
    start = {}
    for g in d["sched"]:
        t = datetime.fromisoformat(g[0].replace("Z", "+00:00"))
        day = t.astimezone(ET).date().isoformat()
        for ti in (g[1], g[2]):
            start[(abbr[ti], day)] = t
    return d, by_name, abbr, start


ALIAS_TEAM = {"WAS": "WSH", "WSH": "WAS", "LAR": "LA", "LA": "LAR", "NOP": "NO", "NO": "NOP", "GSW": "GS", "GS": "GSW",
              "SAS": "SA", "SA": "SAS", "NYK": "NY", "NY": "NYK", "UTA": "UTAH", "UTAH": "UTA", "PHO": "PHX", "PHX": "PHO",
              "JAC": "JAX", "JAX": "JAC"}


def match(by_name, abbr, name, team=None):
    """Exact normalized name first (team breaks ties); then same last name + first initial on the same team."""
    n = norm(name)
    ps = by_name.get(n) or []
    teams = {team, ALIAS_TEAM.get(team)} if team else set()
    if len(ps) > 1 and team:
        ps = [p for p in ps if abbr[p["t"]] in teams] or ps
    if ps:
        return ps[0] if len(ps) == 1 or team else None
    if not team or " " not in n:
        return None
    first, last = n.split(" ", 1)
    cands = [p for k, lst in by_name.items() if k.endswith(" " + last) and k[:1] == first[:1] for p in lst if abbr[p["t"]] in teams]
    return cands[0] if len(cands) == 1 else None


MISSED = set()


def prizepicks(lg, by_name, abbr):
    js, err = None, None
    for host in ("partner-api.prizepicks.com", "api.prizepicks.com"):
        try:
            js = fetch(f"https://{host}/projections?league_id={PP_LEAGUE[lg]}&per_page=2000&single_stat=true")
            break
        except Exception as e:  # noqa: BLE001
            err = e
    if js is None:
        raise err
    people = {x["id"]: x.get("attributes", {}) for x in js.get("included", []) if x.get("type") == "new_player"}
    out = []
    for x in js.get("data", []):
        a = x.get("attributes", {})
        stat = PP_STAT[lg].get(a.get("stat_type")) or PP_STAT[lg].get(a.get("stat_display_name"))
        if not stat or (a.get("odds_type") or "standard") != "standard" or a.get("status") not in (None, "pre_game"):
            continue
        rel = (x.get("relationships", {}).get("new_player") or {}).get("data") or {}
        pp = people.get(rel.get("id"), {})
        if not pp or pp.get("combo") or "+" in str(pp.get("name", "")):
            continue
        p = match(by_name, abbr, pp.get("name"), pp.get("team"))
        if not p:
            MISSED.add(f'{pp.get("name")} ({pp.get("team")})')
            continue
        if a.get("line_score") is None or not a.get("start_time"):
            continue
        st = datetime.fromisoformat(a["start_time"])
        out.append((st.astimezone(ET).date().isoformat(), p, stat, float(a["line_score"]), None, st))
    return out


# Only the plain single-game player prop ladders. Kalshi also lists combos (PA, PR, RA), head-to-head, "precise",
# escalator, season and series markets under similar names, so the tickers are whitelisted.
KS_SERIES = {"nba": [("KXNBAPTS", "PTS"), ("KXNBAREB", "REB"), ("KXNBAAST", "AST"), ("KXNBA3PT", "3PM"), ("KXNBAPRA", "PRA")],
             "nfl": [("KXNFLPASSYDS", "PYD"), ("KXNFLRSHYDS", "RYD"), ("KXNFLRECYDS", "RECYD"), ("KXNFLREC", "REC"),
                     ("KXNFLPASSTDS", "PTD"), ("KXNFLRRYDS", "R+R YDS")]}


def kalshi_series(lg):
    return KS_SERIES[lg]


MON = {m: i for i, m in enumerate(["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}


def kalshi(lg, by_name, abbr):
    out = []
    series = kalshi_series(lg)
    for ticker, stat in series:
        cursor, markets = "", []
        for _ in range(10):
            time.sleep(0.6)  # stay under Kalshi's public rate limit
            try:
                js = fetch(f"https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker={ticker}&status=open&limit=1000" + (f"&cursor={cursor}" if cursor else ""))
            except Exception as e:  # noqa: BLE001
                print(f"{lg}: kalshi {ticker} failed ({e})")
                break
            markets += js.get("markets", [])
            cursor = js.get("cursor")
            if not cursor:
                break
        ladders = {}
        for m in markets:
            ev = m.get("event_ticker", "")
            dm = re.search(r"-(\d{2})([A-Z]{3})(\d{2})", ev)
            name = (m.get("yes_sub_title") or m.get("title") or "").split(":")[0].strip()
            strike = m.get("floor_strike")
            if not dm or not name or strike is None or m.get("strike_type") not in (None, "greater"):
                continue
            day = f"20{dm.group(1)}-{MON[dm.group(2)]:02d}-{dm.group(3)}"
            bid = float(m.get("yes_bid_dollars") or 0)
            ask = float(m.get("yes_ask_dollars") or 0)
            ladders.setdefault((day, name), []).append([float(strike), round(bid, 3), round(ask, 3)])
        for (day, name), lad in ladders.items():
            p = match(by_name, abbr, name)
            if not p:
                continue
            lad.sort()
            pts = [(s, (b + a) / 2) for s, b, a in lad if 0 < a < 1 and b > 0]
            line = None
            for (s1, p1), (s2, p2) in zip(pts, pts[1:]):  # probability falls as the strike rises; find the 50% point
                if p1 >= .5 >= p2 and p1 != p2:
                    line = s1 + (p1 - .5) / (p1 - p2) * (s2 - s1)
                    break
            if line is None and pts:
                line = min(pts, key=lambda x: abs(x[1] - .5))[0]
            if line is None:
                continue
            out.append((day, p, stat, round(line, 2), lad, None))
    return out


def main():
    now = datetime.now(timezone.utc)
    for lg in ("nba", "nfl"):
        path = os.path.join(SITE, f"lines_{lg}.json")
        try:
            with open(path) as f:
                saved = json.load(f)
        except (OSError, ValueError):
            saved = {"rows": {}}
        if saved.get("v") != 2:  # v1 mixed in combo and head-to-head Kalshi markets
            saved = {"v": 2, "rows": {}}
        rows = {k: v for k, v in saved["rows"].items() if v[3] == "pp"}
        saved["rows"] = rows
        d, by_name, abbr, start = load_base(lg)
        for src, fn in (("pp", prizepicks),):  # PrizePicks only (Kalshi dropped to keep it simple)
            try:
                got = fn(lg, by_name, abbr)
            except Exception as e:  # noqa: BLE001
                print(f"{lg} {src}: failed ({e})")
                continue
            n = 0
            for day, p, stat, line, lad, st in got:
                tip = start.get((abbr[p["t"]], day)) or st
                if tip is None or tip <= now:  # only pre-game lines
                    continue
                rows[f"{day}|{p['id']}|{stat}|{src}"] = [day, str(p["id"]), stat, src, line, lad, int(time.time())]
                n += 1
            print(f"{lg} {src}: {len(got)} lines matched, {n} pre-game saved; {len(MISSED)} names not matched: {sorted(MISSED)[:25]}")
            MISSED.clear()
        with open(path, "w") as f:
            json.dump(saved, f, separators=(",", ":"))
        print(f"{lg}: {len(rows)} lines on file")


if __name__ == "__main__":
    main()
