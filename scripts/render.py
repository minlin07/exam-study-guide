#!/usr/bin/env python3
"""Render an authored HTML manuscript using the bundled textbook stylesheet."""
import argparse
from pathlib import Path
from weasyprint import HTML, CSS


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    src = a.input.resolve()
    out = a.output.resolve()
    if not src.is_file() or out.suffix.lower() != '.pdf':
        p.error('input must exist and output must end in .pdf')
    css = Path(__file__).resolve().parents[1] / 'assets' / 'textbook.css'
    out.parent.mkdir(parents=True, exist_ok=True)
    HTML(filename=str(src)).write_pdf(str(out), stylesheets=[CSS(filename=str(css))])
    print(out)

if __name__ == '__main__':
    main()
