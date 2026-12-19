---
name: contrast-ratio-checker-palette-fix
description: Check WCAG 2.x color contrast ratios for text on backgrounds, grade pairs against AA and AAA, audit a whole palette, and suggest the nearest adjusted text color that passes.
---

# Contrast Ratio Checker & Palette Fix

Check whether text is readable on its background before you ship a page,
an app screen, a slide, or a social graphic. This skill computes the
WCAG 2.x contrast ratio exactly, grades it against AA and AAA, checks a
whole palette of pairs at once, and suggests the nearest adjusted text
color that passes.

## When to use this skill

- Picking text and background colors for a website, app, or document
- Auditing an existing palette for accessibility problems
- Fixing a color pair that fails, without redesigning the palette
- Checking button, link, badge, and alert colors, not just body text
- Answering "is this gray text readable enough?" with a number

## How it works

Run the included script. It needs Python 3 and nothing else.

One pair:

    python3 scripts/contrast.py "#777777" "#FFFFFF" --fix

Output:

    #777777 on #FFFFFF  ratio 4.48:1
      AA normal text (needs 4.5:1): FAIL
      AA large text (needs 3.0:1): PASS
      AAA normal text (needs 7.0:1): FAIL
      AAA large text (needs 4.5:1): FAIL
    Nearest AA normal fix for text: #767676 (4.54:1)

A whole palette, one pair per line in a text file:

    python3 scripts/contrast.py --palette pairs.txt

Each pair is graded, failing pairs get a nearest AA fix, and the exit
code is 1 when any pair is below AA for normal text, so it can gate a
build script or a design checklist.

Colors can be written as `#RGB`, `#RRGGBB`, `rgb(r, g, b)`, or a common
CSS name such as `white`, `navy`, or `gray`.

## The thresholds

| Level | Normal text | Large text |
|-------|-------------|------------|
| AA    | 4.5:1       | 3:1        |
| AAA   | 7:1         | 4.5:1      |

Large text means at least 18pt, or 14pt bold. When in doubt, grade as
normal text. AA is the level most laws and policies ask for; AAA is
stricter and worth it for body text people read for a long time.

## Workflow

1. Collect the pairs that actually appear together: body text, headings,
   links, buttons, placeholder text, disabled states, badges, alerts.
2. Run the palette check and read every FAIL line.
3. For each failure, apply the suggested fix or pick your own color at
   least as far from the background, then re-run to confirm.
4. Check hover, focus, and dark-mode variants as separate pairs.
5. Look at the result on a real screen at arm's length. A passing ratio
   is the floor, not a guarantee of comfort.

## Example

Input palette:

    #1F2937 #FFFFFF
    #9CA3AF #FFFFFF
    #FFFFFF #2563EB
    #F59E0B #1F2937

Result: three pairs pass AA for normal text (14.68:1, 5.17:1, 6.83:1).
The light gray `#9CA3AF` on white is 2.54:1 and fails everything; the
nearest AA fix is `#727780` at 4.50:1.

## Honest limits

- The ratio follows the WCAG 2.x formula. It measures luminance
  difference only. It does not judge hue clashes, font weight, letter
  spacing, or how text sits on a photo or gradient. For text over an
  image, test against the lightest and darkest parts behind the words.
- Some backgrounds cannot reach AAA with any text color. Mid grays are
  the usual case. The script says so instead of inventing a fix; change
  the background or settle for AA.
- The suggested fix moves the text color toward black or white in small
  steps, keeping its hue direction. It is the nearest passing color by
  that path, not a design opinion. Check it still looks like your brand.
- Passing AA does not make a design accessible on its own. Focus states,
  target size, and not relying on color alone still matter.

## Troubleshooting

- "cannot parse color": use `#RRGGBB`, `#RGB`, `rgb(r, g, b)`, or one of
  the common names. Eight-digit hex with alpha is not supported; blend
  the color over its background first, then check the result.
- A pair passes for large text but fails for normal text: it is fine for
  headings and big buttons, not for paragraphs, captions, or labels.
- The fix looks too dark or too light: the background is close to the
  middle. Adjusting the background instead often keeps the palette
  closer to the original design.
- Palette file lines are skipped: comments need `# ` with a space, so a
  hex value at the start of a line is never mistaken for a comment.

## Access needed

Terminal access to run the included Python script, and read access to a
palette text file only when you point the script at one. No network
access, no account, and nothing is uploaded or modified.
