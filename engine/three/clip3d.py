import asyncio, sys, os, math, numpy as np, cv2
from playwright.async_api import async_playwright
def whip(t):
    u = min(1, max(0, (t - 3.25) / .55)); return u * u * (3 - 2 * u)
async def main(mode, outdir, n):
    os.makedirs(outdir, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        await pg.goto(f"http://localhost:8765/street.html?mode={mode}"); await pg.wait_for_function("window.READY === true", timeout=240000)
        for i in range(n):
            t = i / 30
            fast = abs(whip(t) - whip(t - 1 / 30)) > .01
            subs = [t - k / 30 / 5 for k in range(5)] if fast else [t]
            acc = None
            for st in subs:
                await pg.evaluate(f"renderFrame({st:.4f}, {whip(st):.4f})")
                buf = await pg.screenshot(type='png'); im = cv2.imdecode(np.frombuffer(buf, np.uint8), 1).astype(np.float32)
                acc = im if acc is None else acc + im
            cv2.imwrite(f"{outdir}/f{i:04d}.jpg", (acc / len(subs)).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2], int(sys.argv[3])))
