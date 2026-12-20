#!/usr/bin/env python3
"""Build 1936-koch/transcribed.pdf: one book page per PDF page, from original.pdf.

Ghostscript renders the scan at 300 dpi, one two-page spread per image. (Other
renderers differ by a pixel here and there, and the constants below are tuned to
Ghostscript's output.)

Each spread is cut at its real fold. Inner pages are then flattened (gutter
shadow and grey scanner edges removed), deskewed, and laid on a canvas of one
fixed size with the text block always in the same place. The title page and back
cover are kept as plain crops of the leaf. Tesseract writes the text layer (word
boxes and reading order); textlayer.py then replaces its characters by the
verified transcription in transcribed.md.

Needs ghostscript, tesseract, numpy, scipy, Pillow, pymupdf, and deu.traineddata from
https://github.com/tesseract-ocr/tessdata_best in tools/tessdata/ (with the
stock `configs/` dir and pdf.ttf beside it; not in git).

  python3 tools/build_pdf.py [--tessdata DIR] [--work DIR] [--no-ocr]
"""
import argparse, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, '..', '1936-koch')
OUT = os.path.join(PAPER, 'transcribed.pdf')
DPI = 220                 # gives a page about 154 x 218 mm
CW, CH = 1336, 1884       # canvas = one leaf, in scan pixels
HEAD_Y = 150              # top of the running head on the canvas

# Spread 37 sits on a white canvas and its fold is far from the image middle.
LEAF_BOX = {37: (559, 295, 3213, 2183)}
FOLD = {37: 1880 - 559}

PLAN = [('Title', 1, 'R'), ('ii', 2, 'L'), ('1', 2, 'R')]
PLAN += [(str(2 * (s - 2) + k), s, side) for s in range(3, 38)
         for k, side in ((0, 'L'), (1, 'R'))]
PLAN += [('Back cover', 1, 'L')]
RAW = {'Title', 'Back cover'}

# (level, title, label of the page it is on)
TOC = [
    (1, 'Titel', 'Title'),
    (1, 'Inhaltsverzeichnis', '1'),
    (1, 'A. Einleitung', '1'),
    (1, 'B. Allgemeine Betrachtungen zur Untersuchung der Funkertätigkeit', '3'),
    (2, 'I. Anwendungsgebiet des Funkwesens', '3'),
    (2, 'II. Das Morsezeichen', '5'),
    (2, 'III. Das Problem der Ganzheit und der Gestalt beim Morsezeichen', '5'),
    (1, 'C. Die Untersuchung der psychischen Erscheinungen beim Aufnehmen des Morsezeichens', '7'),
    (2, 'I. Die Versuchsanordnung', '9'),
    (2, 'II. Auswertung der Versuchsergebnisse', '9'),
    (3, 'Berechnung der Gebegeschwindigkeit', '10'),
    (2, 'III. Deutung der Ergebnisse', '13'),
    (3, 'a) Allgemeine Gesetzmäßigkeiten über die Beziehungen zwischen der Gestaltung des Morsezeichens und dem Gebetempo', '13'),
    (3, 'b) Individuelle Gestaltung einzelner Morsezeichen', '22'),
    (2, 'IV. Zusammenfassung der Ergebnisse und Schlußfolgerung', '26'),
    (1, 'D. Das psychologische Anlernverfahren', '27'),
    (2, 'I. Untersuchung und Kritik der bisherigen Ausbildungsverfahren', '27'),
    (3, 'Die analytische Methode', '27'),
    (3, 'Die Klangbildmethode', '30'),
    (2, 'II. Entwicklung eines neuen Anlernverfahrens', '34'),
    (3, 'a) Theoretische Grundlegung', '34'),
    (3, 'b) Praktische Gestaltung des Verfahrens', '39'),
    (4, '1. Allgemeiner Aufbau', '40'),
    (5, 'α) Klangbild und Rhythmus', '40'),
    (5, 'β) Verstärkung der Gestaltwirkung des Morsezeichens. Zweitonverfahren', '43'),
    (5, 'γ) Gebetempo im Anlernverfahren', '45'),
    (4, '2. Spezielle Fragen', '46'),
    (5, 'α) Verschiedene Schwierigkeiten beim Erlernen einzelner Buchstaben', '46'),
    (5, 'β) Unterscheidung ähnlicher Buchstaben', '48'),
    (5, 'γ) Das Üben von Gruppen von Buchstaben', '49'),
    (5, 'δ) Verteilung der Übung', '51'),
    (3, 'c) Praktische Ergebnisse der Anlernung', '52'),
    (1, 'E. Frage der Eignung', '59'),
    (1, 'F. Technik der Durchführung', '66'),
    (1, 'G. Zusammenfassung der Hauptergebnisse', '67'),
    (2, 'I. Das Aufnehmen des akustischen Morsezeichens', '67'),
    (2, 'II. Das psychologische Anlernverfahren', '68'),
    (2, 'III. Eignungsuntersuchung für Funker', '69'),
    (1, 'Schrifttum', '70'),
    (1, 'Lebenslauf', '71'),
]


def render(work):
    subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-sDEVICE=pnggray', '-r300',
                    '-sOutputFile=' + os.path.join(work, 'spread%02d.png'),
                    os.path.join(PAPER, 'original.pdf')], check=True)


def load(work, spread):
    im = Image.open(os.path.join(work, f'spread{spread:02d}.png')).convert('L')
    if spread in LEAF_BOX:
        im = im.crop(LEAF_BOX[spread])
    return np.asarray(im)


def find_fold(a, spread):
    """Darkest column inside the ink-free gap nearest the middle."""
    if spread in FOLD:
        return FOLD[spread]
    W = a.shape[1]
    ink = ndi.uniform_filter1d((a < 110).mean(0), 5) > 0.004
    lab, n = ndi.label(~ink)
    runs = [(s[0].start, s[0].stop) for s in ndi.find_objects(lab)]
    runs = [r for r in runs if r[1] - r[0] > 40 and r[1] > W * .44 and r[0] < W * .56]
    x0, x1 = max(runs, key=lambda r: r[1] - r[0])
    x0, x1 = max(x0, int(W * .46)), min(x1, int(W * .54))
    return x0 + int(ndi.gaussian_filter1d(np.median(a[:, x0:x1], 0), 2).argmin())


def flatten(a):
    """Divide by the paper brightness, so that paper is white everywhere. The
    exponent darkens thin grey strokes, which the source stores at low contrast."""
    f = a.astype(np.float32)
    bg = ndi.grey_closing(ndi.median_filter(f, 3), 45)
    bg = np.maximum(ndi.gaussian_filter(bg, 12), 60)
    r = f / bg
    return np.clip((r - .12) / (.955 - .12), 0, 1) ** 1.7 * 255


def drop_edge_dirt(g):
    """Whiten dark shapes that touch the border of the leaf (scanner edge)."""
    lab, n = ndi.label(g < 200, np.ones((3, 3)))
    edge = np.unique(np.concatenate([lab[:6].ravel(), lab[-6:].ravel(),
                                     lab[:, :6].ravel(), lab[:, -6:].ravel()]))
    mask = np.isin(lab, edge[edge > 0])
    g = g.copy()
    g[ndi.binary_dilation(mask, iterations=3)] = 255
    return g


def skew(g):
    """Angle that makes the line profile sharpest (shears ink coordinates, as
    rotating the image would blur it and favour 0)."""
    y, x = np.nonzero(g[60:-60, 60:-60] < 140)
    def score(t):
        p = np.bincount((y - np.tan(np.radians(t)) * (x - 600) + 100).round().astype(int))
        p = p.astype(float)
        return ((p[2:] - p[:-2]) ** 2).sum()
    best = max(np.arange(-1.5, 1.51, .1), key=score)
    return max(np.arange(best - .1, best + .11, .02), key=score)


def text_box(g):
    """Bounding box of the printed area, ignoring specks."""
    ink = g < 140
    lab, n = ndi.label(ink, np.ones((3, 3)))
    size = np.bincount(lab.ravel())
    ink &= (size > 25)[lab]
    blobs = ndi.binary_closing(np.pad(ink, 40), np.ones((1, 41)))[40:-40, 40:-40]
    lab, n = ndi.label(ndi.binary_dilation(blobs, np.ones((9, 1))))
    keep = [s for s in ndi.find_objects(lab)
            if s[1].stop - s[1].start > 90 and s[0].stop - s[0].start > 12]
    return (min(s[1].start for s in keep), min(s[0].start for s in keep),
            max(s[1].stop for s in keep), max(s[0].stop for s in keep))


def make_page(work, label, spread, side):
    a = load(work, spread)
    x = find_fold(a, spread)
    a = a[:, :x] if side == 'L' else a[:, x + 1:]
    if label in RAW:
        return Image.fromarray(a).resize((CW, CH), Image.LANCZOS), None
    g = drop_edge_dirt(flatten(a))
    t = skew(g)
    g = np.clip(ndi.rotate(g, t, reshape=False, order=3, cval=255), 0, 255)
    x0, y0, x1, y1 = text_box(g)
    has_head = label not in ('ii', '1', '71')
    if has_head and x1 - x0 < 940:      # p. 16: page number far from the head
        x0, x1 = (x1 - 960, x1) if side == 'L' else (x0, x0 + 960)
    # scanner lines and page edges in the margins; keep all print (+ 45 px)
    if label == 'ii':
        x0, x1 = 160, 1150      # includes the stamp showing through
    g[:, :max(0, x0 - 45)] = 255
    g[:, x1 + 45:] = 255
    g[:max(0, y0 - 45)] = 255
    dx = (CW - (x1 - x0)) // 2 - x0
    dy = HEAD_Y - y0 if has_head else 0
    page = np.full((CH, CW), 255, np.uint8)
    h, w = g.shape
    sy, sx = max(0, -dy), max(0, -dx)
    ty, tx = max(0, dy), max(0, dx)
    hh, ww = min(h - sy, CH - ty), min(w - sx, CW - tx)
    page[ty:ty + hh, tx:tx + ww] = g[sy:sy + hh, sx:sx + ww].round()
    page = np.where(page > 240, 255, page // 16 * 17)  # 16 greys
    return Image.fromarray(page.astype(np.uint8)), (round(float(t), 2), x, (x0, y0, x1, y1), (dx, dy))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tessdata', default=os.path.join(HERE, 'tessdata'))
    ap.add_argument('--work', help='keep the intermediate files in this directory')
    ap.add_argument('--no-ocr', action='store_true')
    o = ap.parse_args()
    if o.work:
        os.makedirs(o.work, exist_ok=True)
        return build(o)
    with tempfile.TemporaryDirectory() as o.work:
        build(o)


def build(o):
    render(o.work)
    env = dict(os.environ, OMP_THREAD_LIMIT='1')

    def job(item):
        i, (label, spread, side) = item
        im, info = make_page(o.work, label, spread, side)
        base = os.path.join(o.work, f'p{i:02d}')
        im.save(base + '.png', dpi=(DPI, DPI))
        if not o.no_ocr:
            subprocess.run(['tesseract', base + '.png', base, '--tessdata-dir', o.tessdata,
                            '--dpi', str(DPI), '--psm', '3', '-l', 'deu', 'pdf', 'txt', 'tsv'],
                           check=True, capture_output=True, env=env)
        return i, label, info

    with ThreadPoolExecutor(16) as ex:
        for i, label, info in ex.map(job, enumerate(PLAN)):
            print(i, label, info, flush=True)
    if o.no_ocr:
        return

    import pymupdf
    import textlayer
    verified = textlayer.load_transcription()
    doc = pymupdf.open()
    for i, (label, _, _) in enumerate(PLAN):
        base = os.path.join(o.work, f'p{i:02d}')
        with pymupdf.open(base + '.pdf') as src:
            if label in verified:
                log = []
                page = src[0]
                with open(base + '.tsv') as tsv, Image.open(base + '.png') as img:
                    new = textlayer.rewrite(page.read_contents().decode('latin1'), tsv.read(),
                                            label, verified[label], img, log, DPI)
                src.update_stream(page.get_contents()[0], new.encode('latin1'))
                for kind, text in log:
                    print(f'p. {label}: {kind}: {text}')
            doc.insert_pdf(src)
    doc.set_page_labels([
        {'startpage': 0, 'prefix': 'Title', 'style': ''},
        {'startpage': 1, 'prefix': '', 'style': 'r', 'firstpagenum': 2},
        {'startpage': 2, 'prefix': '', 'style': 'D', 'firstpagenum': 1},
        {'startpage': len(PLAN) - 1, 'prefix': 'Back cover', 'style': ''},
    ])
    pos = {label: i + 1 for i, (label, _, _) in enumerate(PLAN)}
    doc.set_toc([[lvl, title, pos[p]] for lvl, title, p in TOC])
    doc.set_metadata({
        'title': 'Arbeitspsychologische Untersuchung der Tätigkeit bei der Aufnahme von Morsezeichen',
        'author': 'Ludwig Koch',
        'subject': 'Dissertation, Technische Hochschule Braunschweig, 1936'})
    doc.save(OUT, deflate=True, garbage=4)
    print('wrote', os.path.normpath(OUT), len(doc), 'pages')


if __name__ == '__main__':
    main()
