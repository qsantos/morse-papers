# Notes — Keller and Taubman (1943), *Studies in International Morse Code. 2*

## Source

- **Text:** Fred S. Keller and Robert E. Taubman, "Studies in International Morse Code. 2. Errors Made in Code Reception", *Journal of Applied Psychology* 27 (1943), no. 6 (December), pp. 504–509. The title, authors and pages are as printed; volume, issue and date as in the archive.org record. The part number is printed as an Arabic "2." in the title; Part III cites it as "II".
- **Scan:** `original.pdf` holds the six pages of the article, copied unchanged from the [archive.org scan of the issue](https://archive.org/details/sim_journal-of-applied-psychology_1943-12_27_6) (pages 30–35 of 79), one print page each, greyscale, 400 dpi, made from microfilm. Clear and complete. The reverse side shows through faintly, and the edge of the facing page shows at the right of p. 508. The first page begins with the title and the last ends with the "Received" line; no text of the neighbouring articles is included. Its embedded text was not used as a source.
- **The authors:**
  - Fred Simmons Keller, 2 January 1899 – 2 February 1996, Columbia University ([Wikipedia](https://en.wikipedia.org/wiki/Fred_S._Keller)).
  - Robert E. Taubman: we found no dates. Part I calls him "a graduate student in psychology at Columbia" (Keller 1943, p. 407, footnote 1). An R. E. Taubman later published "Studies in Judged Number: I. The Judgment of Auditory Number", *Journal of General Psychology* 43 (1950), pp. 167–194 ([Scilit](https://scilit.com/publications/42fc87afa0a4c152eee5499625c223a7)), probably the same man *(inference)*.
- **Date:** received on 1 June 1943, the same day as Part I, and printed six months later. The classes are not dated; presumably the college year 1942–43, as in Part I *(inference)*.
- **Rights:** a United States journal of 1943. [Penn's list of periodical renewals](https://onlinebooks.library.upenn.edu/cce/firstperiod.html) finds no renewal for the *Journal of Applied Psychology* before 1963, so the article is probably in the US public domain *(inference; see `candidates.md`)*. Keller died in 1996; Taubman's dates are unknown.

## Conventions

- Running heads and page numbers are left out. The first page has no running head; the running heads are "Studies in International Morse Code. 2" (odd pages) and "Fred S. Keller and Robert E. Taubman" (even pages).
- Table 1 interrupts a paragraph on p. 505, and Table 3, which fills the top of p. 508, one that runs from p. 507; both are placed after their paragraphs. Table 4 opens p. 509.
- **Table 1** is printed in two halves side by side, as here.
- **Tables 2 and 3** are hand-lettered grids. The labels stand at both ends of each row and at the top and bottom of each column; they are given once. Rows are the signals presented, in the order of Table 1. In Table 2 the columns are ranks 1 to 36; in Table 3 they are the responses written, A–Z, 1–9, Ø.
- **Table 4** is printed in two columns: the 17 signals P to 6 on the left, the 19 from K to E on the right. Long entries (P, W) run on to a second line in print; here each signal is one cell, so the left and right columns no longer line up as in print.
- Quotation marks are straight; "Ø" is the slashed zero, as printed.

## Misprints in the original

None found in the text. For the tables, see below.

## Uncertain readings and oddities

- **Table 2, the Ø row adds up to 51,** not 50; every other row adds up to 50, the number of students. A faint mark in the Ø row at rank 21 looks like a smudge and was not counted; counting it would make 52. One entry in the row is probably wrong, but we cannot tell which.
- **Table 2, the columns** do not add up to 50 (they range from 22 to 82). This is not an error: a student who made the same number of errors on several characters gave them tied ranks, and the authors seem to have entered such ties at the same rank *(inference)*.
- **Table 3 against Table 4.** Every confusion of Table 3 above Table 4's thresholds (20 or more from P to 5, 10 or more from V to E) is listed in Table 4 with the same number, with two exceptions:
  - D → W is 28 in Table 3 and 26 in Table 4. The hand-lettered digit is thick; 28 is the likelier reading of the grid.
  - I → A (19) is missing from Table 4's line for I, although 19 is above the threshold of 10. The cell is clear.
- **Table 3, uncertain cells:** J → 1 reads 94, but a stroke runs through the figure; Table 4 also gives 94. 7 → Z looks like "33" but Table 4 gives 35, and the hand-lettered 5 elsewhere resembles a 3; we give 35.
- **Table 3, threshold:** the text says confusions "less than five in number are not recorded" (p. 507); the grid has many entries of exactly 5. Part III says "greater than five" (p. 259), which the grid contradicts.
- **"with only a larger number"** (p. 508) is as printed; the sense requires "with a larger number".
- **Word divided at a line end:** "radio-operator" (p. 509) keeps the hyphen, as an adjective before a noun.
- **What "errors and omissions" count:** only the first run of each 50-minute period before mastery was scored (p. 505), so Table 1 counts errors in roughly one run in three or four.

## How it was checked

- Transcribed by eye from enlarged page images (400 dpi and zooms of 2 to 4 times), then compared word by word with a fresh OCR (tesseract, English, `--psm 3`). Every difference in the text was an OCR error (± read as + or 4, Ø as © or 0, "V" as "VY", "times" as "tiraes"), a running head, or a word divided across lines or pages. The OCR could not read the hand-lettered Tables 2 and 3.
- Tables 2 and 3 were read row by row from strips at 2 to 3 times enlargement, with the column labels pasted above each strip.
- Checks (our calculations):
  - Table 1 adds up to 16,135 errors and omissions.
  - Table 2: row sums as above. The text's example (P first for ten students, second for six, third for four, p. 506) matches the grid.
  - Table 3: 400 non-empty cells, 7,159 substitutions in all (only cells of 5 or more). Part III counts the cells of Table 3 by group of nine characters as 153, 120, 83 and 44 cases, 400 in all; our counts are the same for every group. It also gives P as confused with 18 other signals and J with 23; so do our counts.
  - Table 3 against Table 4 as above, by script.
  - Spragg's correlation: +.91 with the letters of Table 1 (p. 507). Our recomputation from Spragg's published order gives the same (see `1943-spragg/notes.md`).
