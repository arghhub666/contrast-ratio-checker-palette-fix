# WCAG contrast notes

## The formula

For each sRGB channel, divide by 255, then linearize:

- if the value is at most 0.03928, divide by 12.92
- otherwise, raise ((value + 0.055) / 1.055) to the power 2.4

Relative luminance L = 0.2126 R + 0.7152 G + 0.0722 B, using the
linearized channels. The contrast ratio is (L1 + 0.05) / (L2 + 0.05),
where L1 is the lighter color. The range runs from 1:1 (identical
colors) to 21:1 (black on white).

## Worked example, checked by hand

#777777 on #FFFFFF. Each channel is 0x77 = 119, so 119 / 255 = 0.4667.
Linearized: ((0.4667 + 0.055) / 1.055) ^ 2.4 = 0.1845. A gray has the
same value in all channels and the weights sum to 1, so L = 0.1845.
White has L = 1. Ratio = 1.05 / 0.2345 = 4.48:1. That fails AA for
normal text by a hair, which is why #767676 (4.54:1) is the classic
lightest gray that passes on white.

## Which level to aim for

- AA normal text, 4.5:1: the common legal and policy baseline.
- AAA normal text, 7:1: better for long reading, older audiences, and
  screens used outdoors or in bright rooms.
- Large text thresholds apply at 18pt and up, or 14pt bold and up.
  Roughly 24px, or 18.66px bold, in CSS pixels.

## Pairs people forget

- Placeholder text in form fields
- Disabled buttons and menu items
- Link color against both the page background and surrounding text
- Text on hover and focus states
- Badge and tag text on tinted backgrounds
- Chart labels on colored segments
- Dark mode versions of every pair above

## When no fix exists

Against a mid-tone background, even pure black and pure white may both
fall short of AAA. The script reports this plainly. Options: darken or
lighten the background, put the text on a solid panel, or accept AA for
that element and document the decision.
