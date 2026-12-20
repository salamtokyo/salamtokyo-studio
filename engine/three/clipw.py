import asyncio, sys, os
from playwright.async_api import async_playwright
async def main(q, outdir, n):
    os.makedirs(outdir, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        await pg.goto(f"http://localhost:8765/world.html?{q}"); await pg.wait_for_function("window.READY === true", timeout=240000)
        for i in range(n):
            await pg.evaluate(f"renderFrame({i/30:.4f})"); await pg.screenshot(path=f"{outdir}/f{i:04d}.jpg", type='jpeg', quality=92)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2], int(sys.argv[3])))
