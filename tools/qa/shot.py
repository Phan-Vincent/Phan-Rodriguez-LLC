import asyncio, sys, subprocess, time
from playwright.async_api import async_playwright
ROOT=str(__import__("pathlib").Path(__file__).resolve().parents[2])
SRV=subprocess.Popen(["python3","-m","http.server","8765"],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for site in sys.argv[1].split(","):
            for vw,tag,full in ((1440,"d",False),(390,"m",True)):
                c=await b.new_context(viewport={"width":vw,"height":900},reduced_motion="reduce")
                await c.route("**/*", lambda r: r.abort() if "localhost" not in r.request.url else r.continue_())
                pg=await c.new_page(); await pg.goto(f"http://localhost:8765/mockups/{site}/",wait_until="load"); await pg.wait_for_timeout(200)
                await pg.screenshot(path=f"/tmp/shot-{site}-{tag}.png",full_page=full); await c.close()
        await b.close()
try: asyncio.run(main())
finally: SRV.terminate()
