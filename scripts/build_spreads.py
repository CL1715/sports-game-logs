"""Save each NBA game's point spread and total from ESPN's public scoreboard, for looking back only.

The spread is never a model input. It is shown next to picks so they can be filtered by expected closeness.

Writes site/spreads_nba.json:
  {"rows": {"date|TEAM": [date, team, opp, spread, total, details, pre, saved_at]}}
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
API = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates={}"
FIRST_DAY = "2026-11-29"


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


def main():
    base = json.load(open(os.path.join(SITE, "nba.json")))
    by_name = {t["n"].lower(): t["a"] for t in base["teams"]}
    path = os.path.join(SITE, "spreads_nba.json")
    rows = json.load(open(path)).get("rows", {}) if os.path.exists(path) else {}
    now = dt.datetime.now(dt.timezone.utc)
    today = now.astimezone(ET).date()
    have = {k.split("|")[0] for k in rows}
    days = [today, today + dt.timedelta(days=1)]
    d = dt.date.fromisoformat(FIRST_DAY)
    while d < today:  # back-fill nights we never saved (ESPN usually keeps the closing line on finished games)
        if d.isoformat() not in have:
            days.append(d)
        d += dt.timedelta(days=1)
    saved = 0
    for d in sorted(set(days)):
        data = get(API.format(d.strftime("%Y%m%d")))
        if not data:
            continue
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
                    rows[key] = [date, side[hw], opp, sp, total, details, pre, now.strftime("%Y-%m-%dT%H:%MZ")]
                    saved += 1
            except Exception as e:  # noqa: BLE001
                print("  event parse failed:", e)
        time.sleep(0.3)
    json.dump({"rows": rows}, open(path, "w"), separators=(",", ":"))
    print(f"spreads: {saved} team-games updated, {len(rows)} saved")


if __name__ == "__main__":
    main()
