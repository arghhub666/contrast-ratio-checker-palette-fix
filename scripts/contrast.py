#!/usr/bin/env python3
"""WCAG 2.x color contrast checker.

Computes the contrast ratio between a text color and a background color
using the WCAG relative luminance formula, grades it against AA and AAA
for normal and large text, checks a palette of pairs at once, and suggests
the nearest adjusted text color that passes a chosen level.

Colors may be given as #RGB, #RRGGBB, rgb(r, g, b), or a small set of
common CSS color names. Standard library only.

Examples:
    python3 contrast.py "#777777" "#ffffff"
    python3 contrast.py --fix "#999999" "#ffffff" --level AA
    python3 contrast.py --palette pairs.txt
Palette file: one pair per line, "text background" (comments start with #;
note a leading # on a hex value is fine, comments need "# " with a space).
"""
import argparse
import re
import sys

NAMES = {
    "black": (0, 0, 0), "white": (255, 255, 255), "red": (255, 0, 0),
    "green": (0, 128, 0), "blue": (0, 0, 255), "gray": (128, 128, 128),
    "grey": (128, 128, 128), "silver": (192, 192, 192),
    "maroon": (128, 0, 0), "navy": (0, 0, 128), "teal": (0, 128, 128),
    "orange": (255, 165, 0), "purple": (128, 0, 128),
    "yellow": (255, 255, 0), "pink": (255, 192, 203),
    "brown": (165, 42, 42), "gold": (255, 215, 0),
}


def parse_color(value):
    v = value.strip().lower()
    if v in NAMES:
        return NAMES[v]
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)", v)
    if m:
        rgb = tuple(int(x) for x in m.groups())
        if all(0 <= c <= 255 for c in rgb):
            return rgb
    raise ValueError(f"cannot parse color: {value!r} (use #RRGGBB, #RGB, rgb(r,g,b), or a common name)")


def to_hex(rgb):
    return "#%02X%02X%02X" % rgb


def _linear(channel):
    c = channel / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb):
    r, g, b = (_linear(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a, b):
    la, lb = relative_luminance(a), relative_luminance(b)
    lighter, darker = max(la, lb), min(la, lb)
    return (lighter + 0.05) / (darker + 0.05)


# (level, size) -> minimum ratio. Large text: 18pt+, or 14pt+ bold.
THRESHOLDS = {("AA", "normal"): 4.5, ("AA", "large"): 3.0,
              ("AAA", "normal"): 7.0, ("AAA", "large"): 4.5}


def grade(ratio):
    lines = []
    for level in ("AA", "AAA"):
        for size in ("normal", "large"):
            need = THRESHOLDS[(level, size)]
            lines.append((level, size, need, ratio >= need))
    return lines


def suggest_fix(text, bg, level="AA", size="normal"):
    """Nearest text color (same hue direction, lightness moved in small
    steps toward black or white) that reaches the required ratio."""
    need = THRESHOLDS[(level, size)]
    if contrast_ratio(text, bg) >= need:
        return text, contrast_ratio(text, bg)
    best = None
    for target in ((0, 0, 0), (255, 255, 255)):
        for step in range(1, 101):
            t = step / 100.0
            cand = tuple(round(c + (target[i] - c) * t) for i, c in enumerate(text))
            ratio = contrast_ratio(cand, bg)
            if ratio >= need:
                dist = sum(abs(cand[i] - text[i]) for i in range(3))
                if best is None or dist < best[0]:
                    best = (dist, cand, ratio)
                break
    if best is None:
        return None, None
    return best[1], best[2]


def report_pair(text, bg, label=""):
    ratio = contrast_ratio(text, bg)
    head = f"{label}: " if label else ""
    print(f"{head}{to_hex(text)} on {to_hex(bg)}  ratio {ratio:.2f}:1")
    for level, size, need, ok in grade(ratio):
        print(f"  {level} {size} text (needs {need}:1): {'PASS' if ok else 'FAIL'}")
    return ratio


def main(argv=None):
    p = argparse.ArgumentParser(description="WCAG 2.x color contrast checker")
    p.add_argument("colors", nargs="*", help="text color and background color")
    p.add_argument("--fix", action="store_true", help="suggest nearest passing text color")
    p.add_argument("--level", choices=["AA", "AAA"], default="AA")
    p.add_argument("--size", choices=["normal", "large"], default="normal")
    p.add_argument("--palette", metavar="FILE", help="file with one 'text background' pair per line")
    args = p.parse_args(argv)

    if args.palette:
        failures = 0
        with open(args.palette, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                line = line.strip()
                if not line or line.startswith("# "):
                    continue
                parts = line.split()
                if len(parts) != 2:
                    print(f"line {n}: expected two colors, got {line!r}")
                    failures += 1
                    continue
                try:
                    text, bg = parse_color(parts[0]), parse_color(parts[1])
                except ValueError as exc:
                    print(f"line {n}: {exc}")
                    failures += 1
                    continue
                ratio = report_pair(text, bg, label=f"line {n}")
                if ratio < THRESHOLDS[("AA", "normal")]:
                    failures += 1
                    fix, fr = suggest_fix(text, bg)
                    if fix:
                        print(f"  nearest AA fix for text: {to_hex(fix)} ({fr:.2f}:1)")
        print(f"\nPalette check done. Pairs below AA normal text: {failures}")
        return 1 if failures else 0

    if len(args.colors) != 2:
        p.error("give two colors (text background), or --palette FILE")
    try:
        text, bg = parse_color(args.colors[0]), parse_color(args.colors[1])
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 2
    ratio = report_pair(text, bg)
    if args.fix:
        fix, fr = suggest_fix(text, bg, args.level, args.size)
        if fix is None:
            print(f"No text color reaches {args.level} {args.size} on this background.")
        elif fix == text:
            print(f"Already passes {args.level} {args.size}; no change needed.")
        else:
            print(f"Nearest {args.level} {args.size} fix for text: {to_hex(fix)} ({fr:.2f}:1)")
    return 0 if ratio >= THRESHOLDS[("AA", "normal")] else 1


if __name__ == "__main__":
    sys.exit(main())
