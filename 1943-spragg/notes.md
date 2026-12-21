# Notes — Spragg (1943), *The Relative Difficulty of Morse Code Alphabet Characters Learned by the Whole Method*

## Source

- **Text:** S. D. S. Spragg, "The Relative Difficulty of Morse Code Alphabet Characters Learned by the Whole Method", *Journal of Experimental Psychology* 33 (1943), no. 2 (August), pp. 108–114.
- **Scan:** `original.pdf` holds the seven pages of the article, cut unchanged from the [archive.org scan of the issue](https://archive.org/details/sim_journal-of-experimental-psychology-general_1943-08_33_2) (pages 32–38 of the issue PDF), one print page per PDF page. The scan was made from microfilm, in greyscale, at about 400 dpi; the print is clear. The edges of the neighbouring pages and a microfilm stamp ("XUM") show in the margins. Its embedded text was not used as a source.
- **Neighbouring articles:** the article begins at the top of p. 108 (Kendon R. Smith's article on bone conduction ends on p. 107) and ends on p. 114, below which the page is blank. Seward's article (`1943-seward/`) begins on p. 115.
- **The author:** S. D. S. Spragg, of Queens College (New York), as printed. His full names and dates were not found. An S. D. S. Spragg is co-author of "The Rochester generalized tracking apparatus" (Naval Training Devices Center report, 1956) and of other tracking studies of the 1950s (seen only as a search-engine extract of a reference list), so he probably later worked on engineering psychology at the University of Rochester *(inference)*.
- **Date:** "Manuscript received May 25, 1943". The subjects came from a Fall 1942 and a Spring 1943 class (p. 111). Footnote 3, on Taylor's review (July 1943), was added after the paper was written, as it says.

## Copyright

American work, published 1943 in a journal of the American Psychological Association. [Penn's list of periodical renewals](https://onlinebooks.library.upenn.edu/cce/firstperiod.html) shows no renewals before 1963 for the *Journal of Experimental Psychology*, so the article is probably in the public domain in the United States *(inference, as for `1943-reed/`)*. In the EU the rule of the shorter term would make it free too, Germany perhaps excepted *(inference)*. Not legal advice; hosting is the repository owner's decision.

## Conventions

- Running heads and page numbers are left out. The running heads are "S. D. S. SPRAGG" on the even pages (110, 112, 114) and "MORSE CODE ALPHABET CHARACTERS" on the odd pages (109, 111, 113); p. 108 has none (its page number is at the foot).
- The section "Method" (p. 109) is printed in smaller type; this is not shown. Headings in small capitals are given in ordinary letters.
- Fig. 1 interrupts a paragraph on p. 110 ("It will be noted …" continues it without indent) and is placed after it. Table I fills the top of p. 111 inside a paragraph that begins on p. 110; it is placed after that paragraph.
- In Table I, the code characters are printed as dots and dashes; they are given as "·" and "–" with spaces. The spanning heading "Most Frequently Substituted Letters" is repeated in the first column it covers.
- The two lists of groups (p. 113) are given as lines with hard breaks. Numbered references are escaped (`1\.`).
- The description of Fig. 1 and the values read off it are ours. `figures/` holds a crop from the scan.

## Misprints in the original (kept, marked `[sic]`)

| Page | Printed | Should be |
|---|---|---|
| 108 | obviouslydifficult | obviously difficult |

## Uncertain readings and oddities

- **Table I adds up** *(our calculation)*: in every row, errors = omissions + substitutions; the columns total 8895 errors, 4290 omissions and 4605 substitutions, as stated (p. 112; 4605/8895 = 51.8%, printed "52 percent"). The mean substitution share is 49.6% for the 15 hardest and 62.9% for the 11 easiest characters (printed 50 and 63, p. 112). A (183 errors) is less than half of R (370), as stated (p. 111). Every code character in the table is correct.
- **The classification of confusions (pp. 112–113) checks out** against the table *(our check)*: the first substitute differs only in the last element for 16 letters (W, P, Y, X, Q, J, U, C, Z, D, R, B, A, V, M, I), including the six hardest and 14 of the first 18; all-dot/all-dash for 4 (S, O, T, E); reversal for 3 (F/L, G/W, N/A); other for 3 (L/Z, K/R, H/S).
- **"Trials"** (p. 110) are lessons of 100 characters; three were given per class meeting, three meetings a week. So the mean of 14 lessons is about five class meetings *(our calculation)*. The length of a meeting is not given.
- **Selection:** only the 19 students who reached the criterion (at most 5 errors in 100) before the class moved on to 5 words per minute are analysed, "the top 65–70 percent" (p. 109). The class therefore had roughly 27–29 students over the two terms *(our calculation)*.
- **The ± values** (+.94 ± .02, +.91 ± .02) are presumably probable errors, as usual at the time *(inference)*; the paper does not say.
- **Keller and Taubman (reference 2),** "to appear", was published as "Studies in International Morse Code. 2. Errors Made in Code Reception", *Journal of Applied Psychology* 27 (1943), from p. 504 on (read from the scan in `1943-keller-taubman/original.pdf`). Its Table 1 ranks 36 characters; with the digits left out, our rank correlation with Spragg's order is +.91, the value Spragg gives (p. 112). Keller and Taubman in turn discuss Spragg's 50% and 63% figures.
- **Gardiner-Levering** and **audio-oscillator** (p. 109) are divided at line ends; the hyphens are kept as parts of the words (Keller and Taubman print "Audio-oscillator" within a line).
- **No reference to Koch** or to any German work. Besides Keller, the only code study cited is Taylor's review (footnote 3).

## How it was checked

- Transcribed by eye from page images at 400 dpi (Table I and doubtful words enlarged to 500–600 dpi), then compared word by word with a fresh OCR (tesseract, English, `--psm 3`) by a small script that ignores case, punctuation and hyphenation. Every difference was an OCR error (e.g. "a prior:", "Tausman", "8s" for "S."), a running head, the moved footnotes, or text in Table I and Fig. 1, which were checked against the image directly.
- Table I was read twice against an enlarged image and recomputed (see above). The plotted points of Fig. 1 were read from pixel positions against the scale (10 errors = 108 pixels in the displayed image), rounded to the nearest half error.
