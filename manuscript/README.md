# Karttunen's radical-quotient conjecture for two divisor sums

Haobo Ma and Wenlin Zhang, 27 November 2026. CC BY 4.0.

Build the A4 PDF with Tectonic 0.17.0:

```sh
tectonic note.tex
```

With TeX Live, run `pdflatex note.tex` twice. The bibliography is in `note.tex`.

Run `python3 verify.py` to check the exact product inequalities in the finite
part of the proof. It checks `B(m) >= 2` for `1 <= m <= 999` (equality
exactly at `m = 1, 2, 4`), the cutoff `P(1000) >= 2 P(23)`, and the small
prime-list facts used in the proof.
The product estimates in the note handle all larger quotients. The script
also enumerates divisors for `1 <= n <= 240` to check that the first
disagreement between the two indicators occurs at `n = 240`.

The [Lean declaration `KarttunenA401714.result`](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Arith/Divisors/KarttunenA401714.lean)
proves the non-strict implication for every positive integer. The note gives
the fixed-quotient minimum, its sharp lower growth, and the strict inequality
for the stated odd integers by written arguments. Equality and the least
converse counterexample use the specified finite checks.
