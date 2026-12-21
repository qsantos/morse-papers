# Notes on Koch 1936

## Source

`original.pdf` is the scan that has circulated online since 2008, an unchanged copy of [`KochDissertation.pdf`](https://archive.org/download/morse-code-teaching-research/KochDissertation.pdf) in the archive.org collection "morse-code-teaching-research": 37 spreads of the offprint from *Zeitschrift für angewandte Psychologie und Charakterkunde*, vol. 50, nos. 1 and 2 (1936), pp. 1–70, with the dissertation's title page and an unnumbered page for the curriculum vitae (counted here as p. 71). No better scan was found, and no printed copy was on sale in December 2026 on ZVAB, AbeBooks or Booklooker.

## Files

- `transcribed.pdf` – the scan, cut into single pages and straightened, with page numbers and bookmarks. The selectable text is the checked transcription, placed on the printed words: 99.4 % of the words are found on their page, against 92.4 % with plain OCR; the rest are mostly words split across two pages. Numbers inside the figures, some formula parts and the library stamp are not selectable.
- `transcribed.md` – the German text, transcribed page by page and compared with OCR and with the transcription of 2023. Where two of the three disagreed, an enlargement of the scan decided. It keeps the original's misprints.
- `translated.md`, `translated.pdf` – English translation, checked paragraph by paragraph against the German. The PDF is made from the Markdown.
- `summary.md` – summary in English.
- `figures/` – figures cropped from the scan, for the translation.

## The author

Ludwig Koch was born in Kassel on 17 January 1901, according to the curriculum vitae on p. 71. No date of death was found. He is not [Ludwig Koch the sound recordist](https://en.wikipedia.org/wiki/Ludwig_Koch_(sound_recordist)), who was born in Frankfurt in 1881 and fled to Britain in 1936.

## Who made this

Transcription and translation are by Claude (Anthropic). No professional translator has reviewed them.

## Misprints in the original

The transcription keeps these, most of them marked `[sic]`; the translation gives the evident sense.

p. 5 *dreifach Punktlänge* · p. 19 *zusammendrängt* · p. 20 *möglichst einzuschalten* (surely *einzuhalten*) · p. 31 *so hoch geworden, das* · p. 31 *Plauteauzeit*, and *Das Plauteau* in the footnote · p. 38 *Überlegenheit der Verfahrens* · p. 52 *die notwendige Verteilungen* · p. 59 *stetzt* · p. 62 *zu erklicken* · p. 56, two practice groups with a letter not yet introduced (*dflkc*, *yckfb*).

References vary within the original: Biegel's journal is *PsychotZ* (p. 4) and *PsychotechnZ* (elsewhere), Lipmann's series *SchPsBeruf* (p. 60) and *SchrPs Beruf* (p. 70), Jost's journal *ZPsychol* (p. 51) and *ZPs* (p. 70). Lipmann's title has *psychische Eignung* on p. 60 and *psychologische Eignung* on p. 70; Buss's has *Muttersprachliche Gestalten* on p. 6 and *Muttersprachliches Gestalten* on pp. 17 and 70. Giese's *Methoden der Wirtschaftspsychologie*, cited on pp. 31 and 59, is missing from the list of references.

## Uncertain readings

- **p. 57, `nnogc`:** the last letter could be *e*. In that small type, c and e are hard to tell apart.
- **p. 12, Fig. 1:** the reduction is read as ½. The fraction itself is blurred, but the scale of the axes agrees with Fig. 9, which clearly says ½.
- **p. 24, Table 1:** the gaps in the individual forms were measured: about 13 pixels normally, 23 to 32 where the operator separates two parts.

## Two orders of letters

Koch prints two, and they are easily confused.

- **p. 56, "training experiment":** L F C K R P X Y Q D B G A N Z U V W J H S I E O M T. It has J and no CH. P, X, Y and Q, the letters he found hard, come 6th to 9th, as he recommends on p. 47 (in or just after the first third). 238 of the 240 practice groups use only letters already introduced, which confirms the reading.
- **p. 57, "training course I":** H F A B G C D E CH L K I O T M P Q R S N U W V Y X Z. It has CH and no J. According to p. 55, both courses of Fig. 11 used it, the two-tone and the one-tone course. It places the hard letters late, against his own later advice.

## Corrections to the version of 2023

The `.fodt` files that this repository held before (see its git history) were corrected OCR and a machine translation. Besides some 160 misread words and the missing footnote on p. 44, four numbers were wrong, in both languages:

| p. | 2023 | print |
|---|---|---|
| 4 | 125 words in **6** minutes | **5** minutes |
| 14 | gap d is 3 to **4.6** times b | **4.5** times |
| 65 | switch-over at about **30** char/min | **50** char/min |
| 70 | Biegel 1932, vol. **8** | vol. **7** |

They also called subject IV "she". The German pronoun only follows the grammatical gender of *die Versuchsperson*; Koch does not say who the subject was. Biegel, on the other hand, really is "she" in Koch's text (p. 65).
