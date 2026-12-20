import asyncio, sys, os
from playwright.async_api import async_playwright
async def main(html, dur, out):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"]); pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        await pg.goto(f"file:///home/claude/video/{html}"); await pg.wait_for_timeout(1200)
        for i in range(int(dur * 30)):
            await pg.evaluate(f"render({i/30:.4f})")
            await pg.screenshot(path=f"{out}/u{i:04d}.png", omit_background=True)
        await b.close()
asyncio.run(main(sys.argv[1], float(sys.argv[2]), sys.argv[3]))
