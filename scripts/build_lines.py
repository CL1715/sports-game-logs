"""Save pre-game player prop lines from PrizePicks and Kalshi so the Accuracy page can grade picks against them.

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
PP_STAT = {"nba": {"Points": "PTS", "Rebounds": "REB", "Assists": "AST", "3-PT Made": "3PM", "Pts+Rebs+Asts": "PRA"},
           "nfl": {"Pass Yards": "PYD", "Pass TDs": "PTD", "Rush Yards": "RYD", "Receiving Yards": "RECYD",
                   "Receptions": "REC", "Rush+Rec Yds": "R+R YDS"}}
KS_STAT = {"nba": [("three", "3PM"), ("3-point", "3PM"), ("3pt", "3PM"), ("points", "PTS"), ("rebounds", "REB"), ("assists", "AST")],
           "nfl": [("passing yards", "PYD"), ("pass yards", "PYD"), ("passing touchdowns", "PTD"), ("passing tds", "PTD"),
                   ("rushing yards", "RYD"), ("rush yards", "RYD"), ("receiving yards", "RECYD"), ("rec yards", "RECYD"),
                   ("receptions", "REC")]}
KS_SKIP = ("series", "season", "leader", "protected", "first round", "highest", "every", "finals", "playoff", "quarter",
           "half", "combo", "parlay", "mvp", "award", "total points", "team")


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


def match(by_name, abbr, name, team=None):
    ps = by_name.get(norm(name)) or []
    if team and len(ps) > 1:
        ps = [p for p in ps if abbr[p["t"]] == team] or ps
    return ps[0] if len(ps) == 1 or (ps and team) else None


def prizepicks(lg, by_name, abbr):
    url = f"https://api.prizepicks.com/projections?league_id={PP_LEAGUE[lg]}&per_page=2000&single_stat=true&game_mode=pickem"
    js = fetch(url)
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
        if not p or a.get("line_score") is None or not a.get("start_time"):
            continue
        st = datetime.fromisoformat(a["start_time"])
        out.append((st.astimezone(ET).date().isoformat(), p, stat, float(a["line_score"]), None, st))
    return out


def kalshi_series(lg):
    js = fetch("https://api.elections.kalshi.com/trade-api/v2/series?category=Sports")
    want = ("nba", "pro basketball") if lg == "nba" else ("nfl", "pro football")
    found = []
    for s in js.get("series", []):
        t, title = s.get("ticker", ""), (s.get("title") or "").lower()
        if not t.upper().startswith("KX" + lg.upper()) and not any(w in title for w in want):
            continue
        if "wnba" in title or t.upper().startswith("KXWNBA") or any(k in title for k in KS_SKIP):
            continue
        stat = next((v for k, v in KS_STAT[lg] if k in title), None)
        if stat and ("player" in title or re.search(r"(PTS|REB|AST|3PT|YDS|REC|TD)", t.upper())):
            found.append((t, stat))
    return found


MON = {m: i for i, m in enumerate(["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}


def kalshi(lg, by_name, abbr):
    out = []
    series = kalshi_series(lg)
    print(f"{lg}: kalshi series {series}")
    for ticker, stat in series:
        cursor, markets = "", []
        for _ in range(10):
            js = fetch(f"https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker={ticker}&status=open&limit=1000" + (f"&cursor={cursor}" if cursor else ""))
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
        rows = saved.setdefault("rows", {})
        d, by_name, abbr, start = load_base(lg)
        for src, fn in (("pp", prizepicks), ("ks", kalshi)):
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
            print(f"{lg} {src}: {len(got)} lines found, {n} pre-game saved")
        with open(path, "w") as f:
            json.dump(saved, f, separators=(",", ":"))
        print(f"{lg}: {len(rows)} lines on file")


if __name__ == "__main__":
    main()
