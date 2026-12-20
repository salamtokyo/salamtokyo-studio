import asyncio, sys, json, os
from playwright.async_api import async_playwright
async def main(q, cam0, cam1, n, out, t0=5.0):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        await pg.goto(f"http://localhost:8765/world.html?{q}"); await pg.wait_for_function("window.READY === true", timeout=300000)
        for i in range(n):
            u = i / max(1, n - 1); c = [a + (b_ - a) * u for a, b_ in zip(cam0, cam1)]
            await pg.evaluate(f"renderFrame({t0 + i/30:.4f}, {json.dumps(c)})")
            await pg.screenshot(path=f"{out}/b{i:04d}.jpg", type='jpeg', quality=92)
        await b.close()
a = sys.argv; asyncio.run(main(a[1], json.loads(a[2]), json.loads(a[3]), int(a[4]), a[5]))
