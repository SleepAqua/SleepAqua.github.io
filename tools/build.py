#!/usr/bin/env python3
"""Build index.html from tools/index.template.html.

The two chart figures are generated here rather than checked in as images, so the
numbers in them come straight from the tool output they describe. Everything the
script needs is in this file; it writes index.html next to the repo root.

    python3 tools/build.py

Chart data, from actual runs (see each project's README):
  mahjong-mc  --games 2000 --policies greedy,defensive,defensive,defensive --seed 7
  GapFiller   ./run.sh --rounds 20000 --workers 8 --optimal   (seed 0, 120,000 games)
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
INK = "#c9c5be"
DIM = "#8a867f"
GRID = "rgba(255,255,255,0.08)"
SAGE = "#8fb8a0"
CLAY = "#c98a5e"
MONO = "ui-monospace,monospace"


def mahjong():
    """Win rate and deal-in rate per seat, 2,000 games, seed 7."""
    rows = [
        ("0 greedy", 16.65, 14.40),
        ("1 defensive", 19.00, 13.75),
        ("2 defensive", 17.25, 14.10),
        ("3 defensive", 20.35, 12.90),
    ]
    W, LEFT, LABEL_W = 440, 78, 70
    TOP, ROW_H = 30, 27
    plot_w = W - LEFT - 42
    vmax = 22.0
    px = lambda v: v / vmax * plot_w
    body_h = ROW_H * len(rows)
    h = TOP + body_h + 20
    out = [f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="Win rate and deal-in rate by policy, 2,000 games">']
    ly = 6
    out.append(f'<rect x="{LEFT}" y="{ly}" width="7" height="7" rx="1.5" fill="{SAGE}"/>')
    out.append(f'<text x="{LEFT+11}" y="{ly+6}" fill="{DIM}" font-size="8" font-family="{MONO}">win %</text>')
    out.append(f'<rect x="{LEFT+58}" y="{ly}" width="7" height="7" rx="1.5" fill="{CLAY}"/>')
    out.append(f'<text x="{LEFT+69}" y="{ly+6}" fill="{DIM}" font-size="8" font-family="{MONO}">deal-in %</text>')
    for v in (0, 5, 10, 15, 20):
        x = LEFT + px(v)
        out.append(f'<line x1="{x:.1f}" y1="{TOP-8}" x2="{x:.1f}" y2="{TOP+body_h-8}" stroke="{GRID}"/>')
        out.append(f'<text x="{x:.1f}" y="{TOP+body_h+8}" fill="{DIM}" font-size="8.5" '
                   f'font-family="{MONO}" text-anchor="middle">{v}%</text>')
    for i, (name, win, deal) in enumerate(rows):
        y = TOP + i * ROW_H
        out.append(f'<text x="{LABEL_W}" y="{y+11}" fill="{INK}" font-size="9.5" '
                   f'font-family="{MONO}" text-anchor="end">{name}</text>')
        out.append(f'<rect x="{LEFT}" y="{y}" width="{px(win):.1f}" height="7" rx="1.5" fill="{SAGE}"/>')
        out.append(f'<text x="{LEFT+px(win)+5:.1f}" y="{y+6.5}" fill="{DIM}" font-size="8" '
                   f'font-family="{MONO}">{win:.2f}</text>')
        out.append(f'<rect x="{LEFT}" y="{y+10}" width="{px(deal):.1f}" height="7" rx="1.5" fill="{CLAY}"/>')
        out.append(f'<text x="{LEFT+px(deal)+5:.1f}" y="{y+16.5}" fill="{DIM}" font-size="8" '
                   f'font-family="{MONO}">{deal:.2f}</text>')
    out.append("</svg>")
    return "\n".join(out)


def gapfiller():
    """Mean score per strategy, 20,000 games each. Every s.e. is under half a point."""
    rows = [
        ("optimal", 253.94, 0.42),
        ("upper_plan", 157.40, 0.42),
        ("high_faces", 138.40, 0.29),
        ("heuristic", 131.21, 0.43),
        ("chase_yahtzee", 119.23, 0.28),
        ("random", 111.24, 0.20),
    ]
    W, LEFT, LABEL_W, TOP, ROW_H, RIGHT_PAD = 440, 100, 88, 16, 24, 96
    plot_w = W - LEFT - RIGHT_PAD
    vmin, vmax = 100.0, 260.0
    scale = plot_w / (vmax - vmin)
    px = lambda v: LEFT + (v - vmin) * scale
    body_h = ROW_H * len(rows)
    h = TOP + body_h + 20
    out = [f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="Mean Yahtzee score by strategy, 20,000 games each: optimal 253.94, upper_plan 157.40, high_faces 138.40, heuristic 131.21, chase_yahtzee 119.23, random 111.24">']
    for v in (100, 140, 180, 220, 260):
        x = px(v)
        out.append(f'<line x1="{x:.1f}" y1="{TOP-6}" x2="{x:.1f}" y2="{TOP+body_h-10}" stroke="{GRID}"/>')
        out.append(f'<text x="{x:.1f}" y="{TOP+body_h+8}" fill="{DIM}" font-size="8.5" '
                   f'font-family="{MONO}" text-anchor="middle">{v}</text>')
    for i, (name, mean, se) in enumerate(rows):
        y = TOP + i * ROW_H + 6
        x = px(mean)
        out.append(f'<text x="{LABEL_W}" y="{y+3}" fill="{INK}" font-size="9.5" '
                   f'font-family="{MONO}" text-anchor="end">{name}</text>')
        # The error bar is a length, so it scales without the axis offset.
        out.append(f'<line x1="{x-se*scale:.1f}" y1="{y}" x2="{x+se*scale:.1f}" y2="{y}" '
                   f'stroke="{CLAY}" stroke-width="3" opacity="0.55"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y}" r="3" fill="{SAGE}"/>')
        out.append(f'<text x="{W-2}" y="{y+3}" fill="{DIM}" font-size="8.5" '
                   f'font-family="{MONO}" text-anchor="end">{mean:.2f} ± {se:.2f}</text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    tpl = (ROOT / "tools" / "index.template.html").read_text()
    html = tpl.replace("{{SVG_MAHJONG}}", mahjong()).replace("{{SVG_GAPFILLER}}", gapfiller())
    if "{{" in html:
        raise SystemExit("unreplaced placeholder left in template")
    (ROOT / "index.html").write_text(html)
    print(f"wrote index.html ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
