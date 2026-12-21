import os
import asyncio, sys, json, os
from playwright.async_api import async_playwright
SHOTS = [  # (first_frame, last_frame_inclusive, cam_start, cam_end, min walker distance)
 (0, 121, [0.2, 1.5, -1.2, 1.05, 1.45, -5.2, 3.6], [0.3, 1.5, -1.8, 1.05, 1.45, -5.2, 3.0], 3.0),
 (116, 251, [0.9, 1.5, 0.4, -1.1, 1.3, -4.0, 4.6], [0.8, 1.5, -0.2, -1.1, 1.3, -4.0, 4.0], 3.0),
 (245, 653, [0.0, 1.4, 8.4, 0.2, 1.8, -10, 4.6], [0.1, 1.4, 4.8, 0.2, 1.8, -10, 4.4], 3.9),
 (647, 1490, [0.85, 1.45, 4.6, 1.0, 1.2, -1.5, 5.6], [0.78, 1.45, 4.2, 1.0, 1.2, -1.5, 5.2], 5.3),
]
async def main(out):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        await pg.goto("http://localhost:8765/world.html?mode=day&arcade=1&backdrop=1&noold=1&dpr=2" + os.environ.get("BGQ", "")); await pg.wait_for_function("window.READY === true", timeout=300000)
        for si, (a, z, c0, c1, mind) in enumerate(SHOTS):
            await pg.evaluate(f'window.MIND = {mind}')
            for i in range(a, z + 1):
                fn = f"{out}/s{si}_{i:04d}.jpg"
                if os.path.exists(fn): continue
                u = (i - a) / max(1, z - a); c = [x + (y - x) * u for x, y in zip(c0, c1)]
                await pg.evaluate(f"renderFrame({5 + i/30:.4f}, {json.dumps(c)})")
                await pg.screenshot(path=fn, type='jpeg', quality=92)
            print('shot', si, 'done', flush=True)
        await b.close()
asyncio.run(main(sys.argv[1]))
