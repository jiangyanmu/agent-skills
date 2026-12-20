---
name: lecture-study-report
description: Turn lecture slides or course PDFs into a source-linked study report in Traditional Chinese, with concept diagrams, readable formulas, and standalone HTML plus print-ready PDF when requested or as the default pair. Use for reviewing PDF or PPTX slides or shared Drive course material, translating English lecture content, organizing concepts and formulas, or making a bilingual exam study guide.
---

# Lecture Study Report

Produce a study report readers can skim visually and then use for detailed review. Match the requested depth, language, and deliverable formats. Default to Traditional Chinese (Taiwan terminology), standalone HTML and an A4 PDF in a new folder beside the sources.

## Use from a remote link

When the user provides a remote repo or SKILL.md URL, read this file in place and resolve related paths relative to this file, on the same GitHub ref. Open the design guide, template, or exporter individually when needed. If execution requires a local file, retrieve only that script or asset for the current task. Do not clone, download an archive of, or install the repository when the user requests remote use. If the host cannot read a required remote file, name it and use a documented fallback where possible.

## Read and organize

1. Inventory the assigned files and check that you can read the actual material. For Drive materials, use the authorized connector. For local PDFs, preserve page boundaries. Inspect pages with diagrams, scant extracted text, or unusual formula layout by rendering or OCR as appropriate. For PPTX, preserve slide numbering and consider notes where relevant. Record any content gaps.
2. Build a source map before drafting. Track file plus actual PDF page, slide number, or deck plus printed slide label when numbering resets. Use only verified destinations. If only a Drive viewer URL is available, attach that URL and a visible page or original heading locator. Group related slides into chapters while covering the assigned concepts, expressions, assumptions, and examples.
3. For English materials, translate the explanation and keep the original English term at first use. When requested or helpful, excerpt short exact phrases from the supplied material; verify wording and attribution. Keep translated explanations and quotations visually distinct. Preserve the depth of a requested full translation and label any condensed treatment.
4. Start the HTML with a takeaway and a meaningful figure. Use the [report design reference](references/report-design.md) for figure choices, formula conventions, theme, and print rules. Use [the standalone template](assets/report.html) as a starting point, replacing all its synthetic content. Retain definitions, derivations and exceptions in the full notes and use the summary and figure index to guide scanning.
5. Export the same HTML using [the PDF helper](scripts/print_pdf.py) or an available browser PDF export. Test the chapter navigation, deep links to folded sections, search, theme toggle and any interactive figures. Inspect the rendered desktop, mobile and printed pages as available, and check coverage against the source map. Report specific unverified material or functions.

Use meaningful captions and real SVG paths or quantitative plots. Keep every fraction as vertically stacked numerator and denominator in native MathML or equivalent typesetting. Preserve the user's visual preferences, and apply the reference defaults where no preferences were provided. When an interactive figure carries information, include a meaningful default or final state and the key reasoning in the PDF.