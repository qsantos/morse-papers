"""Replace the OCR characters in tesseract's text layer by the verified
transcription (transcribed.md), keeping tesseract's word boxes and word order, so
that selecting text behaves exactly as in a plain OCR'd scan."""
import difflib, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TJ = re.compile(r'([\d.]+) Tz \[ <([0-9A-F]*)> \] TJ')


# ---------------------------------------------------------------- transcription

def plain(s):
    """Markdown to the printed characters."""
    s = re.sub(r'\[\[[^\]]*\]\]', ' ', s)
    s = re.sub(r' ?\[sic[^\]]*\]', '', s)
    s = re.sub(r'^\s*#+ ', '', s, flags=re.M)
    s = re.sub(r'^> ?', '', s, flags=re.M)
    s = re.sub(r'^\|[-|: ]+\|$', '', s, flags=re.M)
    s = s.replace('|', ' ').replace('*', '').replace('`', '').replace('"', '“')
    return re.sub(r'\s+', ' ', s).strip()


# axis labels etc. inside the figures
LABELS = {
    '10': ['10 · 60'],
    '11': ['Σ [AM — Wᵢ]'],
    '15': ['25 32 40 50 60 85', 'Z/Min.', 'Abb. 6. Vp. II'],
    '16': ['22 31 47 54 62 75', 'Z/Min.', '20 29 35 47 58 80'],
    '33': ['Fehler: Fehler:', 'Verbesserung: Verbesserung:'],
}
# page: (x, y0, y1, side of the figure), where a figure stands beside the text;
# p. 33 is a table of two columns
SPLIT = {'12': (832, 305, 1765, 'L'), '13': (530, 340, 835, 'R'), '18': (575, 640, 1335, 'L'),
         '31': (510, 620, 1080, 'R'), '33': (666, 1050, 1884, ''), '55': (475, 460, 1170, 'R')}
WIDE_GAPS = {'15', '16', '56', '57'}
GRID = {'56': (270, 1884), '57': (290, 875)}   # practice groups, see boxes()
FULL_WIDTH = {'33': (1325, 1465)}      # a heading across both columns


def load_transcription():
    """{page label: (body, [floating pieces])}; floats are footnotes, captions."""
    md = open(os.path.join(HERE, '..', '1936-koch', 'transcribed.md')).read()
    front, verso, rest = re.match(
        r'.*?## Title page \[\[pdf p\.1\]\]\n(.*?)---\n+## Title verso[^\n]*\n(.*?)---\n(.*)'
        if '---\n\n## Title verso' in md else
        r'.*?## Title page \[\[pdf p\.1\]\]\n(.*?)## Title verso[^\n]*\n(.*?)---\n(.*)',
        md, re.S).groups()
    rest = rest[:rest.index('*Ende der Transkription')].replace('---\n', '')
    # a marker at the end of a heading: the heading is on the new page
    rest = re.sub(r'^(#+ .*?) (\[\[p\.\d+ \| pdf p\.\d+\]\])$', r'\2\n\1', rest, flags=re.M)
    rest = rest.replace('### [S. 56] ', '### ').replace('### [S. 57] ', '### ')
    notes = {}

    def note(m):
        page = None
        for line in m.group().splitlines():
            line = line.lstrip('> ')
            line = re.sub(r'\*\*Fußnoten?( \(S\. (\d+)\))?:\*\*', lambda k: f'S. {k[2]} — ' if k[2] else '', line)
            for part in re.split(r' · (?=S\. \d+ —)', line):
                k = re.match(r'\s*S\. (\d+) —\s*', part)
                if k:
                    page, part = k[1], part[k.end():]
                if plain(part):
                    notes.setdefault(page, []).append(plain(part))
        return ''
    rest = re.sub(r'(?:^> .*\n)*^> \*\*Fußnote.*\n(?:^> .*\n)*', note, rest, flags=re.M)
    pieces = re.split(r'\[\[p\.(\d+) \| pdf p\.\d+\]\]', rest)
    out = {'Title': (plain(front), []), 'ii': (plain(verso), [])}
    prev = ''
    text = {}
    for p, t in zip(pieces[1::2], pieces[2::2]):
        text[p] = text.get(p, '') + '\n' + t
    for p, t in text.items():
        floats = []

        def caption(m):
            c = re.sub(r' — \*[^\[].*$', '', m.group())
            for x in re.findall(r'\*\[(Abb[^\]]*?)\]\*([^*]*)', c):
                floats.append(plain(x[0].replace(' — ', '. ') + x[1]))
            return ''
        t = re.sub(r'^> .*\*\[(?:Abb|Figur|Skizze).*$|^\s*\*\[(?:Abb|Figur).*$', caption, t, flags=re.M)
        for row in re.findall(r'^\|(.*)\|$', t, re.M):          # table cells
            if p == '33' and '---' not in row and 'Fehler |' not in row:
                floats += [plain(c.replace(' — ', ' ')) for c in row.split('|')]
        t = re.sub(r'^\|.*\|$', lambda m: m.group() if p != '33' and 'Form' in m.group() else '', t, flags=re.M)
        t = re.sub(r'(\*\*Tabelle 1\*\*) — ', r'\1 ', t)
        t = re.sub(r'(umgekehrt wie \w) .*', r'\1', t)
        t = re.sub(r'\*\([^*]*\)\*', '', t)                 # editorial remarks
        t = re.sub(r'^> ```.*?^> ```$', '', t, flags=re.M | re.S)
        t = re.sub(r'^(Reihenfolge der Einführung|Einführungsreihenfolge|Übungsgruppen|> \*\*h, f).*$', '', t, flags=re.M)
        floats += LABELS.get(p, [])
        body = plain(t)
        n = int(p)
        if p not in ('1', '71'):
            floats.insert(0, f'{p} Zeitschrift f. angew. Psychologie u. Charakterkunde Bd. 50 Heft 1 u. 2 (1936)'
                          if n % 2 == 0 else
                          f'L. Koch, Untersuchung der Tätigkeit bei der Aufnahme von Morsezeichen {p}')
        if n % 16 == 1 and n > 1:
            floats.append(f'Zeitschrift für angewandte Psychologie und Charakterkunde 50 {n // 16 + 1}')
        # the last word before the page break may be split across the two pages
        out[p] = ((prev + ' ' + body).strip(), floats + notes.get(p, []))
        prev = body.split()[-1] if body else prev
    return out


def grid(page):
    """Rows of the practice groups printed on p. 56 / 57."""
    md = open(os.path.join(HERE, '..', '1936-koch', 'transcribed.md')).read()
    part = md[md.index(f'### [S. {page}]'):]
    return [l[2:] for l in re.search(r'> ```\n(.*?)> ```', part, re.S)[1].splitlines() if len(l) > 2]


# -------------------------------------------------------------------- alignment

FOLD = str.maketrans('äöüßÄÖÜ„“”»«—–¹²³₁₂₃₄₅₆IlLECZ', 'aousaou"""""--123123456iiiecz')


def codes(s):
    return np.array([ord(c) for c in s.translate(FOLD).lower()], np.int32)


def align(a, b):
    """For each char of a, the index of its partner in b or -1 (edit distance;
    unmatched text at either end of b is free)."""
    A, B = codes(a), codes(b)
    m, n = len(A), len(B)
    idx = np.arange(n + 1, dtype=np.float32)
    D = np.zeros((m + 1, n + 1), np.float32)
    for i in range(1, m + 1):
        sub = np.where(B == A[i - 1], 0, 1.1).astype(np.float32)
        t = D[i - 1] + 1.2
        t[1:] = np.minimum(t[1:], D[i - 1, :-1] + sub)
        D[i] = np.minimum.accumulate(t - idx) + idx
    j = int(D[m].argmin())
    i, to = m, np.full(m, -1)
    while i and j:
        s = 0 if B[j - 1] == A[i - 1] else 1.1
        if abs(D[i, j] - D[i - 1, j - 1] - s) < 1e-2:
            i, j = i - 1, j - 1
            to[i] = j
        elif abs(D[i, j] - D[i - 1, j] - 1.2) < 1e-2:
            i -= 1
        else:
            j -= 1
    return to


def cover(line, text):
    """Share of the line's letters found in text in runs of 4 or more."""
    a, b = (re.sub(r'\W', '', x).translate(FOLD).lower() for x in (line, text))
    if not a or not b:
        return 0
    s = difflib.SequenceMatcher(None, b, a, autojunk=False)
    return sum(k.size for k in s.get_matching_blocks() if k.size >= min(4, len(a))) / len(a)


def by_column(spans, lines):
    """Place of each line (y, x0, x1) in the reading order of a two-column page.
    Lines that cross the gap between the columns divide the page into bands."""
    left, right = min(s[1] for s in spans), max(s[2] for s in spans)
    xs = range(int(left + .35 * (right - left)), int(left + .65 * (right - left)), 4)
    crossing = [[i for i, s in enumerate(spans)
                 if s[1] < x < s[2] and sum(len(w) > 2 and w.isalpha() for w in lines[i]) > 1] for x in xs]
    fewest = min(map(len, crossing))
    best = [(x, c) for x, c in zip(xs, crossing) if len(c) == fewest]
    gap, across = best[len(best) // 2]
    key = lambda i: (2 * sum(spans[a][0] < spans[i][0] - 5 for a in across) + (i in across),
                     spans[i][1] > gap and i not in across, spans[i][0])
    return [key(i)[:2] for i in range(len(spans))]


def alone(line, texts):
    """The line corrected by itself, wherever it stands in the texts, or None:
    for print whose order differs from the transcription."""
    if line.count('|') == 1 and line[0] != '|' != line[-1]:     # two tables side by side
        i = line.index('|')
        a, b = alone(line[:i], texts), alone(line[i + 1:], texts)
        if a or b:
            return (a or [''] * i) + [''] + (b or [''] * (len(line) - i - 1))
    t = ' '.join(line)
    if len(re.sub(r'\W', '', t)) < 5:
        return None
    best = max(texts, key=lambda x: cover(t, x))
    if cover(t, best) < .6:
        return None
    new = correct([line], [(999, 0, '1', '')], best, [], [])[0]
    f = lambda z: re.sub(r'\s|\0|-$', '', z).translate(FOLD).lower()
    got = ''.join(w for w in new if w)
    if difflib.SequenceMatcher(None, f(''.join(line)), f(got), autojunk=False).ratio() < .8:
        return None
    return new


def correct(lines, where, body, floats, log, place=None, rescue=False):
    """lines: OCR words per line. Returns the same shape: new word or None."""
    place = place or [0] * len(lines)
    out = [[None] * len(l) for l in lines]
    home = []
    for n, l in enumerate(lines):
        t = ' '.join(l)
        if where[n][0] < 190 and floats and re.match(r'\d+ Zeitschrift|L\. Koch', floats[0]):
            home.append(0)
            continue
        sb = cover(t, body) * {'table': .75, 'figure': 0}.get(where[n][3], 1)
        sf = [cover(t, f) * (1 if len(re.sub(r'\W', '', t)) > 5 else .5) for f in floats]
        k = int(np.argmax(sf)) if sf else -1
        best = max([sb] + sf)
        k = k if sf and sf[k] >= .4 and sf[k] > sb + .1 else -1
        if where[n][3] == 'text':
            home.append(-1)
            continue
        near = [j for j in range(n) if home[j] >= 0 and 5 < where[n][0] - where[j][0] < 45
                and abs(where[n][1] - where[j][1]) < 120]
        if near and len(t) > 3 and cover(t, floats[home[near[-1]]]) >= max(.3, best - .05):
            k = home[near[-1]]
        lost = '|' in l and best < 1 or l.count('|') > 1      # rules of a table
        home.append(-2 if k < 0 and (lost or where[n][3] == 'figure') else k)
    for k in sorted(set(home)):
        if k == -2:
            for i, h in enumerate(home):
                if h == k:
                    out[i] = rescue and alone(lines[i], [body] + floats) or [''] * len(lines[i])
                    if not any(out[i]):
                        log.append(('dropped', ' '.join(lines[i])))
            continue
        text = body if k < 0 else floats[k]
        mine = [i for i, h in enumerate(home) if h == k]
        mine.sort(key=lambda i: (place[i], where[i][0]))
        row, rows, at = None, {}, None
        for i in mine:                      # lines at one height, left to right
            if row is None or where[i][0] - row > 10 or place[i] != at:
                at = place[i]
                row = where[i][0]
            rows[i] = row
        mine.sort(key=lambda i: (place[i], rows[i], where[i][1]) if where[i][0] >= 190 or place[i]
                  else (place[i], 0, where[i][1]))
        s, span = '', []
        for i in mine:
            for w, x in enumerate(lines[i]):
                hyph = w == len(lines[i]) - 1 and len(x) > 2 and x[-1] in '-¬' and x[-2].isalpha()
                y = x[:-1] if hyph else x
                span.append((i, w, len(s), len(s) + len(y), hyph))
                s += y + ('' if hyph else ' ')
        if not s or not text:
            continue
        to = align(s, text)
        got = []
        for i, w, p, q, hyph in span:
            v = to[p:q]
            v = v[v >= 0]
            got.append([int(v[0]), int(v[-1]) + 1] if len(v) else None)
        # text between two words goes to the word it touches
        idx = [n for n, g in enumerate(got) if g]
        for x, y in zip(idx, idx[1:]):
            g0, g1 = got[x], got[y]
            gap = text[g0[1]:g1[0]]
            if not gap:
                continue
            if ' ' not in gap:
                # decide by which side the glyph belongs to: closing marks go left
                if text[g0[1]] in '.,;:!?)“¹²³-' or lines[span[x][0]][span[x][1]][-1:] != lines[span[x][0]][span[x][1]][-1:]:
                    g0[1] = g1[0]
                else:
                    g1[0] = g0[1]
            else:
                a, b = gap.index(' '), gap.rindex(' ')
                missed = gap[a:b].strip()
                g0[1] += a
                g1[0] -= len(gap) - b - 1
                if missed:
                    if len(missed) <= 12 and y == x + 1:
                        g0[1] += b - a
                    else:
                        log.append(('missed', missed))
        # a chunk of OCR must not end inside a word, short of a page break
        for x, n in enumerate(idx):
            stop = got[idx[x + 1]][0] if x + 1 < len(idx) else len(text)
            e = got[n][1]
            m = re.match(r'\S*', text[e:stop])
            if m[0] and not span[n][4] and len(m[0]) <= 4:
                got[n][1] += len(m[0])
        # accept line by line
        by = {}
        for n, (i, w, p, q, hyph) in enumerate(span):
            by.setdefault(i, []).append(n)
        for i, ns in by.items():
            o = ''.join(lines[i])
            new = ''.join(text[slice(*got[n])] for n in ns if got[n])
            f = lambda z: re.sub(r'\s', '', z).translate(FOLD).lower()
            if difflib.SequenceMatcher(None, f(o), f(new), autojunk=False).ratio() < (.5 if len(o) > 9 else .4):
                out[i] = rescue and alone(lines[i], [body] + floats) or [''] * len(lines[i])
                if not any(out[i]):
                    log.append(('dropped', ' '.join(lines[i])))
                continue
            for n in ns:
                _, w, p, q, hyph = span[n]
                g = got[n]
                if not g:
                    out[i][w] = ''           # a speck read as a character
                    continue
                piece = text[g[0]:g[1]]
                last = w == len(lines[i]) - 1
                follows = text[g[1]:g[1] + 1]
                if last and (hyph or follows.isalpha()) and not piece.endswith('-'):
                    piece += '-'
                elif not last and follows not in ('', ' '):
                    piece += '\0'            # OCR split one word in two
                out[i][w] = piece
    return out


# ------------------------------------------------------------------- PDF content

def hexa(s):
    return ''.join(f'{ord(c):04X}' for c in s)


def boxes(page, img):
    """[(x0, y0, x1, y1, text)] in pixels, for print tesseract cannot read."""
    if page in GRID:
        rows = grid(page)
        a = np.asarray(img) < 140
        top, bot, x0, x1 = (280, 1850, 180, 1170) if page == '56' else (305, 868, 340, 1040)
        from scipy import ndimage as ndi
        y = ndi.gaussian_filter1d(a[top:bot, x0:x1].sum(1).astype(float), 4)
        ys = [k for k in range(1, len(y) - 1) if y[k - 1] < y[k] >= y[k + 1] and y[k] > 6]
        ink = ndi.gaussian_filter1d(a[top:bot, x0:x1].sum(0).astype(float), 1) > 1
        lab, n = ndi.label(ndi.binary_closing(ink, np.ones(25)))
        cols = [(o[0].start + x0, o[0].stop + x0) for o in ndi.find_objects(lab) if o[0].stop - o[0].start > 60]
        assert len(ys) == len(rows) and len(cols) == len(rows[0].split()), (page, len(ys), len(rows), cols)
        return [(c[0], top + k - 13, c[1], top + k + 13, w)
                for k, row in zip(ys, rows) for c, w in zip(cols, row.split())]
    if page == '24':
        md = open(os.path.join(HERE, '..', '1936-koch', 'transcribed.md')).read()
        cells = re.findall(r'^\| (\w) \| `([^`]*)` \| `([^`]*)` \|$', md, re.M)
        ys = [498, 550, 602, 653, 703, 755, 805, 855]
        return [(x, y - 13, x + 18 if len(w) == 1 else x + 170, y + 13, w)
                for y, row in zip(ys, cells) for x, w in zip((423, 525, 757), row)]
    if page == '27':
        out = []
        xs = ((268, 346), (366, 384), (413, 575), (582, 600), (710, 803), (833, 851), (886, 1040), (1049, 1067))
        for y, row in ((1220, '·— a ·— a —· n —· n'), (1259, '··— u ·—— w —·· d ——· g'),
                       (1297, '···— v ·——— j —··· b ———· ö')):
            out += [(x[0], y - 13, x[1], y + 13, w) for x, w in zip(xs, row.split())]
        for y, row in ((1336, '·—· —·—'), (1373, '···— —···'), (1413, '··— —··')):
            out += [(x[0], y - 13, x[1], y + 13, w) for x, w in zip(((710, 830), (890, 1030)), row.split())]
        return out
    return []


BEFORE = {'24': 'ersichtlichen', '27': 'Nachdem', '57': 'Schema'}


def only_koch(koch):
    """The page fixes above are for Koch's dissertation; other papers have the same page numbers."""
    global SPLIT, WIDE_GAPS, GRID, FULL_WIDTH, BEFORE
    if not koch:
        SPLIT, WIDE_GAPS, GRID, FULL_WIDTH, BEFORE = {}, set(), {}, {}, {}


def reorder(content, sizes, where, place):
    """The text of a two-column page line by line, one column after the other;
    tesseract sometimes goes back and forth between them."""
    words, font = [], ''
    for m in re.finditer(r'(\S+) (\S+) (\S+) (\S+) (\S+) (\S+) Tm|(/\S+ \S+ Tf)|(\S+) (\S+) Td'
                         r'|(\S+ Tz \[ <[0-9A-F]*> \] TJ)', content):
        if m[1]:
            base, x, y = [float(v) for v in m.groups()[:6]], 0, 0
        elif m[7]:
            font = m[7]
        elif m[8]:
            x, y = x + float(m[8]), y + float(m[9])
        else:
            a, b, c, d, e, f = base
            words.append(f'{a:g} {b:g} {c:g} {d:g} {a * x + c * y + e:.2f} {b * x + d * y + f:.2f} Tm {font} {m[10]}')
    assert len(words) == sum(sizes)
    words = iter(words)
    lines = [[next(words) for _ in range(n)] for n in sizes]
    order, row, at = [], 0, None
    for i in sorted(range(len(lines)), key=lambda i: (place[i], where[i][0])):
        if place[i] != at or where[i][0] - row > 12:
            row, at = where[i][0], place[i]
        order.append((place[i], row, where[i][1], i))
    return content[:content.index('BT')] + ''.join(
        'BT 3 Tr ' + '\n'.join(lines[i]) + '\nET\n' for *_, i in sorted(order))


def rewrite(content, tsv, page, entry, img, log, dpi=220, columns=1, rescue=False):
    """New content stream for one tesseract page."""
    lines, where, spans, key, right, old = [], [], [], None, 0, 0
    gap = -1
    if columns == 2:                        # the gap that fewest words cross
        ws = [(int(c[6]), int(c[6]) + int(c[8])) for c in (r.split('\t') for r in tsv.splitlines()[1:])
              if c[0] == '5' and c[11].strip()]
        if ws:
            a, b = min(w[0] for w in ws), max(w[1] for w in ws)
            xs = range(int(a + .35 * (b - a)), int(a + .65 * (b - a)), 4)
            n = [sum(w[0] < x < w[1] for w in ws) for x in xs]
            low = [x for x, k in zip(xs, n) if k == min(n)]
            gap = low[len(low) // 2]
    for row in tsv.splitlines()[1:]:
        c = row.split('\t')
        if c[0] == '4':
            top = int(c[7]) + int(c[9]) / 2
        if c[0] == '5' and c[11].strip():
            x, w = int(c[6]), int(c[8])
            # a wide gap separates a figure or table column from the text
            sx, s0, s1, fig = SPLIT.get(page, (0, 0, 0, ''))
            mid = int(c[7]) + int(c[9]) / 2
            f0, f1 = FULL_WIDTH.get(page, (0, 0))
            if f0 < mid < f1:
                s0 = s1 = 0
            if (tuple(c[2:5]) != key or right <= gap <= x and x - right > 36 or (page in WIDE_GAPS and x - right > 45)
                    or (s0 < mid < s1 and old < sx - 8 <= x)):
                key = tuple(c[2:5])
                lines.append([])
                if page in SPLIT:
                    top = int(c[7]) + int(c[9]) / 2
                kind = '' if not s0 < top < s1 else 'table' if not fig else \
                    'figure' if (x < sx - 8) == (fig == 'L') else 'text'
                g0, g1 = GRID.get(page, (0, 0))
                if g0 < top < g1:
                    kind = 'figure'
                where.append((top, x, c[2], kind))
                spans.append([top, x, x])
            lines[-1].append(c[11])
            right, old = x + w, x
            spans[-1][2] = right
    words = [bytes.fromhex(m[2]).decode('utf-16-be').rstrip(' ') for m in TJ.finditer(content)]
    assert words == [w for l in lines for w in l], 'tsv and pdf differ'
    place = by_column(spans, lines) if columns == 2 and spans else None
    new = iter([w for l in correct(lines, where, entry[0], entry[1], log, place, rescue) for w in l])

    def put(m):
        old = bytes.fromhex(m[2]).decode('utf-16-be')
        w = next(new)
        if w is None:
            return m.group()
        if w == '':
            return f'{m[1]} Tz [ <> ] TJ'
        join = w.endswith('\0')
        w = w.rstrip('\0')
        tz = float(m[1]) * len(old.rstrip(' ')) / len(w)
        return f'{tz:.3f} Tz [ <{hexa(w + ("" if join else " "))}> ] TJ'
    content = TJ.sub(put, content)
    if place:
        content = reorder(content, [len(l) for l in lines], where, place)

    extra, k, last = '', 72 / dpi, None
    for x0, y0, x1, y1, w in boxes(page, img):
        size = (y1 - y0) * k
        tz = (x1 - x0) * k / (len(w) * size * .5) * 100
        extra += (f'BT 3 Tr 1 0 0 1 {x0 * k:.3f} {(img.height - y1 + 5) * k:.3f} Tm '
                  f'/f-0-0 {size:.2f} Tf {tz:.3f} Tz [ <{hexa(w + " ")}> ] TJ ET\n')
    if not extra:
        return content
    if page not in BEFORE:
        return content + '\n' + extra
    i = content.index(hexa(BEFORE[page]))
    i = content.rindex('BT', 0, i)
    return content[:i] + extra + content[i:]
