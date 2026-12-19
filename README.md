# Contrast Ratio Checker & Palette Fix

[![CI](https://github.com/arghhub666/contrast-ratio-checker-palette-fix/actions/workflows/ci.yml/badge.svg)](https://github.com/arghhub666/contrast-ratio-checker-palette-fix/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Agensi](https://img.shields.io/badge/Agensi-free_skill-7c3aed)](https://agensi.io/skills/contrast-ratio-checker-palette-fix)

Free AI-agent skill: check text and background colors against WCAG AA and AAA, fix failing pairs with the nearest passing color, and audit a whole palette at once.

Get the skill on Agensi: https://agensi.io/skills/contrast-ratio-checker-palette-fix

## What it does

- Computes the exact WCAG 2.x contrast ratio for a color pair
- Grades AA and AAA for normal and large text
- Suggests the nearest adjusted text color that passes
- Checks a palette file of pairs in one run, with fixes for failures
- Accepts hex, rgb(), and common color names

Example: #777777 on white is 4.48:1 and fails AA for normal text. The nearest fix is #767676 at 4.54:1.

## Honest limits

The ratio measures luminance difference only, per WCAG 2.x. It does not judge hue clashes, font weight, or text over photos. Some mid-tone backgrounds cannot reach AAA with any text color, and the skill says so instead of inventing a fix.

## What's inside

This repository contains the complete free skill package:

- `SKILL.md`
- `scripts/contrast.py`
- `references/wcag-notes.md`
- `LICENSE` - MIT License
- `.github/workflows/ci.yml` - automated checks that run on every push

The same skill is also listed for free on Agensi: https://agensi.io/skills/contrast-ratio-checker-palette-fix

## License

[MIT](LICENSE). Copyright (c) 2026 ARGH.
