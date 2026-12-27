#!/usr/bin/env python3
"""自动试玩脚本：用真浏览器打开本地 HTML 游戏，模拟手指拖动试玩，逐步截图并收集控制台报错。
用法: playtest.py <html文件> [输出目录]
由 info-venv 的 playwright + chromium 驱动（Crawl4AI 同套环境，无需另装）。"""
import sys, os, asyncio
from playwright.async_api import async_playwright

async def main():
    html = os.path.abspath(sys.argv[1])
    outdir = sys.argv[2] if len(sys.argv) > 2 else "/tmp/playtest-shots"
    os.makedirs(outdir, exist_ok=True)
    errors = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 375, "height": 667}, is_mobile=True, has_touch=True)
        page.on("console", lambda m: errors.append(m.text) if m.type in ("error",) else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto("file://" + html)
        await page.wait_for_timeout(1200)
        await page.screenshot(path=f"{outdir}/1-open.png")

        # 若有选关节点（修复化妆品），点第 1 关
        node = await page.query_selector("button.node:not(.locked)")
        if node:
            await node.click()
            await page.wait_for_timeout(800)
            await page.screenshot(path=f"{outdir}/2-level.png")

        # 找主画布做蛇形拖动试玩
        cv = await page.query_selector("#panCv") or await page.query_selector("canvas")
        if cv:
            box = await cv.bounding_box()
            if box:
                cx, cy, w, h = box["x"], box["y"], box["width"], box["height"]
                rows = 9
                for r in range(rows):
                    y = cy + h * (0.08 + 0.84 * r / (rows - 1))
                    x0, x1 = (cx + w * 0.08, cx + w * 0.92) if r % 2 == 0 else (cx + w * 0.92, cx + w * 0.08)
                    await page.mouse.move(x0, y)
                    await page.mouse.down()
                    await page.mouse.move(x1, y, steps=24)
                    await page.mouse.up()
                    if r == 3:
                        await page.screenshot(path=f"{outdir}/3-playing.png")
                await page.wait_for_timeout(600)
                await page.screenshot(path=f"{outdir}/4-after-drag.png")
        await browser.close()
    print("screenshots:", sorted(os.listdir(outdir)))
    print("console errors:", errors if errors else "NONE")

asyncio.run(main())
