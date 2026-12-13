# Design system · A4 study textbook

Derived from the final reference-book iteration, generalized for any subject. The actual reference PDF used A4, a ~44 pt horizontal margin, NanumGothic, 11.2 pt body, navy headings, dark teal keywords and distinct topic accents. The defaults below intentionally preserve those traits while allowing flowing pagination rather than forcing every topic into a fixed page count.

## Grid and typography

| Element | Default |
|---|---|
| Page | A4 portrait, white |
| Content margins | 15.5 mm left/right, 20 mm top, 19 mm bottom |
| Top stripe | 4 mm navy, with thin rule below running header |
| Running header | 8.5 pt, title left, chapter right |
| Running footer | 8.5 pt, topic left, page number right |
| Typeface | NanumGothic; fallback Noto Sans CJK KR, Noto Sans, sans-serif |
| Body | 11.2 pt, line-height 1.60, left aligned |
| Book title | 36–38 pt bold, navy |
| Chapter/topic heading | 23 pt bold, navy |
| Subheading | 12.7 pt bold, topic accent |
| Study question | 12 pt bold, topic accent |
| Captions/source references | 8.5–9 pt muted, not below 8 pt |
| Keyword table | 10.1 pt, 30:70 key-to-explanation column ratio |
| Practice question | 10.4–11 pt; numbered gutter, answer space aligned |

Never distribute Korean glyphs evenly across the line (avoid forced justification). Use natural line breaks; prevent splitting headings from following paragraphs. Use font weight, not only color, to communicate importance. Prefer 6–9 pt vertical spacing between paragraphs/blocks; no random indent or mixed baselines. Use a single left grid line for headings, body, tables, diagrams and sources. Table cells have consistent padding; numeric or short answer fields align according to content. Long tables repeat their headers. Keep cards and questions intact where feasible, but split long prose naturally. Leave writing room; avoid unnecessary blank pages. Do not squash text to fill a fixed box.

## Palette

| Role | HEX |
|---|---|
| Navy (titles, stripe) | #173447 |
| Body | #20303B |
| Key term | #125866 |
| Brand teal | #087E86 |
| Muted | #5C6974 |
| Rule | #D4E0E4 |
| Pale teal background | #E7F2F3 |
| Topic accent 1 (ochre) | #A86D28 |
| Topic accent 2 (teal) | #087E86 |
| Topic accent 3 (blue) | #385A8D |
| Topic accent 4 (violet) | #785B88 |

Use at most one topic accent on a page. Keep body dark and key terms dark teal/bold. Topic colors are navigation, not difficulty. Never paint entire paragraphs in accent colors. Use a muted bordered note for lecture-only detail, an explicit `외부 자료 보완` label for researched material, and `불확실` for ambiguous transcript fragments. Labels must work in grayscale. Avoid gratuitous decorative icons, gradients and heavy shadows.

## Page archetypes

- Cover: prominent book title, subtitle, one short explanatory line, three numbered chapter labels, verified scope information; no fake institutional marks. TOC with real page numbers and links, and brief study guidance.
- Concept: topic breadcrumb → question-led title → optional labeled relation diagram → explanatory subsections → key terms embedded in prose → unobtrusive source line. A long topic may flow across pages; avoid resetting heading styles for continuation.
- Memory: topic title → 2-column table with keyword in bold and short explanation → distinct sequence strip/contrast table. Chronological arrows only if justified. For complex graphs, label arrows and wrap or stack nodes, never use tiny type.
- Practice: aligned number gutter; text and answer lines share a single start line. Longer written answers get more lines. Questions are separate from answers. Group by topic rather than arbitrary lecture number.
- Answer key: question ID + answer + explanation/reference; keep numbering identical. Final sources page separates handouts/transcripts from external verification.

## Template guidance

`assets/textbook.css` defines the page grid, typography, color tokens, tables, notes, flows, running margins and printable answer lines. `examples/sample.html` exercises the layout. CSS named-page rules give cover and TOC their own layout; automatic counters and internal link targets handle numbering. Use local images with appropriate rights if evidence needs a visual; captions and source labels are mandatory. Do not bundle font binaries. Install Korean fonts separately and verify actual rendering. PDF bookmarks derive from heading levels; check them after export.
