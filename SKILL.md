---
name: exam-study-guide
description: Create or revise polished, source-grounded exam-prep PDF textbooks and workbooks from lecture handouts, slides, notes, recordings or transcripts. Use for 시험 대비 참고서, 기말·중간고사 교재, 개념 이해, 키워드·순서 암기, 예상 문제, and textbook layout or redesign requests.
---
# Exam Study Guide

Create one coherent, print-ready textbook, not a dataset or a slide dump. Prioritize intelligible explanations, source coverage, and consistently aligned pages. Follow the user's scope, language, requested output format, and explicit constraints. If the user asks for planning only, stop before creating files.

## Workflow

1. Inspect every supplied source. Inventory lecture handouts, filled-in answers, transcripts, exam notices and missing files. Determine confirmed versus assumed exam scope. Read the original sources, not merely an earlier summary. For scans, inspect rendered pages. Do not invent coverage or claim to have listened to audio if only text is available.
2. Read [references/editorial-workflow.md](references/editorial-workflow.md). Build a coverage ledger: source location, concept, exact exam term, lecture-only detail, uncertainty, destination section. Compare transcripts against handouts and restore substantive explanations, examples, distinctions and relationships. When transcription is unclear, identify uncertainty; research relevant facts only if authorized or requested, then label external supplementation separately. Never present research as a lecturer's exact words.
3. Reorganize by dependency, theme and chronology, not lecture number. Preserve source terminology and all exam-relevant material. Build a conceptual outline and explicitly distinguish causation, chronology, comparison and influence. Prefer clear explanations over arbitrary page-count targets.
4. Write Chapter 1 in continuous explanatory paragraphs: prerequisite → definition → why/how → evidence/example → consequence → bridge to next topic. Explain each unfamiliar term at first use; emphasize key exam terms inline using `<strong class="keyword">`. Add short question-led headings and meaningful diagrams only when they improve understanding. Review every paragraph before layout. Do not turn the chapter into bullet lists or keyword tables.
5. Write Chapter 2 as a compact retrieval aid: group keywords in learning order, add short definitions and differentiators, chronological/process sequences, and comparison tables. Make the order meaningful; overlapping periods must not be falsely linearized.
6. Write Chapter 3 as source-grounded practice: fill-in, short answer, ordering, comparison, and relationship questions. Use stable sequential question IDs and space to write. Include separate answer key and concise explanations, linked back to Chapter 1; verify all answers, accepted variants, and question numbering. Distinguish practice questions from real exam questions.
7. Read [references/design-system.md](references/design-system.md) before typesetting. Use the bundled A4 CSS and HTML example as the default reproducible layout. Copy `examples/sample.html` to a working manuscript, replace all demonstration content, and adapt without changing the visual grid arbitrarily. Use semantic HTML, named anchors, `class="chapter"`, `class="topic"`, and consistent styling. The sample is fictional, not course content. Use the renderer below, or equivalent PDF tools if unavailable.
8. Render, inspect, fix, and re-render. Read [references/quality-checklist.md](references/quality-checklist.md). Open the actual PDF pages, not only source text. Check all pages for clipping, overlaps, missing glyphs, headers, alignment, page breaks, table readability, answer space, TOC and bookmarks. Run automated preflight where possible. Verify the final file exists and report actual page count, source gaps and research limitations. Never claim completeness without auditing it.

## Output

- Default: one searchable A4 PDF: cover and TOC → 1. Concept understanding → 2. Keywords and sequences → 3. Practice questions → answers/explanations → sources.
- Use `python scripts/render.py manuscript.html output.pdf` from the skill directory, or invoke via an absolute path. `python scripts/check_pdf.py output.pdf` provides basic geometry and text checks; it does not replace visual inspection.
- Retain source mapping and editable manuscript in the working directory. Share them only when useful or requested. Do not publish course material, transcripts, personal information, or credentials without explicit authorization.
- If asked to revise an existing reference book, keep successful design choices, correct the underlying editorial issue, and compare the rendered old/new pages. No arbitrary shrinking to meet a page budget.
