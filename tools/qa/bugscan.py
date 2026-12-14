# Bug scan for every page: python3 tools/qa/bugscan.py [pages...]  -> /tmp/bugs.json (all mockups plus the portfolio and outreach pages by default)
import asyncio, json, re, sys, subprocess, time, glob, os
from playwright.async_api import async_playwright
ROOT = str(__import__("pathlib").Path(__file__).resolve().parents[2])
pages = sys.argv[1:] or sorted(glob.glob("mockups/*/index.html", root_dir=ROOT)) + ["index.html", "leads/outreach/index.html"]
SRV = subprocess.Popen(["python3", "-m", "http.server", "8765"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
JS = r"""() => {
  const out = {};
  const ids = {}; document.querySelectorAll('[id]').forEach(e => ids[e.id] = (ids[e.id]||0)+1);
  out.dupIds = Object.keys(ids).filter(k => ids[k] > 1);
  out.badAnchors = [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href')).filter(h => h.length > 1 && !document.getElementById(decodeURIComponent(h.slice(1))));
  out.noAlt = [...document.querySelectorAll('img')].filter(i => !i.hasAttribute('alt')).length;
  out.unnamed = [...document.querySelectorAll('a,button')].filter(e => !(e.innerText.trim() || e.getAttribute('aria-label') || e.getAttribute('title') || e.querySelector('img[alt]:not([alt=""]),svg title'))).map(e => e.outerHTML.slice(0, 80));
  out.badTel = [...document.querySelectorAll('a[href^="tel:"]')].map(a => a.getAttribute('href')).filter(h => !/^tel:\+?1?\d{10}$/.test(h.replace(/[^\d+:tel]/g, '')));
  out.tels = [...new Set([...document.querySelectorAll('a[href^="tel:"]')].map(a => a.getAttribute('href').replace(/\D/g, '').slice(-10)))];
  out.emptyHref = [...document.querySelectorAll('a')].filter(a => !a.getAttribute('href') || a.getAttribute('href') === '#').length;
  out.jsHref = [...document.querySelectorAll('a[href^="javascript:"]')].length;
  out.lang = document.documentElement.lang || '';
  out.title = document.title;
  out.viewport = !!document.querySelector('meta[name=viewport]');
  out.noindex = !!document.querySelector('meta[name=robots][content*=noindex]');
  const hrs = document.querySelector('table'); out.hasTable = !!hrs;
  out.todayMark = !!document.querySelector('tr.today, tr[aria-current], .today, [data-today]');
  out.reducedMotion = [...document.styleSheets].some(s => { try { return [...s.cssRules].some(r => r.media && /reduce/.test(r.media.mediaText)); } catch (e) { return false; } });
  out.overflow = document.documentElement.scrollWidth - window.innerWidth;
  out.offRight = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.right > window.innerWidth + 2 && cs.position !== 'fixed' && !e.closest('[class*=track],[class*=marquee],[class*=rail],[aria-hidden=true]'); }).slice(0, 3).map(e => e.tagName + '.' + e.className);
  out.smallTap = window.innerWidth < 500 ? [...document.querySelectorAll('a,button')].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && r.height < 24 && cs.display !== 'inline' && !e.closest('footer,nav,p,li,address,td,small'); }).slice(0, 3).map(e => e.innerText.trim().slice(0, 30)) : [];
  return out;
}"""
async def main():
    res = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for vw, tag in ((1440, "d"), (390, "m")):
            ctx = await br.new_context(viewport={"width": vw, "height": 900}, reduced_motion="reduce")
            await ctx.route(re.compile(r"https?://(?!localhost)"), lambda r: r.abort())
            for pg_path in pages:
                pg = await ctx.new_page()
                errs, bad = [], []
                pg.on("pageerror", lambda e, errs=errs: errs.append(str(e)[:150]))
                pg.on("console", lambda m, errs=errs: m.type == "error" and "net::ERR_FAILED" not in m.text and "ERR_BLOCKED" not in m.text and errs.append(m.text[:150]))
                pg.on("response", lambda r, bad=bad: r.status >= 400 and "localhost" in r.url and bad.append(f"{r.status} {r.url[22:]}"))
                try:
                    await pg.goto(f"http://localhost:8765/{pg_path}", wait_until="load", timeout=20000)
                    await pg.wait_for_timeout(150)
                    r = await pg.evaluate(JS)
                except Exception as e:
                    r = {"fatal": str(e)[:200]}
                r["errors"], r["missing"] = errs, bad
                res.setdefault(pg_path, {})[tag] = r
                await pg.close()
            await ctx.close()
        await br.close()
    json.dump(res, open("/tmp/bugs.json", "w"), indent=0)
try:
    asyncio.run(main())
finally:
    SRV.terminate()
