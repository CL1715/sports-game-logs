"""Grade one day's Top calls against the saved PrizePicks lines, using the site's own logic.

Usage: python3 scripts/grade_day.py YYYY-MM-DD [nba|nfl ...]
Serves site/ locally, opens it in headless Chrome (Playwright) and runs the page's
allPicks(), so the numbers match the Accuracy page exactly. Prints JSON per league.
"""
import asyncio, functools, http.server, json, os, sys, threading

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
DAY = sys.argv[1]
LEAGUES = sys.argv[2:] or ["nba", "nfl"]
TOP = {"nba": 0.65, "nfl": 0.70}

JS = """async ([lg,d,tm])=>{location.hash='acc-'+lg;await new Promise(r=>setTimeout(r,3000));const h=await loadHist(lg);
const all=allPicks(h),done=all.filter(x=>x.res!=='pend'&&x.conf>=tm),day=done.filter(x=>x.r[0]===d);
const rec=a=>{const w=a.filter(x=>x.res==='hit').length,l=a.filter(x=>x.res==='miss').length;return {w,l,pct:w+l?Math.round(w/(w+l)*100):null}};
const tiers={};for(const c of [.55,.6,.65,.7,.75,.8]){const a=all.filter(x=>x.r[0]===d&&x.res!=='pend'&&x.conf>=c);tiers[c]={all:rec(a),over:rec(a.filter(x=>x.side==='over')),under:rec(a.filter(x=>x.side==='under'))}}
return {league:lg,day:d,graded:day.length>0,pending:all.filter(x=>x.r[0]===d&&x.res==='pend'&&x.conf>=tm).length,
 top:rec(day),over:rec(day.filter(x=>x.side==='over')),under:rec(day.filter(x=>x.side==='under')),pushes:day.filter(x=>x.res==='push').length,tiers,
 running:rec(done),days:[...new Set(done.map(x=>x.r[0]))].sort(),
 picks:day.sort((a,b)=>b.conf-a.conf).map(x=>({res:x.res,player:x.p&&x.p.n,side:x.side,line:x.line,stat:x.r[2],conf:Math.round(x.conf*100),proj:+x.r[4].toFixed(1),actual:x.a}))}}"""


def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE)
    h.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


async def main():
    from playwright.async_api import async_playwright
    port = serve()
    async with async_playwright() as p:
        exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        b = await p.chromium.launch(executable_path=exe)
        pg = await b.new_page()

        async def espn(r):
            await r.fulfill(status=200, content_type="application/json",
                            headers={"Access-Control-Allow-Origin": "*"}, body='{"events":[]}')
        await pg.route("https://site.api.espn.com/**", espn)
        await pg.goto(f"http://127.0.0.1:{port}/index.html#home-nba")
        await pg.wait_for_timeout(3000)
        for lg in LEAGUES:
            print(json.dumps(await pg.evaluate(JS, [lg, DAY, TOP[lg]])))
        await b.close()

asyncio.run(main())
