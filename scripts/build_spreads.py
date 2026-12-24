"""Save each NBA and NFL game's point spread, total and moneylines from ESPN's public scoreboard, for looking back only.

The spread is never a model input. It is shown next to picks so they can be filtered by expected closeness.

Writes site/spreads_nba.json and site/spreads_nfl.json:
  {"rows": {"date|TEAM": [date, team, opp, spread, total, details, pre, saved_at, moneyline]}, "checked": [dates]}
  spread is from that team's side (negative = favored, e.g. -6.5). pre=1 means saved before tip-off
  (refreshed every run until the game starts); pre=0 means captured after the game (back-filled nights).

Run after build_data.py:  python scripts/build_spreads.py site
"""
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.request
from zoneinfo import ZoneInfo

SITE = sys.argv[1] if len(sys.argv) > 1 else "site"
ET = ZoneInfo("America/New_York")
API = {"nba": "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates={}",
       "nfl": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?dates={}"}
SUMMARY = {"nba": "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event={}",
           "nfl": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event={}"}
FIRST_DAY = {"nba": "2026-10-20", "nfl": "2026-09-09"}  # back-fill from the start of each season


def get(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (sports-game-logs)"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if attempt == 2:
                print("  failed:", url, e)
                return None
            time.sleep(2)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def ml_of(odds, hw):
    """American moneyline for one side, from either of ESPN's two odds layouts."""
    v = (odds.get(f"{hw}TeamOdds") or {}).get("moneyLine")
    if v is None:
        m = ((odds.get("moneyline") or {}).get(hw) or {})
        v = (m.get("close") or m.get("open") or {}).get("odds")
    try:
        return int(float(str(v).replace("+", ""))) if v not in (None, "", "OFF", "EVEN") else (100 if v == "EVEN" else None)
    except (TypeError, ValueError):
        return None


def main(lg):
    base = json.load(open(os.path.join(SITE, f"{lg}.json")))
    by_name = {t["n"].lower(): t["a"] for t in base["teams"]}
    path = os.path.join(SITE, f"spreads_{lg}.json")
    old_file = json.load(open(path)) if os.path.exists(path) else {}
    rows = old_file.get("rows", {})
    checked = set(old_file.get("checked", [])) if old_file.get("v") == 2 else set()
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(ET).date()
    have = {k.split("|")[0] for k in rows} | checked
    days = [today, today + dt.timedelta(days=1)]
    d = dt.date.fromisoformat(FIRST_DAY[lg])
    while d < today:  # back-fill days we never saved (ESPN usually keeps the closing line on finished games)
        if d.isoformat() not in have:
            days.append(d)
        d += dt.timedelta(days=1)
    saved = 0
    for d in sorted(set(days)):
        data = get(API[lg].format(d.strftime("%Y%m%d")))
        if not data:
            continue
        complete = True
        for ev in data.get("events", []):
            try:
                comp = (ev.get("competitions") or [{}])[0]
                state = ((ev.get("status") or {}).get("type") or {}).get("state", "")
                side, esp = {}, {}
                for c in comp.get("competitors", []):
                    t = c.get("team") or {}
                    a = by_name.get((t.get("displayName") or "").lower())
                    side[c.get("homeAway")] = a
                    esp[c.get("homeAway")] = (t.get("abbreviation") or "").upper()
                if not side.get("home") or not side.get("away"):
                    continue
                odds = (comp.get("odds") or [None])[0]
                if not odds and state == "post" and ev.get("id"):
                    # finished games drop their odds from the scoreboard; the game summary keeps them
                    summ = get(SUMMARY[lg].format(ev["id"]))
                    pc = (summ or {}).get("pickcenter") or []
                    odds = pc[0] if pc else None
                    if summ is None:
                        complete = False
                    time.sleep(0.15)
                if not odds:
                    continue
                details = str(odds.get("details") or "")
                total = num(odds.get("overUnder"))
                m = re.search(r"([A-Za-z]+)\s*([+-]?\d+(?:\.\d+)?)", details)
                size = abs(num(odds.get("spread")) or (num(m.group(2)) if m else 0) or 0)
                if details.upper().startswith("EVEN") or size == 0:
                    fav, size = None, 0.0
                elif m and m.group(1).upper() == esp["home"]:
                    fav = "home"
                elif m and m.group(1).upper() == esp["away"]:
                    fav = "away"
                elif (odds.get("homeTeamOdds") or {}).get("favorite"):
                    fav = "home"
                elif (odds.get("awayTeamOdds") or {}).get("favorite"):
                    fav = "away"
                else:
                    continue
                date = (dt.datetime.fromisoformat(ev["date"].replace("Z", "+00:00")).astimezone(ET).date().isoformat()
                        if ev.get("date") else d.isoformat())
                pre = 1 if state == "pre" else 0
                for hw in ("home", "away"):
                    key = f"{date}|{side[hw]}"
                    old = rows.get(key)
                    if old and old[6] == 1 and not pre:
                        continue  # keep the last pre-game number once the game starts
                    sp = 0.0 if fav is None else (-size if fav == hw else size)
                    opp = side["away" if hw == "home" else "home"]
                    rows[key] = [date, side[hw], opp, sp, total, details, pre, now.strftime("%Y-%m-%dT%H:%MZ"), ml_of(odds, hw)]
                    saved += 1
            except Exception as e:  # noqa: BLE001
                print("  event parse failed:", e)
        if d < today and complete:
            checked.add(d.isoformat())
        time.sleep(0.3)
    json.dump({"v": 2, "rows": rows, "checked": sorted(checked)}, open(path, "w"), separators=(",", ":"))
    print(f"spreads {lg}: {saved} team-games updated, {len(rows)} saved")


if __name__ == "__main__":
    for lg in ("nba", "nfl"):
        try:
            main(lg)
        except Exception as e:  # noqa: BLE001
            print(lg, "spreads failed:", e)
