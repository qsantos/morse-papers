# Notes — Morsh and Stannard (1947), *Studies in International Morse Code. II*

## Source

- **Text:** Joseph E. Morsh and A. F. B. Stannard, "Studies in International Morse Code. II. A Simplified Method of Determining Code Speed", *Canadian Journal of Psychology* 1 (1947), no. 2 (June), pp. 67–70.
- **Scan:** `original.pdf` holds the four pages of the article, cut from the [archive.org scan of the issue](https://archive.org/details/sim_canadian-journal-of-experimental-psychology_1947-06_1_2) ("Canadian Journal of Psychology 1947-06: Vol 1 Iss 2"; archive.org files the journal under its later name, so the identifier says "experimental"). Made from microfilm, one print page per PDF page; the print is clear, the edges of the facing pages and the dark film border show at the sides. Its embedded text was not used as a source.
- **Text on the pages that is not part of the article:** the foot of p. 70 holds a boxed "Notice" of the Canadian Psychological Association about binding the six volumes of its *Bulletin*. Left out. The article begins at the top of p. 67; the previous article (Liddy and Neal) ends on p. 66, which is not included.
- **Series:** six parts, all by Morsh & Stannard (part V with C. R. Graham), according to the journal's cumulative index for 1947–1961 (see `../1947-morsh-i/notes.md`). Part I announced this explanation: "This will be explained in a later article" (`../1947-morsh-i/transcribed.md`, p. 35). [Part VI](../1948-morsh-vi/summary.md) returns to speed calculation at length.
- **Date:** the issue is dated June 1947. The article gives no date of receipt.

## The authors

See `../1947-morsh-i/notes.md`: Joseph E. Morsh, B.A. British Columbia 1929, Ph.D. Johns Hopkins 1932, by 1949 professor at the University of Hawaii (CPA membership list, *Canadian Journal of Psychology* 3 (1949), p. 182; seen only in archive.org's OCR text); no dates of birth or death found. A. F. B. Stannard: nothing found. Affiliation: Canadian Army Operational Research Group detachment at the A-7 Canadian Signal(s) Training Centre, Barriefield, near Kingston (see `../1948-morsh/notes.md`).

## Copyright

Canadian work, published 1947. It is probably still protected in the United States until about the end of 2042 (95 years from publication, through the URAA restoration of foreign works). This is our inference, not legal advice; the authors' death dates are unknown. The scan and transcription are hosted on the decision of the repository's owner, who will take them down if this is wrong.

## Conventions

- Running heads and page numbers are left out. The title, the authors' names and the first word ("In") are in capitals or small capitals in print; they are given in ordinary letters.
- **The spacing diagram (p. 68)** has no number and no caption. It is given in a code block that keeps the columns: letters, dots and dashes (printed as dots and short hyphens), bauds per letter and, in brackets, bauds per space, then the dotted bracket marked "48 bauds". The horizontal positions are approximate; the crop `figures/fig-01.png` shows the original.
- **The formulas (pp. 69–70)** are printed as built-up fractions. They are written here on one line, as 960 / (…), with brackets added round each denominator that has more than one term; the brackets in "31 + (4 LS + GS)" are printed. Crops: `figures/fig-02.png` (p. 69) and `figures/fig-03.png` (p. 70, including the inline fractions 5/3 and 3/17 of the text).
- The italic sentence on p. 69 ("Regardless of material, …") is italic in print.

## Misprints in the original

None found that need `[sic]`.

## Uncertain readings and oddities

- **"speeds" (p. 69, first line but one):** the second *e* lacks its crossbar and looks like a *c* ("specds"), even at 900 dpi. Read as damaged type, not as a misprint.
- **30.67 bauds (p. 68):** five characters of 6.124 bauds make 30.62, not 30.67 (our calculation). The text is not changed.
- **LS = 12, GS = 17 (p. 69):** this gives 10 words per minute as stated (31 + 48 + 17 = 96 bauds), but the ratio 12:17 is about 3:4.25, not 3:5. The rule of p. 70 would give LS ≈ 11.5 and GS ≈ 19.1 bauds (our calculation). The article does not say why 12 and 17 were chosen; "as nearly as possible" (p. 69) may refer to limits of the tape, which are not explained.
- **The standard words (p. 68):** "Paris" (31 bauds of characters + 4 × 3 + 5) and "Boise", "pride" and "worn" with a seven-baud group space (29, 29 and 32 bauds of characters, with three or four letter spaces) all come to 48 bauds (our calculation for "pride" and "worn", which the diagram does not show).
- **The tape rate:** "480 feed holes … per minute" (p. 68) is equated with 960 bauds per minute (p. 69), i.e. two bauds per feed hole. At 960 bauds per minute one baud lasts 62.5 ms (our calculation). Part I says "480 centerholes" for the same thing.
- **The word space:** the article says the British and Canadian armies and commercial telegraphy used five bauds between words, the United States seven (p. 67). Koch gives only the international rules for dot, dash, the gap inside a character and the gap after a character (one dash) (`1936-koch/translated.md`, p. 5), not the gap between words.
- **Christ's report (p. 68):** the University of Chicago Radio Training School, *First Annual Report*, 1 November 1943, pp. 35–61. Not looked for.
- **No reference to Koch.**

## How it was checked

- Transcribed by eye from page images at 300 dpi, with a zoom at 900 dpi on "speeds" and the affiliation; then compared word by word with a fresh OCR (tesseract, English). Every difference was an OCR error (mostly in the diagram and the formulas, which the OCR garbles), a running head, the boxed notice, a footnote marker, or a hyphen at a line end.
- The diagram and the formulas were read again from the crops; all their sums were recomputed (11 + 5 + 7 + 3 + 5 = 31; 9 + 11 + 3 + 5 + 1 = 29; 31 + 12 + 5 = 48 = 29 + 12 + 7; 960/48 = 20; 960/96 = 10; 4 + 5/3 = 17/3).
- Other numbers checked against the image: 140 pounds; seventeen, twenty-two; 400,000 words; 4.16 letters; seven bauds; 6.124 bauds; 30.67 bauds; 480 feed holes; 960 bauds; four words per minute.
