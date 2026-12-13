# Quality gates · before delivery

## 1. Content
- [ ] Source inventory and coverage ledger checked against every available handout and transcript.
- [ ] Missing or unreadable material and assumed exam scope disclosed.
- [ ] Unique lecture explanations preserved, merged duplicates recorded, outside research labeled and cited.
- [ ] Paragraphs teach a beginner; every new term defined; transitions and diagrams explain genuine relationships.
- [ ] Exact test terms highlighted inline; Chapter 2 definitions and sequences agree with Chapter 1.
- [ ] Chapter 3 questions have unique sequential IDs, adequate writing space, and one matching answer entry each; answer order and factual claims verified.

## 2. Layout
- [ ] A4, consistent page margins, running header/footer, page numbers and topic accents.
- [ ] All headings, tables, notes, and diagram edges aligned to content grid; no accidental indentation.
- [ ] No orphaned headings, clipped glyphs, missing Korean fonts, overlapping lines, unintended blank pages, tiny text, or overflow.
- [ ] Table rows and questions stay together where feasible; repeated header when tables cross pages.
- [ ] TOC links and printed page numbers correspond; PDF bookmarks work; text can be selected and copied.
- [ ] Color and grayscale remain legible; key terms distinguishable by boldness; adequate answer space.

## 3. Render check
Run `python scripts/check_pdf.py output.pdf`. Render all pages to PNG (for example `pdftoppm -r 120 -png output.pdf preview/page`); inspect every page at readable scale. Check cover, dense concept pages, long tables, diagrams, practice pages, and answer key at full size. Compare representative pages with the previous edition on revisions. Fix then re-render. Automated geometry checks cannot detect all visual or semantic problems.

## 4. Delivery
Verify exact file path, page count, question count and final status. State assumptions and missing recordings or uncertain facts. Do not call an unverified file complete. Retain editable source and coverage ledger where possible; do not expose private sources in a public repo.
