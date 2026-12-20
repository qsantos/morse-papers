# Historical papers on learning Morse code

One folder per paper, each with the original scan, a checked transcription, and an English translation.

| Paper | Read it |
|---|---|
| **Ludwig Koch**, *Arbeitspsychologische Untersuchung der Tätigkeit bei der Aufnahme von Morsezeichen, zugleich ein neues Anlernverfahren für Funker*, dissertation, Braunschweig, 1936. The origin of the "Koch method". | [English](1936-koch/translated.pdf) · [German, searchable scan](1936-koch/transcribed.pdf) · [summary](1936-koch/summary.md) · [notes](1936-koch/notes.md) |
| **Otto Lipmann**, *Eignungsprüfungen für Funker*, chapter of Abderhalden's *Handbuch der biologischen Arbeitsmethoden*, 1928 (written in 1920). How to test applicants for radio-operator posts. | [English](1928-lipmann/translated.pdf) · [German, searchable scan](1928-lipmann/transcribed.pdf) · [summary](1928-lipmann/summary.md) · [notes](1928-lipmann/notes.md) |

More about Koch's dissertation in [this blog post](https://qsantos.fr/2023/09/22/koch-dissertation-on-learning-morse-code/).

## In each folder

- `original.pdf` – the scan, unchanged
- `transcribed.md`, `transcribed.pdf` – the text as printed; the PDF is the scan with selectable text
- `translated.md`, `translated.pdf` – English translation; numbers in the margin of the PDF are the pages of the original
- `summary.md` – short summary in English
- `notes.md` – source, misprints, uncertain readings

Corrections go into the `.md` files; the PDFs are made from them.

## Other files

- [bibliography.md](bibliography.md) – annotated reading list
- [candidates.md](candidates.md) – papers that could be added
- [references.md](references.md) – what some background documents say about Koch's surroundings (the documents themselves are not in the repository)

## Making the PDFs

    python3 tools/build_pdf.py                   # 1936-koch/transcribed.pdf
    python3 tools/build_single.py 1928-lipmann   # 1928-lipmann/transcribed.pdf
    python3 tools/typeset.py 1936-koch           # 1936-koch/translated.pdf
    python3 tools/typeset.py 1928-lipmann        # 1928-lipmann/translated.pdf

`build_pdf.py` is specific to Koch's scan, which has two print pages on each image. `build_single.py` is for scans that already have one; for a new paper, add its running heads to `HEADS`.

The first two need Ghostscript, Tesseract, and the Python packages numpy, scipy, Pillow and pymupdf, plus [`deu.traineddata`](https://github.com/tesseract-ocr/tessdata_best) in `tools/tessdata/` next to Tesseract's own `configs/` and `pdf.ttf`. `typeset.py` needs Pillow and [Typst](https://typst.app).
