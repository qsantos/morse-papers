# Donald L. Fisher and James T. Townsend (1993) — Models of Morse Code Skill Acquisition: Simulation and Analysis — *Summary*

*Short summary by Claude (Anthropic), 2026, of ARI Research Product 93-04 (U.S. Army Research Institute, February 1993). Page numbers are those of the report; for Koch they refer to `1936-koch/translated.md`, for the other papers to their `transcribed.md` or `summary.md`.*

The report belongs to the same Army programme as [Westerman and Ramsey (1990)](../1990-westerman/summary.md), [Mullins (1992)](../1992-mullins/summary.md) and [Kern (1993)](../1993-kern/summary.md): research for the Army Intelligence School at Fort Devens, which trained about 1,000 students a year to copy 20 groups a minute (gpm, 100 characters a minute) at 96% accuracy, lost "at times over 30 percent" of them, and took 200 to 1180 hours to bring the others to proficiency, most of it in the speed-building phase from 6 to 20 gpm (p. 1). Two academic modellers, Fisher (University of Massachusetts) and Townsend (Indiana University), were asked to turn an ARI qualitative model of Morse copying (Wisher, Kern and Sabol, 1990) into a quantitative one.

**The question.** One hypothesis for the failures is that some students cannot *copy behind*: listen to an incoming character while still recognising and typing earlier ones (p. 5). The aim was to model copying precisely enough to test this.

**The model** (pp. 6–27, Appendix A).

- A character passes through four stages in series: *arrival* (the signal itself, of fixed length), *auditory perception* (sound to a string of dits and dahs), *recognition* (string to letter) and *execution* (setting up and making the key press). Each stage has a server and, in front of it, a buffer of limited size from which items can decay. Service and decay times are gamma-distributed.
- Errors enter at perception. If perceiving takes longer than a critical time δ, the student types a period (typed, the report says, when a character was heard but could not be answered in time, to keep the format; p. 5). Otherwise it is perceived correctly with the probability observed for that character, or else as some wrong character; which one is not modelled (p. A-3). Items lost by a full buffer or by decay give no response.
- Three variants. **GenCOPB**, the general model, has buffers at every stage: 77 parameters, 63 fixed by the data, 14 free (pp. 41–42). **LimCOPB** has no buffers, but all servers can work at once, so a student can perceive one character while typing another (5 free parameters). In **NoCOPB** a character that arrives while any stage is busy is lost: no copying behind.
- Because the five-character groups never let the system settle, the usual steady-state queueing results do not apply. The authors therefore simulate the model (a FORTRAN program, listed in full in Appendix C). They also show that it can be written as an Order-of-Processing diagram, Fisher's method for deriving response-time moments analytically. They outline how this could be done but do not do it (pp. 28–35).

**The data** (p. 35, Appendix B). 19 Fort Devens students who had finished learning the characters and were starting speed building at 6 gpm. For each of 31 characters (26 letters and 5 special characters) the data give the probability of each character response, of a period and of no response, and the mean latencies. Mean perception time per character was set from the observed time of correct answers minus the mean recognition and execution times (pp. A-1 to A-2; p. C-42).

**What was found** (pp. 36–41).

| 6 gpm | P(correct) | P(wrong character) | P(period) | P(no response) | RT correct | RT wrong | RT period |
|---|---|---|---|---|---|---|---|
| Observed | .850 | .050 | .070 | .031 | 1231 ms | 1529 ms | 2080 ms |
| LimCOPB, δ = 1500 ms | .848 | .064 | .068 | .020 | 1185 | 1162 | 1922 |
| NoCOPB, δ = 1600 ms | .892 | .056 | .004 | .048 | 1204 | 1221 | 2087 |
| NoCOPB, δ = 1400 ms | .832 | .040 | .068 | .060 | 1153 | 1265 | 1831 |

- LimCOPB, with recognition and execution each taking 150 ± 39 ms, fits the probabilities and the times of correct and period answers well.
- **Wrong answers are slower than right ones in the data** (1.53 against 1.23 s), but not in the model. The model draws the time of a wrong answer from the same distribution as a right one. The authors propose a second critical time, or a separate distribution for errors.
- NoCOPB fits about as well once δ is tuned, though period rate and period time cannot both be matched (pp. 39–40). The authors conclude that at 6 gpm the data cannot tell the two apart: "copy behind is not particularly useful early on since the intercharacter interval is relatively large". Whether students who succeed learn to copy behind at faster rates "still remains to be determined" (p. 42).
- The simulation also predicts serial-position effects. LimCOPB gets more first-of-group characters right than later ones, since the first character of a group finds the servers free (p. 38).

**How strong is the evidence?** Weak; this is a first, preliminary fit, as the authors say (p. 35).

- One data set, at the slowest speed only, where the hypothesis cannot bite. Only a handful of parameter settings were tried, with no search and no fit statistic (p. 36).
- *Each run simulated only 250 characters* (our inference and calculation). The program fixes 50 groups of 5 (p. C-13), and the printed serial-position counts always add up to 250 × P(correct). So the predicted probabilities are multiples of 0.004 and carry a sampling error of about ±0.02 for P(correct). Differences between runs of that size, such as the rise in no-responses that puzzled the authors at δ = 1300 (p. 41), may be partly noise.
- The 63 fixed parameters come from the same data that are then predicted, so a close fit of P(correct) and RT(correct) is partly built in. The real tests are the period and wrong-answer figures, and the wrong-answer times fail.

**Relation to the other Fort Devens reports** (our comparison).

- *Timing of the course.* The program's tables of gaps between characters and between groups (p. C-9) are exactly those that Mullins reports for the school: 1260 and 2940 ms at 6 gpm, 466 and 1087 at 12, 150 and 350 at 20 (`1992-mullins/summary.md`). These also agree with Kern's Table 1. The characters keep their 20-gpm form throughout and only the gaps shrink: what is now called Farnsworth spacing. Fisher and Townsend do not discuss this; it is built into their simulation.
- *Kern (1993)* answers part of the question left open here. In his data, from 10 gpm on, both correct and wrong answers came later than the gap between characters, so the students were copying behind (`1993-kern/summary.md`). He also found wrong answers slower than right ones for well-known letters, the effect this model fails to produce. Neither report cites the other.
- *Bryan and Harter (1897)*, cited for the age of the problem, had already reported that expert telegraphers "copy behind" by three or four words, sometimes ten or twenty (p. 32 of theirs). That is a buffer far larger than anything modelled here.

**Relation to Koch (1936).** Fisher and Townsend do not cite Koch. The comparison is ours.

- *Copying behind.* Koch describes the trained operator writing down one character "while writing, hears the new sound image (without thinking)" (p. 39). This is the copy-behind skill whose presence the report could not yet test.
- *Long gaps and thinking.* Koch's objection to slow speeds made of full-speed characters with long gaps is that the learner gets used to thinking about each character in the pause, which becomes impossible near 50 characters a minute, about 10 gpm, and causes a plateau (pp. 30–32). The report's data fit his picture *(our inference)*. At 6 gpm (30 characters a minute) the students' correct answers took 1.23 s on average against a 1.26-s gap. The program times answers from the end of the signal (pp. C-5 to C-6); if the observed times were measured the same way (the report does not say), these students were using almost the whole pause for each character and had little reason to copy behind. In the model, recognition and typing alone take about 300 ms, twice the 150-ms gap at 20 gpm, so copying behind must be learned on the way up.
- *Not addressed:* introducing the characters one at a time (the model assumes all 31 known), the speed at which training starts, the size of the gaps as a teaching choice, and the schedule of practice (short or long sessions). The model describes one moment of training, not learning over time; the title's "skill acquisition" refers to the course in which the data were taken.
