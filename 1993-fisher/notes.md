# Notes — Fisher and Townsend (1993), *Models of Morse Code Skill Acquisition: Simulation and Analysis*

## Source

- **Text:** Donald L. Fisher and James T. Townsend, *Models of Morse Code Skill Acquisition: Simulation and Analysis*, ARI Research Product 93-04, U.S. Army Research Institute for the Behavioral and Social Sciences (Automated Instructional Systems Technical Area, Training Systems Research Division), Alexandria, Virginia, February 1993. Research accomplished under contract DAAL03-91-C-0034 through Battelle Memorial Institute, Inc., Research Triangle Park, North Carolina. DTIC accession number AD-A263 554.
- **Scan:** `original.pdf` holds all 110 pages of the [archive.org copy](https://archive.org/details/DTIC_ADA263554) of the DTIC scan. It is a typed report (proportional type for the text; a monospaced typewriter face for the matrices of Appendix B and the program listing of Appendix C), scanned at 300 dpi in black and white (1-bit). The pages are clean apart from a few damaged characters, mostly in Appendices B and C. Its embedded text is OCR and was not used as a source.
- **Pages:** cover and notices page (unnumbered), report documentation page (i), title page (iii), foreword (v), executive summary (vii–viii), contents (ix), body (1–42), references (43–44), Appendix A (A-1 to A-3: the parameters of the model), Appendix B (B-1 to B-10: the error and latency confusion matrices), Appendix C (C-1 to C-45: the FORTRAN program). Pages ii, iv and vi are not in the scan; they were presumably blank *(inference)*. There are no lists of tables or figures. The form's page count, 110, is the number of pages in the scan.
- **Pages printed sideways:** none. All pages, including the matrices and the listing, are upright.
- **Marks added by DTIC** (described in brackets, not transcribed as text): on the cover the accession number "AD-A263 554" with a bar code, a "DTIC ELECTE MAY 0 4 1993" stamp, the number "93-09363" with a bar code, handwritten marks and a partly illegible stamped number; on the foreword page a faint "DTIC QUALITY INSPECTED 5" stamp and an "Accession For" slip.

## The authors

- Donald L. Fisher, University of Massachusetts, and James T. Townsend, Indiana University (title page, form block 6). The comment at the head of the program says that it was written by Fisher on the VAX of the University of Massachusetts College of Engineering for Dr. Robert Wisher (p. C-1). The report builds on Fisher's own method of Order-of-Processing (OP) diagrams (Fisher and Goldstein, 1983; Goldstein and Fisher, 1991) and on Townsend's analyses of simple two-node queues (Townsend, 1990, cited as in preparation).
- Robert A. Wisher of ARI was the Contracting Officer's Representative (form block 11) and, with Mark A. Sabol, the technical reviewer (notices page). Wisher, Kern and Sabol's 1990 cognitive process model, which this report quantifies, is the unpublished ARI research plan also cited by Knapp and Hagerdon (`1990-knapp-time/transcribed.md`) and Kern (`1993-kern`).
- Nothing more about the authors was looked up.

## Date

- Report dated February 1993; the form gives it as "Final", covering June 1991 to December 1991 (block 3). The program says "WRITTEN 8/19/91" and "MOST RECENT UPDATE: 11/21/91 (APPROXIMATE)" (p. C-1). The data from 19 Fort Devens students are not dated.

## Rights

- The report was written by university researchers under contract (through Battelle Memorial Institute) for the U.S. Army Research Institute, not by federal employees, so it is not certain that it is a "work of the United States Government" in the sense of 17 U.S.C. §105 *(our reading)*.
- The cover and form block 12a say "Approved for public release; distribution is unlimited", and DTIC distributes it freely. The notices page says only that the report "is not to be construed as an official Department of the Army position" and may be destroyed when no longer needed; there is no copyright notice.

## Conventions

- Page markers use the report's own numbers; the cover and notices page are marked `[[cover | pdf p.1]]` and `[[notices page | pdf p.2]]`. The appendix pages are labelled as printed, "A-1" etc. (printed with spaces, "A - 1").
- The report documentation page (Standard Form 298) is given as a list of its filled-in fields, with block numbers; empty boxes and the printed instructions are left out. "--" means the box was left empty although the field applies.
- The contents page is given as a table, without leader dots.
- Underlined run-in headings ("*Goal*.", "*Parameter Search*.") and the few words in italics are given as italics. Main section headings in capitals are given as Markdown headings in title case; side headings as level-4 headings.
- **Mathematics** is in plain text with Unicode: Greek letters as printed; subscripts after `_` (t_i, α_r, T_p(e_j|t_i), s_α1, M_p(i)); superscripts after `^` (β^2, 2^nd, i^th); starred parameters as α\*_p; p̂, T̄, ≠, ∞. Displayed formulas are given on a line of their own. In Figure 1 the arrow joining two sets is given as `--->`, the negated arrow (printed with a slash) as `-/->`.
- **State matrices** (pp. 10–34): each printed matrix of a state (four or five columns for the arrival, perception, recognition and execution servers and buffers) is a Markdown table, one row per printed row, with an empty header row where the print has no headings. Where two adjacent states s_i and s_j are printed side by side, they are one table, the two matrices next to each other. "∞" is printed as the infinity sign.
- **Figure 1** (p. 29) is typed text, not a drawing; it is given as a table, and the crop `figures/fig-01.png` is linked after it.
- **Program output** quoted in the body (the predicted and observed probabilities and response times, serial-position counts, pp. 36–41) is given as small tables, with the printed numbers and headings ("P(CORRECT)," with its comma) as printed.
- **Appendix B:** each printed line of the matrices is one table row: ten entries to a line, and five lines (10 + 10 + 10 + 10 + 5 = 45 entries) to a row of the matrix, as the text on p. B-1 explains. The first column, not printed, gives our number of the matrix row in brackets ([1] to [31]) on the line where it begins. The printed indentation (first line of each row at the margin, the others indented, with a few irregularities, e.g. the line "0 .8684 .0411 .0625 .0280" on p. B-5 printed unindented) is not reproduced. The tables are split at the page breaks.
- **Appendix C:** the listing is given in code blocks, one printed line per line, keeping the printed spacing (the type is monospaced, so columns can be counted). The subroutine names printed centred at the top of the first page of each subroutine ("SUBROUTINE SINV") are kept as the first line of the block. Comment lines that ran past the right edge of the listing were printed wrapped onto the next line at the far left margin (pp. C-3, C-6, C-28, C-31, C-33, C-36); they are kept wrapped as printed. Page numbers are left out. Misspellings in the program's comments and strings (EXECTUTION, PERCPETUAL, INDENTICAL, MISPERCIEVED, ITNERGROUP, INTIALLY, OEPRATORS, WTIH, EQUAITON, RUNING, INTERACHARACTER, SUBRUOTINE in the heading of p. C-36, "OUT TO EQUAL 1" for "ought to") are kept and not marked, so as not to disturb the code.

## Misprints in the original (kept, marked `[sic]`)

| Page | Printed | Should be |
|---|---|---|
| 12 | to make a incorrect character response | an |
| 16 | M_p(i) (size of the recognition buffer) | M_r(i) |
| 17 | the element string current on the recognition process | currently |
| 19 | the stimulus current on the execution process | currently |
| 26 | the state entries might appears as below | appear |
| 27 | the number of incorrect response | responses |
| 30 | The negated arrow, -/->, connected two different sets | connecting |
| 32 | way to large | too |
| 35 | Fort Devons | Fort Devens |
| 36 | fixed by the confusion matrices in Appendix 2 | Appendix B |
| 38 | there there appears | there appears |
| A-2 | individual shape parameter shape parameters | shape parameters |
| A-2 | the parameters needed to described | describe |

Not marked: inconsistent capitals in the model names (NOCOPB and NoCOPB; LimCOPB), "Townsend. James T." with a full stop in form block 6.

## Uncertain readings and oddities

- **p. 40, the damaged probability "0.108000"** (NoCOPB, δ = 1300, no response): partly lost in the scan; read as 0.108000 because 1 − .724 − .044 − .124 = .108 *(our calculation)*.
- **Arrival buffer of the side-by-side states on pp. 24–25:** the s_j row reads "26 22 2 ∞ 0", with 22 in the second column where 26 would be expected from the s_i matrix and the text. Kept as printed.
- **Slips in the text, not marked:** p(r_i|t_i) where p(e_i|t_i) is meant (p. 23, p. A-3); "path in Γ" where Ψ is meant (p. 30); "state s_5" on p. 34 where process p_1 completes at state 6 in the listed sequence; on p. 41, after discussing the rise in the probability of no response, "the probability of a period response ought to remain roughly the same" (they presumably mean the probability of no response). On p. 13 the printed "(γ_e + 1)" is right; the scan's own OCR misreads it.
- **Our arithmetic checks:** 31·30·29·28·27 = 20,389,320 (p. 32) is right; a gamma distribution with shape 15 and scale 10 has mean 150 and standard deviation √15 × 10 ≈ 38.7, printed as 39 (p. 36).
- **References:** Bryan and Harter (1897) is cited as *Psychological Review* 4, 26–53; the copy in this collection (`1897-bryan`) runs from p. 27 to p. 53. Townsend is cited as 1990 (pp. 4–5) and 1991 (p. 2) but listed only as "in preparation"; Wisher, Kern and Sabol is cited as 1990 in the text but listed without a year; Goldstein and Fisher is cited once without a year (p. 30).
- **The size of the simulation.** The report says the results are "based on the output from 500 trials" (p. 36). The program fixes NGROUP = 5 and NREP = 50 (p. C-13), i.e. 250 characters, and NSTIM = 2 × 5 × 50 = 500 stimuli, each character being followed by a blank (p. C-2). The printed serial-position counts add up to 250 × P(correct) in every run (LimCOPB: 47+43+40+42+40 = 212 = 0.848 × 250; NoCOPB at δ = 1600, 1400, 1300: 223, 208, 181), and all predicted probabilities are multiples of 1/250 = 0.004. So each run simulated 250 characters, and the "500 trials" are the 500 stimuli including blanks *(our inference and calculation)*.
- **Appendix B, the 43rd entry of the error matrix.** The text says it is the probability that a character is recalled as another character, and that in row 1 it, 0.0181, "is equal to the product (7)(.0016)". But 7 × .0016 = .0112, not .0181 *(our calculation)*. In row 1 the seven off-diagonal entries .0016 do add up to .0112. In about 20 of the 31 rows the off-diagonal entries add up to less than the 43rd entry; in all rows entries 42 to 45 add up to 1 within 0.0015, and the 42nd entry equals the diagonal entry. So the 43rd entry looks like the complement of the others, including responses not listed in the 41 columns *(our inference)*.
- **Appendix B, the latency matrix:** in every row the 42nd entry equals the diagonal entry; the non-zero entries are in exactly the same places as in the error matrix; and the 43rd entry equals the mean of the off-diagonal latencies weighted by the error probabilities, to one decimal *(our checks)*. Five 43rd entries are printed with a digit too few: 131.8751 (row 9; weighted mean 1310.9), 161.3530 (row 10; 1610.4), 166.6471 (row 12; 1660.6), 156.7266 (row 20; 1560.7), and 179.7826 (row 30; 1790.8): the program's print format evidently dropped a digit. Kept as printed. Other odd entries kept as printed: 21193 (row 2), 92 (row 3), 5384 and 3808 and 6043 and 5232 (single very long latencies). On p. B-7 the "5" of "1231.5001" is damaged and "2225" is faint; both are confirmed by the weighted mean.
- **Which characters the 31 rows are** (26 letters and 5 special characters, p. 35) and in what order is not stated in the report.
- **Appendix C, oddities of the program as printed** (kept): the input-check messages label the recognition and execution parameters "PERCEPTION (SERV/DEC)" as well (pp. C-14 to C-15); the comment on INTERC and INTERG says they hold the intervals for 6, 8, …, 20 gpm (p. C-4), but the program indexes them by NGPM − 5, i.e. one value for each rate from 6 to 20 gpm (p. C-42), and the DATA statement has 15 values (p. C-9). The character gaps it gives, 1260 ms at 6 gpm, 860 at 8, 624 at 10, down to 150 at 20 gpm, agree with Kern's Table 1 for the school's course (`1993-kern`, p. 2 and Table 1, as reported in its summary) *(our comparison)*. The program fixes 31 characters (NCHR = 31, p. C-13).

## How it was checked

- The body was transcribed by eye from page images at 150–300 dpi, compared with the DTIC OCR and a fresh OCR (tesseract 5, English), with enlarged crops of the formulas, the state matrices and damaged words.
- Appendix B was taken from the fresh OCR, corrected line by line against the page images, and then checked by the consistency checks above (45 entries per row; diagonal = 42nd entry; entries 42–45 of the error matrix add to 1; latency non-zeros in the same places as the error non-zeros; latency 43rd entry = weighted mean). p. B-7 was retyped from the image.
- Appendix C was taken from the fresh OCR, with the columns rebuilt from the word positions (the type is monospaced, 24.7 pixels per character at 300 dpi), then corrected line by line against the page images. OCR errors corrected included 1/I/l and 0/O confusions (4I4, 16I4, U1), "d" for "J", dropped spaces, and the column of comment "C"s read as "Cc". Pp. C-23, C-29, C-35, C-43, C-44 and C-45 were retyped.
- `tools/check_pdf.py` was run on the rebuilt PDF (see the report of the build for the scores).
