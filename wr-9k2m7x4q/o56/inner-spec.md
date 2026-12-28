# Inner page template: build spec

References: module.html (QSBS), solution.html (Venture funds). Change layout only. Keep every page's copy, links, titles and meta as they are. Order below is top to bottom.

**Base.** Content width 1320px, side padding 5% (24px on phones, 72px max). Section padding 152px desktop, 84px phone. Inter; JetBrains Mono for large figures only. Body 18px, 17px on phones, never under 15px. Colors: navy #1A1F2E, blue #015AEB, pale #B4D0FD, tint #E6ECFE, light tint #F3F6FE, green #00A971, rules #CBD5E8, secondary text #39435A on light and #DCE4F3 on navy. Corners: 9px buttons, 14px screens, 22px panels. No outlined card grids, grid-line backgrounds, glows, shadows, browser frames or uppercase labels.

## 1. Hero (navy)
- Desktop: two columns, 62/38, 104px gap, bottoms aligned. Left: eyebrow (18px, 650, #B4D0FD, sentence case; Beta is a solid #7C3AED chip, 15px) over H1 (up to 78px, weight 700, line height 1, tracking -0.048em). Right: intro (21px) and the two buttons.
- A 2px line falls from the header down the middle of the gap, fading #5C9DFF to #B4D0FD, and meets a 3px lit edge on the screen. One white dot travels down it once on load (2.2s). No other hero motion.
- Below: the screen at full content width, up to 650px tall, cropped by the bottom of the hero. Top corners rounded.
- Phone: one column, H1 41px, buttons side by side, then an 80px piece of the line, centered, then the screen 430px tall, cropped to its useful part (skip the app sidebar).
- No screen (Fund Intelligence, Pricing, Company): same hero, line runs to the bottom edge, 72px bottom padding. Leave no empty frame.
- Trust: the SOC 2 report sits upright (no tilt) in the right column; intro and buttons move under the H1.

## 2. What comes in / What goes out (tint #E6ECFE)
- Only when the page has both. Two sentences with a drawing between, no cards. Label 18px, sentence 27px weight 650.
- Drawing: seven thin #7E9AC9 lines join one thick blue bar, which splits into three blue lines ending in green dots. Draws once on scroll, 1.6s.
- Phone: text, the same drawing turned vertical (150px), text.

## 3. The points
Never four equal boxes. Modules and portfolio record pages:
- **Point 1, white:** heading 64px left, sentence 22px right, bottoms aligned. If a close-up crop of the hero screen proves the point, show it below on a #F3F6FE panel. If not, text only.
- **The point the second screen proves, navy:** same heading layout, screen at full width, "Screens show demo data." under it at 16px.
- **Remaining points, white:** ruled rows. 2px navy rule on top, 1px rules between, heading 46px left, sentence 20px right. Any disclaimer follows at 16px.
- One screen or none: skip the navy section; its point becomes a row, and the gap between point 1 and the rows shrinks to 72px (56px phone) so it reads as one section.

Solutions pages, all four points as one ruled list:
- With a second screen: list takes 5 of 12 columns (heading 35px, text below). The screen takes the rest, on a tint panel that runs off the right edge of the window and matches the list's height.
- Without: list at full width, heading left, text right.
- Keep the links inside the sentences: blue, underlined.

Phone: headings 35px (points) and 28px (rows), text under heading, screens after text. Crop screens at a readable size; never shrink the whole screen to fit.

## 4. Related
White strip, 1px rule above and below. "Related" 18px, then links at 20px weight 650, blue, underlined, wrapping in a row. Phone: one link per line with rules between, each at least 44px tall.

## 5. Trust (one shared component, white)
- Heading 66px left, intro right.
- Left 62%: statement, then one 64px bar split 63 navy / 33 blue / 4 green. "The rest of the way" sits above the green end on a 3px green marker. Below: 63% and 96% in Mono, up to 80px. The bar fills once on scroll.
- Right 38%: tint panel, "Every number has a receipt." with the $4.2M receipt.
- Five facts as ruled rows, heading left, sentence right. No icons or badges. Then the link.
- Phone: everything stacks.
- Leave this section off the Trust page, as today.

## 6. Questions (only pages that have them; #F3F6FE)
Heading left, accordion right with rules and blue plus/minus, first answer open. After Trust. Pricing uses the same accordion, without Q.01 numbering.

## 7. Closing band (navy)
Short vertical line, centered heading up to 82px, intro, both buttons. Each page keeps its own closing copy. Flows into the footer with a 1px #39435A rule.

## Checks
- "Sign up / Log in" solid blue, "Schedule demo" outlined, always together.
- Reduced motion: everything shows finished, nothing moves.
- No sideways scroll at 1440, 1024, 768, 390, 320 (under 380px the header shows the g mark without the word).
