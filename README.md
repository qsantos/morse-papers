# Historical papers on learning Morse code

One folder per paper, each with the original scan, a checked transcription, and, where needed, an English translation.

| Paper | Read it |
|---|---|
| **Otto Lipmann**, *Die psychische Eignung der Funkentelegraphisten*, 1919. A test for radio operators. Already says: stretch the gaps, not the characters. | [English](1919-lipmann/translated.pdf) · [German, searchable scan](1919-lipmann/transcribed.pdf) · [summary](1919-lipmann/summary.md) · [notes](1919-lipmann/notes.md) |
| **Oskar Klutke**, *Psychotechnische Eignungsprüfung für Funker*, 1923. The German telegraph administration's aptitude test. | [English](1923-klutke/translated.pdf) · [German, searchable scan](1923-klutke/transcribed.pdf) · [summary](1923-klutke/summary.md) · [notes](1923-klutke/notes.md) |
| **Otto Lipmann**, *Eignungsprüfungen für Funker*, chapter of Abderhalden's *Handbuch der biologischen Arbeitsmethoden*, 1928 (written in 1920). Shorter version of the 1919 study. | [English](1928-lipmann/translated.pdf) · [German, searchable scan](1928-lipmann/transcribed.pdf) · [summary](1928-lipmann/summary.md) · [notes](1928-lipmann/notes.md) |
| **Rebekka Aleida Biegel**, *Eine Eignungsprüfung für Funkentelegraphisten*, 1931. An aptitude test that needs no knowledge of Morse; Koch discusses it at length. | [English](1931-biegel/translated.pdf) · [German, searchable scan](1931-biegel/transcribed.pdf) · [summary](1931-biegel/summary.md) · [notes](1931-biegel/notes.md) |
| **Rebekka Aleida Biegel**, *Das Anlernen der Höraufnahme durch Funkentelegraphisten*, 1932. Teaching with full-speed characters and long gaps that shrink, now called the Farnsworth method. | [English](1932-biegel/translated.pdf) · [German, searchable scan](1932-biegel/transcribed.pdf) · [summary](1932-biegel/summary.md) · [notes](1932-biegel/notes.md) |
| **Rebekka Aleida Biegel**, *Méthodes nouvelles pour l'enseignement des opérateurs radiotélégraphistes*, 1935. The same method in brief, and one for sending. | [English](1935-biegel/translated.pdf) · [French, searchable scan](1935-biegel/transcribed.pdf) · [summary](1935-biegel/summary.md) · [notes](1935-biegel/notes.md) |
| **Ludwig Koch**, *Arbeitspsychologische Untersuchung der Tätigkeit bei der Aufnahme von Morsezeichen, zugleich ein neues Anlernverfahren für Funker*, dissertation, Braunschweig, 1936. The origin of the "Koch method". | [English](1936-koch/translated.pdf) · [German, searchable scan](1936-koch/transcribed.pdf) · [summary](1936-koch/summary.md) · [notes](1936-koch/notes.md) |
| **Helen Peak**, *Koch's Method of Learning Code Reception*, 1942. Abstract of a small trial of Koch's method. | [searchable scan](1942-peak/transcribed.pdf) (English) · [summary](1942-peak/summary.md) · [notes](1942-peak/notes.md) |
| **Fred S. Keller**, *Studies in International Morse Code. I*, 1943. The code-voice method, used by the US Army. | [searchable scan](1943-keller/transcribed.pdf) (English) · [summary](1943-keller/summary.md) · [notes](1943-keller/notes.md) |
| **Donald W. Taylor**, *Learning Telegraphic Code*, 1943. Review of the research so far, including Koch, Biegel, and Lipmann. | [searchable scan](1943-taylor/transcribed.pdf) (English) · [summary](1943-taylor/summary.md) · [notes](1943-taylor/notes.md) |
| **Dael Wolfle** (ed.), *Human Factors in Military Efficiency*, 1946, the two chapters on radio operators. What the US learned about selection and training during the war. | [searchable scan](1946-wolfle/transcribed.pdf) (English) · [summary](1946-wolfle/summary.md) · [notes](1946-wolfle/notes.md) |

More about Koch's dissertation in [this blog post](https://qsantos.fr/2023/09/22/koch-dissertation-on-learning-morse-code/).

## In each folder

- `original.pdf` – the scan, unchanged
- `transcribed.md`, `transcribed.pdf` – the text as printed; the PDF is the scan with selectable text
- `translated.md`, `translated.pdf` – English translation, if the original is in another language; numbers in the margin of the PDF are the pages of the original
- `summary.md` – short summary in English
- `notes.md` – source, misprints, uncertain readings

Corrections go into the `.md` files; the PDFs are made from them.

## Other files

- [bibliography.md](bibliography.md) – annotated reading list
- [candidates.md](candidates.md) – other papers: what could be added, and what is only linked
- [references.md](references.md) – what some background documents say about Koch's surroundings (the documents themselves are not in the repository)

## Making the PDFs

    python3 tools/build_pdf.py                   # 1936-koch/transcribed.pdf
    python3 tools/build_single.py 1928-lipmann   # transcribed.pdf of any other paper
    python3 tools/typeset.py 1928-lipmann        # translated.pdf of any paper
    python3 tools/check_pdf.py 1928-lipmann      # words missing from transcribed.pdf

`build_pdf.py` is specific to Koch's scan, which has two print pages on each image. `build_single.py` is for scans that already have one; for a new paper, add its language and running heads to `PAPERS`, and its name to `TWO_COLUMNS` if it is printed that way.

The first two need Ghostscript, Tesseract, and the Python packages numpy, scipy, Pillow and pymupdf, plus `deu`, `eng` and `fra.traineddata` from [tessdata_best](https://github.com/tesseract-ocr/tessdata_best) in `tools/tessdata/` next to Tesseract's own `configs/` and `pdf.ttf`. `typeset.py` needs Pillow and [Typst](https://typst.app).
