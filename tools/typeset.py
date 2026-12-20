#!/usr/bin/env python3
"""Typeset PAPER/translated.md as PAPER/translated.pdf.

Needs typst. Handles the Markdown used in this repository: headings,
paragraphs, *italic*, **bold**, `code`, numbered lists, tables, block quotes
(one line per `>` line), code blocks and images. Beyond that:

- `[[p.12 | pdf p.8]]` puts the page number of the original in the margin;
- backslash escapes of "." and "*", and "&emsp;", which GitHub needs;
- "> **Footnote(s) ...** ¹ ... ² ..." blocks become real footnotes, attached in
  order to the ¹²³ marks that come before them in the text;
- consecutive images are set two to a row;
- "## Title page" / "## Title verso" become the first leaf, and the run-in
  table of contents is replaced by one with the page numbers of this PDF.

  python3 tools/typeset.py 1936-koch     (--keep leaves the Typst source)
"""
import os, re, subprocess, sys
from PIL import Image

MARK = re.compile(r'\[\[(?:p\.([^|\]]+) \| )?pdf p\.\d+\]\]')
SUP = '¹²³⁴⁵⁶⁷⁸⁹'

# formulas, which Markdown can only approximate
MATH = {
    'Speed = (10 · 60) / (l · t) char/min':
        '$display("Speed" = (10 dot 60)/(l dot t) "char/min")$',
    'AM = (Σⁿᵢ₌₁ wᵢ) / n ;  (wᵢ = measured values of the individual elements)':
        '$display("AM" = (sum_(i=1)^n w_i)/n) quad (w_i = "measured values of the individual elements")$',
    '`ρ = 1 − 6 Σ(x − y)² / (N (N² − 1))`':
        '$rho = 1 - (6 sum (x - y)^2)/(N (N^2 - 1))$',
    '`Iz = (i/2 + k + l + ··· + n) · 100 / N`':
        '$display("Iz" = ((i/2 + k + l + dots.c + n) dot 100)/N)$',
    '`ρ = 1 − 6 · (71²/100²) Σ (x′ − y′)² / (71 (71² − 1))`':
        "$display(rho = 1 - (6 dot 71^2/100^2 sum (x' - y')^2)/(71 (71^2 - 1)))$",
    '`= 1 − Σ (x′ − y′)² / 118310.`':
        "$display(= 1 - (sum (x' - y')^2)/118310.)$",
    '`wF = (0.706/√N) (1 − ρ²)`':
        '$"wF" = 0.706/sqrt(N) (1 - rho^2)$',
    '`(3360 − 2055) / (2 · 2730)`':
        '$(3360 - 2055)/(2 dot 2730)$',
    'mean variation: MV = (Σⁿᵢ₌₁ [AM — Wᵢ]) / n':
        '$"mean variation:" display("MV" = (sum_(i=1)^n ["AM" - W_i])/n)$',
}

PREAMBLE = r'''
#set document(title: TITLE, author: AUTHOR)
#set text(font: "Libertinus Serif", size: 10pt, lang: "en")
#set par(justify: true, leading: 0.62em, spacing: 0.62em, first-line-indent: 1.2em)
#show raw: set text(font: "DejaVu Sans Mono", size: 7.6pt)
#set footnote.entry(gap: 0.45em)
#show footnote.entry: set text(size: 8.3pt)
#let quiet = state("quiet", false)
// page number of the original, in the margin, with a bar where the page begins
// a footnote in a heading must not be repeated in the contents
#let fn(body) = context if not quiet.get() { footnote(body) }
#let pn(n) = context if not quiet.get() {
  let x = here().position().x
  text(fill: luma(150), size: 0.85em)[|]
  box(place(left, dx: 9mm - x, dy: -0.62em, text(size: 7.5pt, weight: "regular", style: "normal", fill: luma(95), n)))
}
#let morse(s) = box(text(tracking: 0.09em, s))
#show heading: set block(above: 1.5em, below: 0.8em, sticky: true)
#show heading: set par(justify: false)
#show heading: set text(hyphenate: false)
#show heading.where(level: 1): set text(size: 13pt)
#show heading.where(level: 2): set text(size: 11.5pt)
#show heading.where(level: 3): set text(size: 10.5pt)
#show heading.where(level: 4): set text(size: 10pt, style: "italic", weight: "regular")
#show heading.where(level: 5): set text(size: 10pt, style: "italic", weight: "regular")
#let quoted(body) = block(inset: (left: 1.4em, right: 1em), above: 0.95em, below: 0.95em,
  { set par(first-line-indent: 0pt); set text(size: 9.4pt); body })
#let pic(file, w, caption) = block(breakable: false, width: 100%, align(center, {
  image(file, width: w)
  if caption != none { v(0.2em); block(width: 92%, { set par(justify: false); set text(size: 8.5pt); caption }) }
}))
#set page(width: 148mm, height: 210mm, margin: (left: 19mm, right: 17mm, top: 19mm, bottom: 19mm))
'''


def esc(s):
    s = re.sub(r'([\\#$*_`@<>~\[\]=/+-])', r'\\\1', s)
    s = re.sub(r'^(\s*\d+)\.(?=\s)', r'\1\.', s)      # not a list item
    s = s.replace('\ue000', r'\.').replace('\ue001', r'\*')
    return re.sub(r'\bchar\\/min', r'#box[char\/min];', s)


class Paper:
    def __init__(self, folder):
        self.dir = folder
        self.notes = []      # footnotes in order of appearance
        self.used = 0
        self.out = []

    def inline(self, s):
        s = re.sub(r'\\([.*])', lambda m: {'.': '\ue000', '*': '\ue001'}[m[1]], s.strip())
        s = s.replace('&emsp;', '\u2003')
        out, i = [], 0
        token = re.compile(
            MARK.pattern + r'|\*\*(?P<b>.+?)\*\*|(?<!\*)\*(?P<i>[^*]+?)\*|`(?P<c>[^`]+)`'
            r'|(?P<s>[¹²³⁴⁵⁶⁷⁸⁹])|(?P<m>[·—]{2,}|(?<=\()[·—](?=\)))')
        for m in token.finditer(s):
            out.append(esc(s[i:m.start()]))
            i = m.end()
            if m[0].startswith('[['):
                out.append(f'#pn("{m[1]}");' if m[1] else '')
                if m[1] and s[i:i + 1] == ' ':
                    i += 1
            elif m['b']:
                out.append(f'#strong[{self.inline(m["b"])}]')
            elif m['i']:
                out.append(f'#emph[{self.inline(m["i"])}]')
            elif m['c'] and not m['c'].strip('·— '):
                parts = re.split(' +', m['c'])
                out.append('#box({' + ' + h(1em) + '.join(f'morse("{x}")' for x in parts) + '})')
            elif m[0] in MATH:
                out.append(MATH[m[0]])
            elif m['c']:
                out.append('#raw("%s")' % m['c'].replace(' ', '\u00a0'))
            elif m['s']:
                mark, text = self.notes[self.used]
                assert mark == m['s'], (mark, text, s[max(0, m.start() - 60):m.end()])
                self.used += 1
                out.append(f'#fn[{self.inline(text)}]')
            else:
                out.append(f'#morse("{m["m"]}")')
            # keep a following "(", "[" or "." from being read as code
            if out[-1].startswith('#') and not out[-1].endswith(';'):
                out[-1] += ';'
        out.append(esc(s[i:]))
        return ''.join(out)

    def collect_notes(self, blocks):
        rest = []
        for b in blocks:
            if re.match(r'> \*\*Footnotes?\b', b):
                t = ' '.join(re.sub(r'^> ?', '', l) for l in b.split('\n'))
                t = re.sub(r'^\*\*Footnotes?.*?\*\*', '', t)
                parts = re.split(f'([{SUP}])', t)
                if re.search('[A-Za-z]{3}', parts[0]):      # a note without a number
                    rest.append('> ' + parts[0].strip())
                # an unnumbered note after " — " belongs to the one before it
                for mark, text in zip(parts[1::2], parts[2::2]):
                    text = re.sub(r'\s*·\s*p\. \d+ —\s*$', '', text).strip()
                    self.notes.append((mark, text))
            else:
                rest.append(b)
        return rest

    def images(self, lines):
        pics = []
        for l in lines:
            m = re.fullmatch(r'!\[(.*)\]\((.*?)\)', l.strip())
            cap, file = m[1], m[2]
            size = Image.open(os.path.join(self.dir, file)).size
            width = size[0] / 300 * 25.4      # mm in print
            width *= min(1, 75 / (width * size[1] / size[0]))      # at most 75 mm high
            pics.append((cap, file, width))
        one = len(pics) == 1
        cells = []
        for cap, file, width in pics:
            w = f'{min(width * 1.15, 108):.0f}mm' if one else '100%'
            lead = ''.join(f'#block(height: 0pt, below: 0pt)[#pn("{m[1]}");]' for m in MARK.finditer(cap))
            cap = MARK.sub('', cap).strip()
            c = f'[{self.inline(cap)}]' if cap else 'none'
            cells.append(f'{lead}#pic("{file}", {w}, {c})')
        # numbered figures may float; a sketch stays where the text introduces it
        numbered = '**Fig. ' in pics[0][0]
        place = '#place(auto, float: true, clearance: 1.2em, ' if numbered else '#block(above: 1em, below: 1em, '
        if one:
            return f'{place}[{cells[0]}])'
        return (place + 'grid(columns: (1fr, 1fr), column-gutter: 5mm, row-gutter: 4mm, '
                + ', '.join(f'[{c}]' for c in cells) + '))')

    def table(self, lines):
        rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines]
        rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r)]
        n = len(rows[0])
        widths = [max(len(r[i]) for r in rows) for i in range(n)]
        cols = ', '.join('1fr' if max(widths) > 30 and w > 12 else 'auto' for w in widths)
        if not any(rows[0]):                  # no heading
            cells = ', '.join(f'[{self.inline(c)}]' for r in rows[1:] for c in r)
            return (f'#align(center, block(above: 1em, below: 1em, table(columns: {n}, align: left, '
                    f'stroke: none, inset: (x: 7pt, y: 3.2pt), {cells})))')
        size, dx, dy, keep = '9.2pt', 7, 3.2, ', breakable: false' if len(rows) < 12 else ''
        if n >= 6:                            # wide table: share the width by the longest word
            size, dx, dy, keep = '7.6pt', 4, 2.6, ', breakable: false'
            cols = ', '.join(f'{max(6 if n < 12 else 4, widths[i] / 2.5 if not i else 0, *(len(w) for r in rows for w in r[i].split()))}fr'
                             for i in range(n))
        return (f'#align(center, block(above: 1em, below: 1em{keep}, {{ set par(justify: false); set text(size: {size}); '
                f'table(columns: ({cols}), align: left, stroke: none, inset: (x: {dx}pt, y: {dy}pt), table.hline(), '
                f'table.header({", ".join(f"[*{self.inline(c)}*]" if c else "[]" for c in rows[0])}), table.hline(stroke: 0.5pt), '
                + ', '.join(f'[{self.inline(c)}]' for r in rows[1:] for c in r) + ', table.hline()) }))')

    def quote(self, lines):
        lines = [re.sub(r'^> ?', '', l) for l in lines]
        out, code = [], None
        for l in lines:
            if l.strip() == '```':
                if code is None:
                    code = []
                else:
                    body = '\n'.join(code).replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
                    out.append(f'#block(breakable: true, {{ {"set text(tracking: 0.1em); " if "·" in body else ""}raw("{body}", block: true) }})')
                    code = None
            elif code is not None:
                code.append(l)
            elif l.strip() in MATH:
                out.append(MATH[l.strip()] + ' \\')
            elif l.strip():
                out.append(self.inline(l) + ' \\')
            else:
                out.append('')
        text = '\n'.join(out).rstrip('\\ \n')
        return f'#quoted[{text}]'

    def block(self, b):
        lines = b.split('\n')
        if lines[0].startswith('!['):
            return self.images(lines)
        if lines[0].startswith('>'):
            return self.quote(lines)
        if lines[0].startswith('|'):
            return self.table(lines)
        if re.match(r'\d+\. ', lines[0]):
            items = [re.match(r'(\d+)\. (.*)', l).groups() for l in lines]
            body = ', '.join(f'[{self.inline(t)}]' for _, t in items)
            return (f'#block(above: 0.8em, below: 0.8em, enum(start: {items[0][0]}, '
                    f'spacing: 0.7em, indent: 0.4em, {body}))')
        return ' \\\n'.join(self.inline(l) for l in lines)

    def heading(self, b):
        hashes, text = b.split(' ', 1)
        text = re.sub(r'^\[p\. \d+\] ', '', text)
        marks = ''.join(m[0] for m in MARK.finditer(text))
        return f'#heading(level: {len(hashes) - 1})[{self.inline(marks + " " + MARK.sub("", text))}]'

    def build(self):
        md = open(os.path.join(self.dir, 'translated.md')).read()
        # keep code blocks with blank `>` lines together: split on truly blank lines
        blocks = [b.strip('\n') for b in re.split(r'\n\s*\n', md) if b.strip()]
        blocks = self.collect_notes(blocks)
        title = re.sub(r'^# ', '', blocks.pop(0))
        about = []
        while blocks[0].strip() != '---':
            about.append(re.sub(r'^\*([^*]*)\*$', r'\1', blocks.pop(0)))
        about = '\n\n'.join(about)
        year, name = os.path.basename(os.path.abspath(self.dir)).split('-', 1)
        sections, cur = {}, None
        body = []
        for b in blocks:
            if b.strip() == '---':
                cur = None if cur in ('verso', 'toc') else cur
                continue
            h = re.match(r'#+ (Title page|Title verso|Table of Contents)', b)
            if h:
                cur = {'Title page': 'title', 'Title verso': 'verso', 'Table of Contents': 'toc'}[h[1]]
                sections[cur] = []
            elif b.startswith('#'):
                cur = None
                body.append(b)
            elif cur:
                sections[cur].append(b)
            else:
                body.append(b)
        author = re.match(r'(.*?) \(\d{4}\)', title)
        head = PREAMBLE.replace('TITLE', '"%s"' % re.sub(r'^.*? — ', '', title).replace('"', "'"))
        head = head.replace('AUTHOR', '"%s"' % (author[1] if author else name))
        o = [head, '#quiet.update(true)']
        if 'title' in sections:
            o.append('#align(center)[#set par(first-line-indent: 0pt, justify: false)\n#v(1fr)')
            for b in sections['title']:
                big = b.startswith('**A ') or b.startswith('**On ')
                t = self.inline(b)
                o.append(f'#block(below: 1.7em, text(size: {"17pt" if big else "10.5pt"})[{t}])')
            o.append('#v(1.5fr)\n#text(size: 9pt, fill: luma(90))[English translation]]\n#pagebreak()')
        else:
            o.append(f'#align(center, block(above: 2em, below: 2em, text(size: 16pt, weight: "bold")[{self.inline(title)}]))')
        o.append('#[#set par(first-line-indent: 0pt, spacing: 1em)')
        leaf = '#v(1fr)\n' if 'title' in sections else ''
        o += [self.block(b) + '\n' for b in sections.get('verso', [])]
        o.append(leaf + '#set text(size: 8.8pt)\n*About this translation*\n')
        o.append(self.inline(re.sub(
            r'Marks such as .*?\(`original\.pdf`\)\.', 'The numbers in the margin give the pages of the original print; '
            'a thin bar in the text shows where the page begins (as nearly as English word order allows). References to pages in the text mean the pages of the original.', about)) + (']\n#pagebreak()' if leaf else ']\n#v(1em)'))
        o.append('#outline(title: [Contents], depth: 4, indent: 1em)\n#quiet.update(false)\n#pagebreak()')
        o.append('#set page(numbering: "1", header: context { set text(size: 8pt, fill: luma(95)); '
                 f'[{name.capitalize()} {year} #h(1fr) English translation] }})')
        for b in body:
            o.append(self.heading(b) if b.startswith('#') else self.block(b))
            o.append('')
        assert self.used == len(self.notes), (self.used, len(self.notes))
        typ = os.path.join(self.dir, '.translated.typ')
        with open(typ, 'w') as f:
            f.write('\n'.join(o))
        pdf = os.path.join(self.dir, 'translated.pdf')
        try:
            subprocess.run(['typst', 'compile', typ, pdf], check=True)
        finally:
            if '--keep' not in sys.argv:
                os.remove(typ)
        print('wrote', pdf, f'({len(self.notes)} footnotes)')


if __name__ == '__main__':
    Paper(sys.argv[1].rstrip('/')).build()
