#!/usr/bin/env python3
"""Screenshot every slide at 1920x1080 and report overflow."""
import argparse
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

SLIDES = 5
WIDTH, HEIGHT = 1920, 1080
OUT = Path(__file__).parent / "_screenshots"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://127.0.0.1:9123")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    overflows = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT})
        page.goto(args.url, wait_until="networkidle")
        page.wait_for_timeout(900)

        for i in range(SLIDES):
            page.evaluate(f"window.__gotoSlide({i})")
            page.wait_for_timeout(1200)
            shot = OUT / f"slide_{i + 1:02d}.png"
            page.screenshot(path=str(shot), full_page=False)

            result = page.evaluate(
                """(index) => {
                    const slide = document.querySelectorAll('section.slide')[index];
                    if (!slide) return [];
                    const bad = [];
                    const inner = slide.querySelector('.slide-inner');
                    const topbar = document.querySelector('.topbar');
                    if (inner && topbar) {
                        const first = inner.firstElementChild || inner;
                        const t = first.getBoundingClientRect().top;
                        const tb = topbar.getBoundingClientRect().bottom;
                        if (t < tb - 2) bad.push({side: 'top', el: 'first content', px: Math.round(t), topbar: Math.round(tb)});
                    }
                    const nav = document.querySelector('nav.nav');
                    const navTop = nav ? nav.getBoundingClientRect().top : 1080;
                    slide.querySelectorAll('*').forEach(el => {
                        if (el.classList && (el.classList.contains('cover-glow') || el.classList.contains('slide-inner'))) return;
                        const r = el.getBoundingClientRect();
                        if (r.height > 0 && r.bottom > navTop + 2 && r.bottom <= 1082 && r.top < navTop)
                            bad.push({side: 'under-nav', el: el.tagName.toLowerCase() + '.' + (el.className || '').toString().split(' ')[0], px: Math.round(r.bottom), nav: Math.round(navTop)});
                        const tag = el.tagName.toLowerCase();
                        const cls = typeof el.className === 'string'
                            ? el.className.trim().split(' ')[0] : '';
                        if (r.right > 1922) bad.push({side: 'right', el: tag + (cls ? '.' + cls : ''), px: Math.round(r.right)});
                        if (r.bottom > 1082) bad.push({side: 'bottom', el: tag + (cls ? '.' + cls : ''), px: Math.round(r.bottom)});
                    });
                    return bad;
                }""",
                i,
            )
            status = "OK" if not result else f"OVERFLOW ({len(result)} elements)"
            print(f"  slide {i + 1:2d}: {status} -> {shot.name}")
            for entry in result[:4]:
                print(f"           {entry}")
            if result:
                overflows.append({"slide": i + 1, "issues": result})

        browser.close()

    print(f"\nScreenshots: {OUT}/")
    if overflows:
        (OUT / "overflow_report.json").write_text(json.dumps(overflows, indent=2))
        sys.exit(1)
    print("No overflow detected.")


if __name__ == "__main__":
    main()
