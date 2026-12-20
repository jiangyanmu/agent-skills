# Report design

## Reading order and content

- Use an uncluttered, paper-like title area. Put one conclusion and the primary explanatory diagram near the top. Organize the intermediate layer around chapter takeaways, concept/figure indexes, and examples. Provide full definitions, formulas, exceptions, derivations, and worked solutions in the main reading flow or in clearly labelled expandable notes.
- Make a searchable glossary for a bilingual or terminology-heavy course. Use Traditional Chinese first, with exact original terms, such as 「奠基（grounding）」, at first relevant mention. Set `lang="en"` on English passages. Use a short block quote for verbatim source excerpts and place the reference beside it. Cite a slide by its real location and use original wording only after checking the source.
- Give the reader a searchable hint when the title alone is insufficient. A chapter sidebar or mobile menu should reach actual section anchors. Jumping to a result inside folded notes should open those notes and focus the destination. Keep the source link and a human-readable locator together.

## Typography and color

- Default to the appearance of a restrained research report. Use a warm near-white paper (`#FAFAF8`), charcoal foreground (`#23262B`), dark gray notes and thin separators. Use a localized serif stack for headings and a clear CJK sans for body copy. Use a single muted accent, limited to what the reader is meant to notice. Respect requested palettes.
- Set a prose reading measure around 32–40 full-width Chinese characters and line-height around 1.65–1.8. Justify Chinese narrative paragraphs by default, using inter-character spacing and a naturally aligned last line. Let tables, labels, headings and formula displays use their own alignment.
- Use charcoal or neutral gray for dark surfaces and clear off-white type. The default dark treatment has **no blue**. Reserve warm ochre for the lower-half marker under essential conclusions. Use bold for defined terms and a small centered pictogram for an identifiable entity when it helps. A highlight should still be legible on its fill, including in dark mode. Use text, line styles, position or symbols alongside color.
- Keep decorative borders and labels subdued. Verify the relevant text/background pairs at 4.5:1 or better for regular text, and meaningful control and graphic boundaries at 3:1 where needed. Check small captions and SVG tick labels at mobile sizes. A PDF can preserve restrained highlights or use underline in grayscale.

## Figures and equations

Apply the figure-first approach described by [visual-explainer](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/SKILL.md) and its [Paper design reference](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/references/style-guide.md). This skill's template and exporter work independently. They do not depend on copying or running that project's kit.

| Reading task | Form |
| --- | --- |
| Compare magnitudes or values over time | A bar, line, scatter, or aligned small-multiple chart with units and comparable scales. |
| Explain a stock changing via flows | A waterfall, timeline, or a linked diagram that labels the additions and subtractions. |
| Explain an equilibrium change | Use a true coordinate diagram, show old and new lines with different strokes, and directly label the affected intersection or quantity. |
| Explain a hierarchy or definition by parts | Use a tree, nested sets, or a diagram with an arrow that indicates the actual relationship. |
| Compare several definitions or assumptions | Use an accessible table or concise text; put it in the figure index only if the geometry or encoding conveys information. |
| Explore a variable with an invariant | Use a slider or a stepped SVG when the interaction reveals the invariant. Give each state a short caption and keep a meaningful base view. |

- Diagram captions state the conclusion. Put values, units, and names by the relevant marks. SVG needs a viewBox and a title or labelled description. For figures based on an idea rather than observed values, identify it as a conceptual example. Bars start at zero unless the form explicitly encodes a range or delta.
- Set division as `<mfrac>` in native MathML or a real fraction in typeset math. Group the full numerator and denominator in `<mrow>` when needed. Audit the glossary, tables, captions, calculations, and questions too. In print, make sure the baseline and fraction height leave sufficient space.
- Use the right amount of prose for the course. For a first visual draft, one primary illustration and one to three short explanatory paragraphs is a reasonable starting point for a concept that benefits from a diagram. Avoid quotas. The area ratio varies with topic and device.

## Export and verification

- Keep HTML local and self-contained. Embed styles, SVG, and script. Use font fallbacks. Avoid reliance on CDN assets for essential content. Source links may point to the original document while the report itself works offline.
- Prefer direct local PDF page links such as `./source.pdf#page=12` only when page mapping is verified. Drive web previews may ignore fragments. Use an ordinary source link and a label such as “模態邏輯組 · Accessibility” when that is more reliable.
- Use `python scripts/print_pdf.py report.html --output report.pdf` from an appropriate path. The Chromium-based helper searches common browser installations and supports `--browser`. Use a browser print workflow if Chromium cannot run. Do not bypass the operating environment's permission limits.
- The starter's print stylesheet uses light backgrounds and A4 page numbers. Its before-print handler opens details and restores them after printing. Provide captions for static versions of interactive figures. Inspect for clipped labels or fractions, headings separated from their first paragraph, missing answer blocks, and blank or almost-empty pages. The PDF and HTML should use the same source data. Do not recreate the PDF from a stale draft.