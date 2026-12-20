import asyncio, sys
from playwright.async_api import async_playwright
async def main(mode, out):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        pg.on("console", lambda m: print("console:", m.text) if m.type in ("error", "warning") else None)
        pg.on("pageerror", lambda e: print("pageerror:", e))
        await pg.goto(f"http://localhost:8765/street.html?mode={mode}")
        await pg.wait_for_function("window.READY === true", timeout=240000)
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=out)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2]))
