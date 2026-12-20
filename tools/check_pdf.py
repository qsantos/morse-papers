#!/usr/bin/env python3
"""Share of the transcription's words that PAPER/transcribed.pdf has as
selectable text on the right page, and the words that are missing.

  python3 tools/check_pdf.py 1928-lipmann
"""
import os, sys
import pymupdf
import build_single as b

paper = os.path.abspath(sys.argv[1])
_, pages, _ = b.load(open(os.path.join(paper, 'transcribed.md')).read(), b.PAPERS[os.path.basename(paper)][1])
for name in 'original.pdf', 'transcribed.pdf':
    total, lost = 0, []
    for page, (p, entry) in zip(pymupdf.open(os.path.join(paper, name)), pages.items()):
        total += len(b.words(' '.join([entry[0]] + entry[2])))
        lost += [f'p. {p}: {w}' for w in b.missing(entry, page.get_text())]
    print(f'{name}: {100 - 100 * len(lost) / total:.1f} % of {total} words')
print('\n'.join(lost))
