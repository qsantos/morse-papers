#!/usr/bin/env python3
"""Build PAPER/transcribed.pdf for a scan that already has one print page per
PDF page: PAPER/original.pdf with its text layer replaced by transcribed.md.

Tesseract finds the words; textlayer.py replaces its characters by the
transcription. Same requirements as build_pdf.py.

  python3 tools/build_single.py 1928-lipmann
"""
import os, re, subprocess, sys, tempfile
from collections import Counter
import numpy as np
import pymupdf
from PIL import Image
from scipy import ndimage as ndi
import textlayer
from textlayer import plain

HERE = os.path.dirname(os.path.abspath(__file__))
DPI = 300

# paper: language, and the printed text that the transcription leaves out: running
# heads of left and right pages, and whatever stands instead on the first page or
# on a page given by number ("%d" = page number)
PAPERS = {
    '1910-swift': ('eng', {
        'left': '%d EDGAR JAMES SWIFT.', 'right': 'LEARNING TO TELEGRAPH. %d',
        'first': ['Vol. VII. No. 5.', 'May 15, 1910.', 'THE', 'PSYCHOLOGICAL BULLETIN', '149']}),
    '1918-thurstone': ('eng', {
        'left': '%d L. L. THURSTONE', 'right': 'VARIABILITY IN LEARNING %d', 'first': ['210']}),
    '1897-bryan': ('eng', {
        'left': '%d WILLIAM L. BRYAN AND NOBLE HARTER.', 'right': 'STUDIES IN THE TELEGRAPHIC LANGUAGE. %d',
        'first': ['27'], 48: ['48 WILLIAM L. BRYAN AND NOBLE HARTER,'], 'sideways': {'40': 90, '41': 90}}),
    '1899-bryan': ('eng', {
        'left': '%d WILLIAM L. BRYAN AND NOBLE HARTER.', 'right': 'THE TELEGRAPHIC LANGUAGE. %d',
        'first': ['VOL. VI. No. 4. JULY, 1899.', 'THE PSYCHOLOGICAL REVIEW.', '345']}),
    '1919-thurstone': ('eng', {
        'left': '%d THURSTONE', 'right': 'MENTAL TESTS FOR PROSPECTIVE TELEGRAPHERS %d', 'first': ['110']}),
    '1919-thurstone-2': ('eng', {
        'left': '%d TWENTY-SEVENTH ANNUAL MEETING OF THE', 'right': 'AMERICAN PSYCHOLOGICAL ASSOCIATION %d',
        'first': ['58 TWENTY-SEVENTH ANNUAL MEETING OF THE']}),
    '1930-lahy': ('fra', {'first': [], **{
        110: ['110 REVUE DE LA SCIENCE DU TRAVAIL'], 400: ['400'], 24: ['24'],
        **{p: ['LAHY. — VALEUR PROFESSIONNELLE ET PSYCHOTECHNIQUE %d' % p] for p in range(401, 410, 2)},
        **{p: ['%d REVUE DE LA SCIENCE DU TRAVAIL' % p] for p in range(402, 411, 2)},
        **{p: ["LA VALIDITÉ DES TESTS EXPRIMÉE EN « POURCENT » D'ÉCHECS %d" % p] for p in range(25, 32, 2)},
        **{p: ['%d LE TRAVAIL HUMAIN' % p] for p in range(26, 31, 2)}}}),
    '1938-sk': ('fra', {
        'left': '%d LE TRAVAIL HUMAIN', 'right': 'ANALYSES BIBLIOGRAPHIQUES %d', 'first': ['366 LE TRAVAIL HUMAIN']}),
    '1947-morsh-i': ('eng', {
        'left': '%d JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 1, No. 1', 'right': '1947] INTERNATIONAL MORSE CODE %d', 'first': ['34 JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 1, No. 1']}),
    '1947-morsh-ii': ('eng', {
        'left': '%d JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 1, No. 2', 'right': '1947] STUDIES IN INTERNATIONAL MORSE CODE %d', 'first': ['67']}),
    '1947-morsh-iii': ('eng', {
        'left': '%d JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 1, No. 3', 'right': '1947] STUDIES IN INTERNATIONAL MORSE CODE %d', 'first': ['141']}),
    '1947-morsh-iv': ('eng', {
        'left': '%d JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 1, No. 4', 'right': '1947] "CODENT"—SIGNAL TRAINING SELECTION TEST %d', 'first': ['205']}),
    '1948-morsh-vi': ('eng', {
        'left': '%d JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 2, No. 2', 'right': '1948] STUDIES IN INTERNATIONAL MORSE CODE %d', 'first': ['62']}),
    '1919-lipmann': ('deu', {
        'left': '%d Otto Lipmann.', 'right': 'Die psychische Eignung der Funkentelegraphisten. %d',
        'first': ['301', 'Zeitschrift für angewandte Psychologie. XV. 20'],
        **{n: [f'Die psychische Eignung der Funkentelegraphisten. {n}', mark] for n, mark in (
            (303, '20*'), (317, 'Zeitschrift für angewandte Psychologie. XV. 21'), (319, '21*'),
            (333, 'Zeitschrift für angewandte Psychologie. XV. 22'), (335, '22*'))}}),
    '1923-klutke': ('deu', {
        'left': '%d Klutke, Psychotechnische Eignungsprüfung für Funker',
        'right': 'Klutke, Psychotechnische Eignungsprüfung für Funker %d',
        'first': ['PRAKTISCHE PSYCHOLOGIE', '4. JAHRG. JULI 1923 10. HEFT', 'P. P. IV, 10 20']}),
    '1928-lipmann': ('deu', {
        'left': '%d Otto Lipmann',
        'right': 'Eignungsprüfungen für Funker %d',
        'first': ['Abderhalden, Handbuch der biologischen Arbeitsmethoden. Abt. VI, Teil C/I. 37'],
        564: ['564 Otto Lipmann: Eignungsprüfungen für Funker']}),
    '1936-awaji': ('jpn', {
        'left': '%d 航 空 研 究 所 彙 報',
        'right': 'モールス符號受信作業の勞働心理學的研究，並びに無線電信手訓練の新方法 %d',
        'first': ['578 航 空 研 究 所 彙 報', 'This document is provided by JAXA.']}),
    '1942-peak': ('eng', {
        'right': 'AMERICAN PSYCHOLOGICAL ASSOCIATION %d', 'first': []}),
    '1943-taylor': ('eng', {
        'left': '%d DONALD W. TAYLOR', 'right': 'LEARNING TELEGRAPHIC CODE %d',
        'first': ['Vol. 40, No. 7 July, 1943', 'Psychological Bulletin', '461', 'Social Science Library']}),
    '1943-keller': ('eng', {
        'left': '%d Fred S. Keller', 'right': 'Studies in International Morse Code %d', 'first': ['407']}),
    '1931-biegel': ('deu', {
        'left': '%d Biegel: Eine Eignungsprüfung für Funkentelegraphisten Psychotechn. Zeitschrift',
        'right': 'Jahrg. 6, Heft 2 Biegel: Eine Eignungsprüfung für Funkentelegraphisten %d',
        'first': ['Jahrg. 6, Heft 2 Biegel: Eine Eignungsprüfung für Funkentelegraphisten 41'],
        45: ['Jahrg. 6, Heft 2 Bolt: Das Prüfen und Anlernen von Hollerith-Locherinnen 45']}),
    '1932-biegel': ('deu', {
        'left': '%d Biegel: Das Anlernen der Höraufnahme durch Funkentelegraphisten Psychotechn. Zeitschrift',
        'right': 'Jahrg. 7, Nr. 5 Biegel: Das Anlernen der Höraufnahme durch Funkentelegraphisten %d',
        'first': ['Jahrg. 7, Nr. 5 Biegel: Das Anlernen der Höraufnahme durch Funkentelegraphisten 147'],
        148: ['148 Biegel: Das Anlernen der Höraufnahme durch Funkentelegraphisten Psychotechn. Zeitschrift',
              # the table as printed, with ditto marks
              'B. Beim normalen Intervall 1 ist die Zeitspanne zwischen den Zeichen 0,14 s ' + ' '.join(
                  f'» » {n} » » Zeitspanne zwischen den Zeichen {s} s'
                  for n, s in ((2, '0,33'), (3, '0,52'), (4, '0,71'), (5, '0,90'), (6, '1,09'))),
              'Intervall 6 Zeichen 0,34 Intervall 1,09 Anzahl Zeichen 42 » 5 » 0,34 » 0,90 » » 48 '
              '» 4 » 0,34 » 0,71 » » 57 » 3 » 0,34 » 0,52 » » 70 » 2 » 0,34 » 0,33 » » 90 '
              '» 1 (normal) Zeichen 0,34 Intervall 0,14 Anzahl Zeichen 125',
              'Verzögerung 4 mal Zeichen 1,36 Intervall 0,56 Anzahl Zeichen 31¼ '
              'Verzögerung 3 mal Zeichen 1,02 Intervall 0,42 Anzahl Zeichen 41⅔ '
              'Verzögerung 2 mal Zeichen 0,68 Intervall 0,28 Anzahl Zeichen 62½ '
              'Verzögerung 4/3 mal Zeichen 0,45 Intervall 0,19 Anzahl Zeichen 93¾ '
              'Verzögerung keine Zeichen 0,34 Intervall 0,14 Anzahl Zeichen 125'],
        151: ['Jahrg. 7, Nr. 5 Bücherschau 151']}),
    '1935-biegel': ('fra', {'left': '%d', 'right': '%d', 'first': ['220']}),
    '1948-morsh': ('eng', {
        'left': '%d JOSEPH E. MORSH, A. F. B. STANNARD AND C. R. GRAHAM [Vol. 2, No. 1',
        'right': '1948] STUDIES IN INTERNATIONAL MORSE CODE %d', 'first': ['42']}),
    '1943-reed': ('eng', {
        'left': '%d HOMER B. REED AND HARVEY A. ZINSZER', 'right': 'THE OCCURRENCE OF PLATEAUS IN TELEGRAPHY %d',
        'first': ['130']}),
    '1962-helme': ('eng', {'first': [], 'sideways': {'3': 90}, **{p: ['- %d -' % p] for p in range(2, 21)}}),
    '1980-mew': ('eng', {'first': [], 'sideways': {'17': 90, '40': 90},
                         'acknowledgments': ['TAEG Report No. 90'], 1: ['TAEG Report No. 90'],
                         'distribution list': ['TAEG Report No. 90'],
                         'DD 1473': ['SECURITY CLASSIFICATION OF THIS PAGE (When Data Entered)', 'Unclassified'],
                         'DD 1473, reverse': ['SECURITY CLASSIFICATION OF THIS PAGE (When Data Entered)', 'Unclassified'],
                         **{p: ['TAEG Report No. 90', str(p)] for p in range(2, 61)},
                         **{p: ['TAEG Report No. 90', p] for p in ('5/6', '33/34', '41/42', '51/52', '57/58')}}),
    # paragraph numbers in the running heads, by page
    '1943-tm-11-459': ('eng', {'first': [], 'sideways': {str(p): 90 for p in (*range(42, 50), 57, 59)}, 1: ['1'], **{
        p: ['SIGNAL CORPS' if p % 2 == 0 else 'LEARNING INTERNATIONAL MORSE CHARACTERS', *([r] if r else []), str(p),
            *(['525112°—43——%d' % (p // 8 + 1)] if p % 8 == 1 and p > 1 else [])]
        for p, r in [(p, {
        2: '2-3', 3: '3-8', 4: '8-10', 5: '10-12', 6: '12', 7: '12-13', 8: '14', 9: '15-16', 10: '16', 11:
        '17-18', 12: '18', 13: '18', 14: '18-19', 15: '19-20', 16: '20-22', 17: '22-23', 18: '23-24', 19:
        '25', 20: '25', 21: '25-26', 22: '26-27', 23: '27-28', 24: '28', 25: '28', 26: '29', 27: '29', 28:
        '29', 29: '29', 30: '29', 31: '29', 32: '29', 33: '29', 34: '29', 35: '29', 36: '29', 37: '29', 38: '29', 39:
        '29', 40: '29', 41: '29', 42: '30', 43: '30-31', 44: '31', 45: '31', 46: '31-32', 47: '32', 48:
        '32', 49: '32'
        }.get(p)) for p in range(2, 75)]}}),
    '1992-mullins': ('eng', {'first': [], 'sideways': {str(p): 90 for p in range(33, 46)}, **{p: [str(p)] for p in [
        'i', 'ii', 'iii', 'v', 'vi', 'vii', 'viii', 'ix', *range(1, 46)]}}),
    '1993-kern': ('eng', {'first': [], 'sideways': {str(p): 90 for p in (*range(26, 34), *range(35, 43))}, **{
        p: [str(p)] for p in ['i', 'iii', *'v vi vii viii ix x xi xii xiii xiv'.split(), *range(1, 49),
                              'A-1', 'A-2', 'A-3', 'A-4', 'B-1', 'C-1', 'C-2', 'C-3', 'C-4']}}),
    '1993-fisher': ('eng', {'first': [], **{p: [str(p)] for p in [
        'i', 'iii', 'v', 'vii', 'viii', 'ix', *range(1, 45), 'A-1', 'A-2', 'A-3',
        *('B-%d' % n for n in range(1, 11)), *('C-%d' % n for n in range(1, 46))]}}),
    '1983-rankin': ('eng', {'first': [], 1: ['Technical Memorandum 83-6'],
                            'distribution list': ['Technical Memorandum 83-6'],
                            **{p: ['Technical Memorandum 83-6', str(p)] for p in range(3, 14)}}),
    '1990-knapp-performance': ('eng', {'first': [], **{p: [str(p)] for p in [
        'i', 'iii', 'v', 'vii', 'ix', 'x', 'xi', 'xii', *range(1, 50), 51, 52, 53, 'A-1', 'A-2', 'A-3', 'B-1', 'B-2',
        *('C-%d' % n for n in range(1, 16)), 'D-1', 'D-2', 'E-1', 'E-2']}}),
    '1990-knapp-time': ('eng', {'first': [], 'sideways': {k: 90 for k in ('2', '4', '9', '10', '15', '16', 'A-2')},
                                **{p: [str(p)] for p in ['i', 'iii', 'iv', *range(1, 20), 'A-1', 'A-2', 'A-3', 'A-4']}}),
    '1990-westerman': ('eng', {'first': [], **{p: [str(p)] for p in (
        'i', 'iii', 'v', 1, 2, 3, 4, 5, 7, 'A-1', 'A-2', 'B-1', 'C-1')}}),
    '1943-seward': ('eng', {
        'left': '%d JOHN P. SEWARD', 'right': 'EXPERIMENTAL COMPARISON OF CODE-LEARNING METHODS %d', 'first': ['115']}),
    '1943-spragg': ('eng', {
        'left': '%d S. D. S. SPRAGG', 'right': 'MORSE CODE ALPHABET CHARACTERS %d', 'first': ['108']}),
    '1943-keller-taubman': ('eng', {
        'left': '%d Fred S. Keller and Robert E. Taubman',
        'right': 'Studies in International Morse Code. 2 %d', 'first': ['504']}),
    '1944-keller-schoenfeld': ('eng', {
        'left': '%d F. S. Keller and W. N. Schoenfeld',
        'right': 'Studies in International Morse Code %d', 'first': ['254']}),
    '1945-keller': ('eng', {
        'left': '%d Fred S. Keller', 'right': 'Studies in International Morse Code: 4 %d', 'first': ['161']}),
    '1946-keller-christo': ('eng', {
        'left': '%d F. S. Keller, I. J. Christo, and W. N. Schoenfeld',
        'right': 'Studies in International Morse Code %d', 'first': ['265']}),
    '1949-vader': ('nld', {'left': '%d', 'right': '%d', 'first': ['94'], 'ink': .6}),
    '1946-wolfle': ('eng', {
        'left': '%d TRAINING RADIO OPERATORS', 'right': 'TRAINING MEN TO RECEIVE INTERNATIONAL MORSE CODE %d',
        'first': ['Office of Scientific Research and Development, National Defense Research Committee, Applied Psychology Panel'],
        58: ['58'], 59: ['THE NDRC SPEED OF RESPONSE TEST OF CODE APTITUDE 59'], 60: ['60 THE SELECTION OF RADIO CODE OPERATORS'],
        61: ['THE NDRC SPEED OF RESPONSE TEST OF CODE APTITUDE 61'], 62: ['62 THE SELECTION OF RADIO CODE OPERATORS'],
        159: ['BIBLIOGRAPHY 159'], 106: ['106'], 119: ['STANDARDIZATION OF CODE SPEEDS 119'],
        334: ['334 BIBLIOGRAPHY'], 335: ['BIBLIOGRAPHY 335']}),
}
TWO_COLUMNS = {'1931-biegel', '1932-biegel', '1946-wolfle'}


def specks(ink, size):
    """ink without spots of fewer pixels than size; a full stop has about 25."""
    lab, _ = ndi.label(ink, np.ones((3, 3)))
    return ink & (np.bincount(lab.ravel()) >= size)[lab]


def clean(pix, level=.74):
    """Black on white, without specks. In a greyscale scan, also without what lies outside the
    page: dark surroundings, and the edge of the facing page beyond the fold."""
    g = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.stride)[:, :pix.width].astype(np.float32)
    if ((g > 2) & (g < 253)).mean() < .25:       # already black and white
        return Image.fromarray(~specks(g < 128, 13))
    # brightness of the paper around each point
    small = ndi.zoom(g, 1 / 8, order=1)
    paper = ndi.gaussian_filter(ndi.percentile_filter(small, 85, 9), 2)
    paper = ndi.zoom(paper, (g.shape[0] / small.shape[0], g.shape[1] / small.shape[1]), order=1)
    paper = np.maximum(paper, 1)         # black surroundings
    # halfway between the paper and the ink, which may be faint
    g /= paper
    dark = ndi.gaussian_filter(ndi.minimum_filter(ndi.uniform_filter(g, 3), 41), 20)
    ink = g < np.where(dark < .8, np.clip((1 + dark) / 2, level, .88), level)
    # the page: the largest bright area, once the print is bridged (strokes are
    # under 13 pixels wide, the shadow in the fold and the surroundings are not)
    g *= paper
    bright = ndi.maximum_filter(g, 13) > .6 * np.percentile(g, 75)
    lab, _ = ndi.label(ndi.binary_opening(bright, np.ones((9, 9))))
    page = lab == np.bincount(lab.ravel())[1:].argmax() + 1
    ink &= ndi.binary_erosion(ndi.binary_fill_holes(page), iterations=16)
    return Image.fromarray(~specks(ink, 7))


def load(md, heads):
    """{page: (body, [all floating pieces], [tables and notes])} and the headings as
    [(level, title, page)]."""
    title = plain(md.split('\n', 1)[0])
    md = md[md.index('\n---\n') + 5:]
    md = re.sub(r'\\([.*_])', r'\1', md).replace('&emsp;', ' ').replace('<br>', ' ')
    md = re.sub(r'^(#+ .*?) (\[\[[^|\]]+ \| pdf p\.\d+\]\])$', r'\2\n\1', md, flags=re.M)
    notes = {}

    def note(m):
        for line in m[0].splitlines()[1:]:
            notes.setdefault(m[1], []).append(plain(line))
        return ''
    md = re.sub(r'^> \*\*(?:Fußnoten?|Footnotes?) \((?:S|p)\. (\d+)\):\*\*\n(?:>.*\n?)*', note, md, flags=re.M)
    # pages are numbered, or labelled (p.iii, p.A-1, cover) in reports
    pieces = re.split(r'\[\[(?:p\.)?([^|\]]+?) \| pdf p\.\d+\]\]', md)
    out, toc, prev = {}, [], ''
    for p, t in zip(pieces[1::2], pieces[2::2]):
        n, tables = int(p) if p.isdigit() else None, []
        side = 'right' if n and n % 2 else 'left'
        floats = list(heads.get(n if n is not None else p) or ([] if out else heads['first'])
                      or ([heads[side] % n] if n and side in heads else []))
        # figures, and other pictures described in brackets: the printed words are floats
        for m in re.finditer(r'^> \*\[([^\]]*)\]\* ?(.*?)(?: — \*\[.*)?$', t, re.M):
            caption, _, labels = re.sub('(Beschriftung|Labels): ', '\0', m[2]).partition('\0')
            lead = m[1] + ' ' if re.match(r'Fig(\.|ure) [\w-]+\.$', m[1]) else ''
            floats += [plain(lead + caption)] + [plain(x) for x in re.split(' · |, … ', labels) if x]
            if not labels:
                floats += [plain(x) for x in caption.split(' · ')]
        t = re.sub(r'^> \*\[.*$|^!\[.*$|^\*\[.*\]\*$', '', t, flags=re.M)

        def table(m):
            rows = re.findall(r'^\|(.*)\|$', m[2], re.M)
            if len(rows) <= 6 and not m[1]:
                return m[0]             # a line or two of the running text
            tables.append(plain(' '.join(rows[2:])))
            tables.extend(plain(x) for x in [m[1] or ''] + rows[0].split('|') if plain(x))
            return ''
        t = re.sub(r'^(\W*(?:Table|Tab\.|Tabelle|Zahlentafel) \d+.*(?:\n\n[^|\n#].{0,130})?\n\n)?((?:\|.*\|\n?)+)',
                   table, t, flags=re.M)
        toc += [(len(m[1]) - 1, plain(m[2]).rstrip('¹²³'), p) for m in re.finditer(r'^(##+) (.*)$', t, re.M)]
        body = plain(t)
        out[p] = ((prev + ' ' + body).strip(), floats + tables + notes.get(p, []), tables + notes.get(p, []))
        prev = body.split()[-1] if body.split() else prev
    return title, out, toc


CJK = '\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff'


def words(s):
    """Words; in Japanese, which has no spaces, each kana or kanji counts as one."""
    return re.findall(rf'[{CJK}]|[^\W{CJK}]+', s)


def missing(entry, text):
    """Words of the transcription that are not in the text of the PDF page."""
    text = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', text)
    return list((Counter(words(' '.join([entry[0]] + entry[2]))) - Counter(words(text))).elements())


def main():
    paper = os.path.abspath(sys.argv[1])
    lang, heads = PAPERS[os.path.basename(paper)]
    textlayer.only_koch(os.path.basename(paper) == '1936-koch')
    title, pages, toc = load(open(os.path.join(paper, 'transcribed.md')).read(), heads)
    src = pymupdf.open(os.path.join(paper, 'original.pdf'))
    assert len(src) == len(pages), (len(src), len(pages))
    doc = pymupdf.open()
    with tempfile.TemporaryDirectory() as work:
        for i, (p, entry) in enumerate(pages.items()):
            base = os.path.join(work, str(i))   # labels may hold a slash
            pix = src[i].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
            img = clean(pix, heads.get('ink', .74))
            turn = heads.get('sideways', {}).get(p, 0)     # degrees clockwise to read the print
            if turn:
                img = img.rotate(-turn, expand=True)
            img.save(base + '.png', dpi=(DPI, DPI))
            best = None
            for psm in '3', '4':                # 4: if a table was taken for a picture
                subprocess.run(['tesseract', base + '.png', base, '--tessdata-dir', os.path.join(HERE, 'tessdata'),
                                '--dpi', str(DPI), '--psm', psm, '-l', lang, 'pdf', 'tsv'], check=True,
                               capture_output=True, env={**os.environ, 'OMP_THREAD_LIMIT': '1'})
                one, log = pymupdf.open('pdf', open(base + '.pdf', 'rb').read()), []
                new = textlayer.rewrite(one[0].read_contents().decode('latin1'), open(base + '.tsv').read(),
                                        p, entry, img, log, DPI,
                                        2 if os.path.basename(paper) in TWO_COLUMNS and p.strip('0') else 1,
                                        rescue=True)
                one.update_stream(one[0].get_contents()[0], new.encode('latin1'))
                lost = len(missing(entry, pymupdf.open('pdf', one.tobytes())[0].get_text()))
                total = len(words(' '.join([entry[0]] + entry[2])))
                if best is None or lost < best[0] - .02 * total:
                    best = lost, one, log
                if lost <= .03 * total:
                    break
            for kind, text in best[2]:
                print(f'p. {p}: {kind}: {text}')
            doc.insert_pdf(best[1])
            if turn:                    # shown as printed, read upright
                doc[-1].set_rotation((360 - turn) % 360)
    nums = [int(p) if p.isdigit() else p for p in pages]
    doc.set_page_labels([{'startpage': i, 'prefix': '', 'style': 'D', 'firstpagenum': n} if isinstance(n, int) and n
                         else {'startpage': i, 'prefix': n or 'Title', 'style': ''}
                         for i, n in enumerate(nums)
                         if not i or not isinstance(n, int) or not n or nums[i - 1] != n - 1])
    pos = {p: i + 1 for i, p in enumerate(pages)}
    level, rows = 0, []
    for lvl, t, p in toc:               # a heading may skip a level in print
        level = min(lvl, level + 1)
        rows.append([level, t, pos[p]])
    doc.set_toc(rows)
    m = re.match(r'(.*?) \(\d{4}[^)]*\) — (.*)', title)
    doc.set_metadata({'title': m[2], 'author': m[1]})
    out = os.path.join(paper, 'transcribed.pdf')
    doc.save(out, deflate=True, garbage=4)
    print('wrote', out, len(doc), 'pages')


if __name__ == '__main__':
    main()
