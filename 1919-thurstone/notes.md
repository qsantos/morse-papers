# Notes — Thurstone (1919), *Mental Tests for Prospective Telegraphers*

## Source

- **Text:** L. L. Thurstone, "Mental Tests for Prospective Telegraphers, a Study of the Diagnostic Value of Mental Tests for Predicting Ability to Learn Telegraphy", *Journal of Applied Psychology* 3 (1919), no. 2 (June), pp. 110–117. Taylor (1943) cites it as pp. 110–118 (`1943-taylor/transcribed.md`, reference 22); p. 118 is the first page of the next article (Grace Arthur and Herbert Woodrow, "An Absolute Intelligence Scale"), so the article ends on p. 117.
- **Scan:** `original.pdf` holds the eight pages of the article from the [archive.org scan of the issue](https://archive.org/details/sim_journal-of-applied-psychology_1919-06_3_2) (file `sim_journal-of-applied-psychology_1919-06_3_2.pdf`, pdf pages 10–17), one print page each, copied without re-encoding. The scan, made from microfilm, is clear; some letters are speckled. Its embedded text was not used as a source.
- **The author:** Louis Leon Thurstone, 29 May 1887 – 29 September 1955 (Chapel Hill, North Carolina), American psychologist, later known for factor analysis ([Wikipedia](https://en.wikipedia.org/wiki/Louis_Leon_Thurstone); [Wikidata Q914054](https://www.wikidata.org/wiki/Q914054), which also has 30 September from another source). In 1919 he was at the Carnegie Institute of Technology, Pittsburgh, as the byline says.
- **Date:** the course opened on 19 November 1917; the report "is written in March, 1918" (p. 110); published June 1919. A short version was read at the American Psychological Association in December 1918 and printed as an abstract (`1919-thurstone-2/`).
- **Rights (record only):** published in the United States in 1919, so in the public domain in the US (works published before 1931). The author died in 1955; where the term is the author's life plus 70 years, the text is out of copyright from 1 January 2026.

## Conventions

- Running heads ("Thurstone" on even pages, "Mental Tests for Prospective Telegraphers" on odd pages) and page numbers are left out.
- Section headings in capitals (I. SUBJECTS etc.) are given in ordinary type. The numbered list of tests (p. 111) and the list of partial correlations (p. 117) are given one item per paragraph.
- The partial and multiple correlation coefficients are printed as a small raised "r" (or "R") with subscripts, e.g. "r₁₂ ₍₃₄₅₆₎"; they are given with Unicode subscripts. The heavy "=" of the print is a plain "=".
- The ± sign is printed with varying spaces and is given as " ± ". A minus printed as a dash (p. 111, "—0.09") is given as "−".
- Figures 1 and 2 fill pp. 115 and 116 and have no caption besides "Fig. 1" and "Fig. 2". Both are drawn turned on their side, with receiving speed running down the page. The descriptions, counts and values read from them are ours; `figures/` holds crops from the scan.

## Misprints in the original

None marked. See the oddities below.

## Uncertain readings and oddities

- **p. 112, "+0.48 ± 0.06":** the ± is damaged in print and looks like "+|"; the same value is printed with a clean ± on p. 114.
- **How many men?** The paper speaks of 165 men (p. 110) but gives *n* only once (158, for schooling, p. 111). The group sizes implied elsewhere differ (our calculation): the lowest 20% on the Opposites Test are 23 men (a group of about 115), the lowest 20% on the Directions Test 33 men (about 165), the lowest 10% on the Analogies Test 17 men (about 170). Only those who entered in November and December took the tests (p. 111).
- **Fig. 2 has 83 dots** (our count). Computed from the dots, with each column taken at its middle, the correlation between errors and speed is −0.48, which matches the printed +0.48 (the sign is turned because the score is the number of errors). So the rhythm correlation probably rests on these 83 men, about half of the 165. This is our inference.
- **Fig. 1:** the black dots (men who failed two or more tests) number 36, mean speed about 3.8 words per minute. The frequency polygon of the whole group, read from the drawing, adds up to about 146 men with a mean of about 6.2 words per minute (text: 6.4); the others thus average about 7.0 (all our calculations, ±1 man per row). The dots end at 11 words per minute; the polygon has a second, smaller mode at 12. The text calls this bimodality "probably significant" (p. 117) without a test.
- **"Eight" and "seven" tests:** the list on p. 111 has eight tests (Rhythm, Opposites, Analogies, Gordon Directions, Trabue Completion, Spelling, Arithmetic, Sentence). The seven of Fig. 1 (p. 114) include "Sentence Completion" and "Number Completion", which are not named so in the list; presumably the Trabue (sentence) completion and the arithmetic test, but the paper does not say. Taylor (1943, p. 477) counts seven intelligence tests besides the rhythm test.
- **"Fourth order coefficients" (p. 117):** partial correlations of each of the five tests with speed, the other four held constant. That four of the five are small shows how much the tests overlap.
- **Differences from the abstract (`1919-thurstone-2/`):** the abstract gives .49 for the rhythm test (here .48), says the prediction was "noticeably raised" by adding the intelligence tests (here: "not noticeably raised", p. 117), "Class IA" (here "Class I"), and "sixth grade" (here eleven men who had not finished "the eight grades", p. 111).
- **Not available:** Thurstone's *Handbook for Teachers of the Telegraphic Code* (Federal Board for Vocational Education, Bulletin No. 16), which describes the speed tests, was not found on archive.org in a quick search.
- **No reference to any other study,** nor to Morse teaching methods.

## How it was checked

- Transcribed by eye from page images rendered at 300 dpi, then compared word by word with a fresh OCR (tesseract, English). Every difference was an OCR error, a running head, or a word divided across lines; the subscripts were read from enlargements. Italics were checked by eye only.
- The dots of both figures were counted on enlargements, row by row and column by column; the correlation from Fig. 2 was recomputed with a short script.
