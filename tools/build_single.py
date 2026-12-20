#!/usr/bin/env python3
"""Build PAPER/transcribed.pdf for a scan that already has one print page per
PDF page: PAPER/original.pdf with its text layer replaced by transcribed.md.

Tesseract finds the words; textlayer.py replaces its characters by the
transcription. Same requirements as build_pdf.py.

  python3 tools/build_single.py 1928-lipmann
"""
import os, re, subprocess, sys, tempfile
import pymupdf
from PIL import Image
import textlayer
from textlayer import plain

HERE = os.path.dirname(os.path.abspath(__file__))
DPI = 300

# printed text that the transcription leaves out: running heads, printer's marks
HEADS = {
    '1928-lipmann': lambda n: [
        'Abderhalden, Handbuch der biologischen Arbeitsmethoden. Abt. VI, Teil C/I. 37' if n == 553 else
        '564 Otto Lipmann: Eignungsprüfungen für Funker' if n == 564 else
        f'{n} Otto Lipmann' if n % 2 == 0 else f'Eignungsprüfungen für Funker {n}'],
}


def load(md, heads):
    """{page: (body, [floating pieces])} and the headings as [(level, title, page)]."""
    title = plain(md.split('\n', 1)[0])
    md = md[md.index('\n---\n') + 5:]
    md = re.sub(r'\\([.*])', r'\1', md).replace('&emsp;', ' ')
    md = re.sub(r'^(#+ .*?) (\[\[p\.\d+ \| pdf p\.\d+\]\])$', r'\2\n\1', md, flags=re.M)
    notes = {}

    def note(m):
        for line in m[0].splitlines()[1:]:
            notes.setdefault(m[1], []).append(plain(line))
        return ''
    md = re.sub(r'^> \*\*Fußnoten? \(S\. (\d+)\):\*\*\n(?:>.*\n?)*', note, md, flags=re.M)
    pieces = re.split(r'\[\[p\.(\d+) \| pdf p\.\d+\]\]', md)
    out, toc, prev = {}, [], ''
    for p, t in zip(pieces[1::2], pieces[2::2]):
        floats = heads(int(p))
        for m in re.finditer(r'^> \*\[(Fig\. \d+\.)\]\* Beschriftung: (.*?) — \*\[.*$', t, re.M):
            floats += [m[1]] + [plain(x) for x in m[2].split(' · ')]
        t = re.sub(r'^> \*\[Fig\..*$', '', t, flags=re.M)
        rows = re.findall(r'^\|(.*)\|$', t, re.M)
        if len(rows) > 6:
            floats.append(plain(' '.join(r for r in rows[2:])))
            floats += [plain(x) for x in rows[0].split('|')]
            t = re.sub(r'^\|.*\|$\n?', '', t, flags=re.M)
        toc += [(len(m[1]) - 1, plain(m[2]).rstrip('¹²³'), p) for m in re.finditer(r'^(##+) (.*)$', t, re.M)]
        body = plain(t)
        out[p] = ((prev + ' ' + body).strip(), floats + notes.get(p, []))
        prev = body.split()[-1]
    return title, out, toc


def main():
    paper = os.path.abspath(sys.argv[1])
    name = os.path.basename(paper)
    title, pages, toc = load(open(os.path.join(paper, 'transcribed.md')).read(), HEADS[name])
    src = pymupdf.open(os.path.join(paper, 'original.pdf'))
    assert len(src) == len(pages), (len(src), len(pages))
    doc = pymupdf.open()
    with tempfile.TemporaryDirectory() as work:
        for i, (p, entry) in enumerate(pages.items()):
            base = os.path.join(work, p)
            pix = src[i].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
            img = Image.frombytes('L', (pix.width, pix.height), pix.samples)
            img.point(lambda v: 255 if v > 127 else 0).convert('1').save(base + '.png', dpi=(DPI, DPI))
            subprocess.run(['tesseract', base + '.png', base, '--tessdata-dir', os.path.join(HERE, 'tessdata'),
                            '--dpi', str(DPI), '--psm', '3', '-l', 'deu', 'pdf', 'tsv'], check=True, capture_output=True)
            with pymupdf.open(base + '.pdf') as one:
                log = []
                new = textlayer.rewrite(one[0].read_contents().decode('latin1'), open(base + '.tsv').read(),
                                        p, entry, img, log, DPI)
                one.update_stream(one[0].get_contents()[0], new.encode('latin1'))
                for kind, text in log:
                    print(f'p. {p}: {kind}: {text}')
                doc.insert_pdf(one)
    first = list(pages)[0]
    doc.set_page_labels([{'startpage': 0, 'prefix': '', 'style': 'D', 'firstpagenum': int(first)}])
    pos = {p: i + 1 for i, p in enumerate(pages)}
    doc.set_toc([[lvl, t, pos[p]] for lvl, t, p in toc])
    m = re.match(r'(.*?) \(\d{4}\) — (.*)', title)
    doc.set_metadata({'title': m[2], 'author': m[1]})
    out = os.path.join(paper, 'transcribed.pdf')
    doc.save(out, deflate=True, garbage=4)
    print('wrote', out, len(doc), 'pages')


if __name__ == '__main__':
    main()
