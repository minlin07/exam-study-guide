#!/usr/bin/env python3
"""Basic A4 PDF geometry and text checks; visual inspection is still required."""
import argparse
import sys
import fitz


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pdf')
    a = p.parse_args()
    issues = []
    with fitz.open(a.pdf) as doc:
        for i, page in enumerate(doc, 1):
            r = page.rect
            if abs(r.width-595.28)>2 or abs(r.height-841.89)>2:
                issues.append(f'page {i}: not A4 portrait')
            if not page.get_text().strip():
                issues.append(f'page {i}: no extractable text')
            if '\ufffd' in page.get_text():
                issues.append(f'page {i}: replacement glyph')
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines', []):
                    for s in line['spans']:
                        x0,y0,x1,y1=s['bbox']
                        if x0 < 15 or y0 < 0 or x1 > r.width-15 or y1 > r.height:
                            issues.append(f'page {i}: text near/outside page edge: {s["text"][:40]}')
                        if s['size'] < 7.5 and s['text'].strip():
                            issues.append(f'page {i}: small text: {s["text"][:40]}')
        print(f'Pages: {len(doc)} | Bookmarks: {len(doc.get_toc())} | Warnings: {len(issues)}')
    for issue in issues:
        print(issue)
    if not issues:
        print('Basic checks passed. Inspect all rendered pages and verify content manually.')
    return bool(issues)

if __name__ == '__main__':
    sys.exit(main())
