# Notes — Morsh and Stannard (1948), *Studies in International Morse Code. VI*

## Source

- **Text:** Joseph E. Morsh and A. F. B. Stannard, "Studies in International Morse Code. VI. Speed Calculations for International Morse Code", *Canadian Journal of Psychology* 2 (1948), no. 2 (June), pp. 62–70.
- **Scan:** `original.pdf` holds the nine pages of the article, copied unchanged, one print page each, from the [archive.org scan of the issue](https://archive.org/details/sim_canadian-journal-of-experimental-psychology_1948-06_2_2) ("Canadian Journal of Psychology 1948-06: Vol 2 Iss 2"; archive.org files the journal under its later name). Made from microfilm; the print is clear, the figure less so (its small lettering is blurred). The edge of the facing page shows at the side of most pages; those cut-off words are not part of the article. Its embedded text was not used as a source.
- **Series:** the cumulative index of the journal for 1947–1961 (archive.org, `sim_canadian-journal-of-experimental-psychology_1947-1961_1-15_cumulative-index`; seen only in its OCR text) lists the whole series under Morsh and Stannard: I. The Vimy code letter test, vol. I, p. 34; II. A simplified method of determining code speed, I, 67; III. Retention of training by Morse code operators, I, 141; IV. "Codent" — signal training selection test, I, 205; V. The Vimy adaptation of the code-voice method, II, 42 (with C. R. Graham); VI. Speed calculations for International Morse Code, II, 62. No later part was found in the 1948–49 issues. Part I has a footnote: "This is the first of a series of five papers"; so this sixth part was perhaps not planned at the time (our inference).
- **Relation to part II:** part II (1947) already sets out the same rule: speed in "Paris" words per minute depends only on the spaces; characters keyed at 20 words per minute; WPM = 960 / (31 + 4 LS + GS). Part VI repeats it and adds the 1:3:7 case and the words BOISE and WORN, the keying-speed formulas (3) and (4), the reasoning about "intervals of decision" (p. 65), and the method of estimating speed by a timed character count (equations 5–8, Fig. 1).
- **Date:** the issue is dated June 1948. No date of receipt is printed. The example text (p. 69) mentions "March 1945".

## The authors

- **Joseph E. Morsh.** No dates of birth or death found. The membership list of the Canadian Psychological Association, *Canadian Journal of Psychology* 3 (1949), no. 3, p. 182 (seen only in the archive.org OCR text), has: "Morsh, Joseph E., B.A. (British Columbia) 1929, Ph.D. (Hopkins) 1932. Professor, Dept. of Psychology, University of Hawaii". For the later US Air Force researcher of the same name, see `../1948-morsh/notes.md`.
- **A. F. B. Stannard.** Nothing found.
- **Affiliation:** "CAORG Det., A-7 C.S.T.C." as in part V (see `../1948-morsh/notes.md`). This article spells the centre out on p. 62: "the Canadian Signals Training Centre", which settles the "Signal"/"Signals" question left open there.

## Copyright

Canadian work, published 1948. It is probably still protected in the United States until about the end of 2043 (95 years from publication, through the URAA restoration of foreign works). This is our inference, not legal advice; the authors' death dates are unknown. The scan and transcription are hosted on the decision of the repository's owner, as for part V, who will take them down if this is wrong.

## Conventions

- Running heads and page numbers are left out. Running heads as printed: p. 62 none (page number at the foot); even pages 64, 66, 68, 70: "64 JOSEPH E. MORSH AND A. F. B. STANNARD [Vol. 2, No. 2"; odd pages 63, 65, 67, 69: "1948] STUDIES IN INTERNATIONAL MORSE CODE 63".
- Small capitals (the subtitle, "and" in the author line, the first word "It", the heading "Conclusions") are given in ordinary letters.
- Built-up formulas are written on one line; square brackets in them are ours and show numerator and denominator. "x" (in running text and some formulas) and "×" (in others) are kept as printed. Rows of leader dots are shortened to " …… ".
- The four diagrams of code signals (pp. 62–64) are given in code blocks, with the dots and dashes as short and long bars as printed, and also as crops in `figures/`. The block of formulas leading to Equation (5) (p. 67) is also cropped (`figures/equation-5.png`) because of the misprint below.
- Fig. 1 interrupts paragraph (c) on p. 69 and is placed after it. The description and read-off values are ours; `figures/fig-01.png` is a crop from the scan.
- Divided words: "word-per-minute" (pp. 65, 67) and "letter- and group-space" (p. 65) keep the hyphen; "trans-mission", "equip-ment" etc. are joined.

## Misprints in the original (kept, marked `[sic]`)

| Page | Printed | Should be |
|---|---|---|
| 67 | Bauds in the spaces of PARIS …… Bc | … Bs (Bc is already the cipher characters; Bs is used in all the formulas) |
| 67 | words per minute = 960 / [4800 / [CPM − C]] (the lower fraction bar runs under the whole of "CPM − C") | 960 / [4800/CPM − C], as follows from the line before; only this form agrees with equations (6)–(8) and with Fig. 1 (our check, below) |
| 67 | C = O | C = 0 (the capital letter, round and as wide as the C, not the narrower digit of "4800") |
| 68 | occurence | occurrence |

## Uncertain readings and oddities

- **p. 62, author line:** "A. F. B.. STANNARD" shows a second, smaller dot after "B."; read as a speck.
- **Fig. 1, labels at the right:** read as "10%N" … "90%N"; the last letter is blurred and may be another letter or a symbol. The thin curves are not explained beyond "number percentage departure curves" (p. 69), and we could not work out how they were computed (see below).
- **Equation (8):** 87/240 = .3625, printed .363 (rounded up); (6) and (7) round correctly.

## Calculations checked (our calculations)

- **Baud counts:** F = 9 and X = 11 bauds; the characters of PARIS = 11 + 5 + 7 + 3 + 5 = 31; with 4 letter spaces of 3 and a group space of 5, 48 bauds; with 7, 50. BOISE = 9 + 11 + 3 + 5 + 1 = 29, plus 4 × 3 + 7 = 19 of space; WORN = 9 + 11 + 7 + 5 = 32, plus 3 × 3 + 7 = 16; both 48. All correct.
- **Speeds:** 60/48 = 1.25; 16 × 1.25 = 20; 20 × 48 = 960; 960/50 = 19.2, so indeed no whole number of 1:3:7 PARIS words fits in a minute (p. 65). Equation (4) is (48 × WPM − 1)/2 = 24 × WPM − ½, a fair approximation.
- **The constants C:** the mean letter A–Z is 8.23 bauds long (dots, dashes and the spaces inside the character), so a 5-letter group has 41.15 bauds and C = 10.15; the mean digit is 14 bauds, 70 a group, C = 39.00; all 36 characters average 9.83, 49.17 a group, C = 18.17. Adding the 17 bauds of space gives 58.15, 87.00 and 66.17, as printed (p. 68). All correct. Plain language: 31 bauds a word, "more than double" for number cipher (70) is right.
- **Equations (6)–(8):** 66.17/240 = .2757, 58.15/240 = .2423, 87/240 = .3625; printed .276, .242, .363.
- **Equation (5)** in the corrected form 960 / (4800/CPM − C) reaches 20 WPM at 72.5, 82.5 and 55.2 characters a minute for the three ciphers, where equations (6)–(8) also give 20; these are where the curves of Fig. 1 bend. As printed it would give (CPM − C)/5, which does not join (6)–(8).
- **The example (p. 69):** 95 characters and 16 digits, counted again: correct; 16/95 = 16.84%; 95 × 60/100 = 57. The 12.1 WPM read from the figure cannot be checked exactly, as the thin curves are not defined. With Equation (5): plain language alone would give 11.4 WPM; C taken as 16.8% of 39 gives 12.4; the actual baud content of the example text (693 bauds in 95 characters, i.e. C = 5.47) gives 12.2. So 12.1 is close, within what can be read from the graph.
- **Fig. 1:** the heavy curves agree with the equations where we read them (e.g. number cipher at 50 characters a minute: 16.8 WPM by Equation (5), about 17 on the graph; at 100: 36.25 and about 36). The thin curves end at the right edge at about 21, 22, 23, 24½, 26, 27½, 29, 31 and 33½ WPM; a straight interpolation of C between plain language and number cipher would give 21.6, 23.3, 24.9, 26.5, 28.1, 29.8, 31.4, 33.0 and 34.6. The readings are rough, but the thin curves seem to follow some other rule, which the article does not give.

## How it was checked

- Transcribed by eye from page images at 300 dpi, with zooms at 500–900 dpi on the author line, the formulas on p. 67 and the figure; then compared word by word with a fresh OCR (tesseract, English). Every difference was an OCR error (mostly in the formulas and the figure), a running head, or a cut-off word of the facing page.
- All numbers and formulas were checked against the image a second time, and recomputed (above).
