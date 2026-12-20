import asyncio, sys, json
from playwright.async_api import async_playwright
async def main(q, cams, out):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = await b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=int(__import__('os').environ.get('DPR','1')))
        pg.on("pageerror", lambda e: print("pageerror:", e))
        await pg.goto(f"http://localhost:8765/world.html?{q}"); await pg.wait_for_function("window.READY === true", timeout=240000)
        for k, c in enumerate(json.loads(cams)):
            await pg.evaluate(f"renderFrame({__import__('os').environ.get('T','0')}, {json.dumps(c)})"); await pg.screenshot(path=out.replace('.png', f'_{k}.png'))
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3]))
