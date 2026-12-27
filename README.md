# HTML Game Playtest

A tiny automated playtester for single-file HTML games. It opens your game in a real Chromium browser (mobile viewport, touch enabled), simulates finger drags across the canvas, takes step-by-step screenshots, and collects console errors — so you can spot layout bugs, reversed animations, and JS errors before shipping, instead of using your players as testers.

Built by an indie short-video creator who ships HTML mini-games and Douyin effects; this is the exact script used to self-check every game before delivery.

## Usage

```bash
pip install playwright
playwright install chromium
python3 playtest.py <game.html> [output-dir]
```

Screenshots land in the output dir (`1-open.png`, `2-level.png`, drag steps, …) and any console/page errors are printed at the end.

## How it works

1. Opens the local HTML file at 375×667 with touch enabled.
2. Screenshots the first screen.
3. If a level-select node exists (`button.node:not(.locked)`), clicks level 1 and screenshots again.
4. Finds the main canvas (`#panCv` or the first `<canvas>`) and performs serpentine touch drags across it, screenshotting each step.
5. Reports collected console errors.

## License

MIT. Depends on [Playwright](https://playwright.dev/) (Apache-2.0).

---

## 中文说明

单文件 HTML 小游戏的自动试玩脚本：用真浏览器（手机尺寸、带触摸）打开游戏，模拟手指在画布上拖动试玩，逐步截图并收集控制台报错。交付前先自己验一遍，不让玩家当测试员。

用法：`python3 playtest.py <游戏.html> [截图目录]`，需先装 Playwright 和 Chromium。
