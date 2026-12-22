# Report design

## Reading order and content

- Use the same layout as a practice book: one section per screen, each a `.view` with a `.sheet` whose navy band holds a tag, the location and the title. Open with the summary sheet. Put one conclusion and the primary explanatory diagram near the top. Organize the intermediate layer around chapter takeaways, concept/figure indexes, and examples. Provide full definitions, formulas, exceptions, derivations, and worked solutions in the main reading flow or in clearly labelled expandable notes.
- Make a searchable glossary for a bilingual or terminology-heavy course. Use Traditional Chinese first, with exact original terms, such as 「奠基（grounding）」, at first relevant mention. Set `lang="en"` on English passages. Use a short block quote for verbatim source excerpts and place the reference beside it. Cite a slide by its real location and use original wording only after checking the source.
- Give the reader a searchable hint when the title alone is insufficient. Keep the left chapter sidebar (a 目錄 button on narrow screens): collapsible chapters, short numbers such as 1.2, and the current section marked, with a short English subtitle for bilingual courses. Keep the 上一節／下一節 buttons and arrow keys. Every link must reach an actual section anchor. Jumping to a result inside folded notes should open those notes and focus the destination. Keep the source link and a human-readable locator together.

## Typography and color

- Default to a rigorous textbook look: a cool gray page (`#F1F3F6`), white sheets, a navy sidebar and title bands (`#1B2B42`, `#1F3A5F`), thin borders and 2px corners. Use one clear CJK sans family for headings and body, separated by size and weight. Avoid large radii, shadows, gradients, emoji and decorative icons. Respect requested palettes.
- Give each color one meaning and keep it throughout the report. Always pair it with a text label or position.

| Color | Meaning | Template class |
| --- | --- | --- |
| Blue | Questions, formulas, table headings, original lines in a figure | `.sheet`, `.formula`, `.ln` |
| Yellow | Essential conclusions and common mistakes | `mark`, `.trap` |
| Green | Answers and worked solutions | `.ans` |
| Red | The changed line, bar or value in a figure | `.new`, `.key-bar`, `text.key` |

- Make questions and answers impossible to confuse. Put each question in a `.sheet` with a 題目 tag. List sub-questions in `.subs`, each with its own green `.ans` frame that starts folded and shows an 答案 tag when open. Place optional hints side by side in `.hints`. For English questions, show the complete original first in bold, then the Chinese translation in regular gray.
- Keep the page frame still when moving between sections: give every section, including the summary and appendix, both a `.sheet` and a `.work` block, and leave the 上一節／下一節 bar fixed at the bottom of the screen. Only the content may change size. Keep the title, core explanation and formula in `.sheet`; a figure goes there or in a `.card` inside `.work`. Put definitions, derivations, common mistakes and answers in the `.work` block after it. On wide screens the sheet stays on the left while `.work` scrolls on the right; narrow screens stack them. Leave definitions needed for understanding open (`.fold open`).
- Set a prose reading measure around 32–40 full-width Chinese characters and line-height around 1.65–1.8. Justify Chinese narrative paragraphs by default, using inter-character spacing and a naturally aligned last line. Let tables, labels, headings and formula displays use their own alignment.
- Use neutral charcoal for dark surfaces, off-white type, and the lighter blue, yellow, green and red already defined in the template. The color meanings stay the same in both themes. The theme button names the mode it switches to. Use bold for defined terms.
- Keep decorative borders and labels subdued. Verify the relevant text/background pairs at 4.5:1 or better for regular text, and meaningful control and graphic boundaries at 3:1 where needed. Check small captions and SVG tick labels at mobile sizes. A PDF can preserve restrained highlights or use underline in grayscale.

## Figures and equations

Apply the figure-first approach described by [visual-explainer](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/SKILL.md) and its [Paper design reference](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/references/style-guide.md). This skill's template and exporter work independently. They do not depend on copying or running that project's kit.

| Reading task | Form |
| --- | --- |
| Compare magnitudes or values over time | A bar, line, scatter, or aligned small-multiple chart with units and comparable scales. |
| Explain a stock changing via flows | A waterfall, timeline, or a linked diagram that labels the additions and subtractions. |
| Explain an equilibrium change | Use a true coordinate diagram, show the old line as dashed blue and the new line as solid red, and directly label the affected intersection or quantity. |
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
- The starter prints every section, including those hidden on screen. Its print stylesheet uses light backgrounds and A4 page numbers. Its before-print handler opens details and restores them after printing. Provide captions for static versions of interactive figures. Inspect for clipped labels or fractions, headings separated from their first paragraph, missing answer blocks, and blank or almost-empty pages. The PDF and HTML should use the same source data. Do not recreate the PDF from a stale draft.