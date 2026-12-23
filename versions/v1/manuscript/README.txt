The first two solutions of gcd(m, φ(m)) = n in Karttunen's divisibility conjecture
Haobo Ma and Wenlin Zhang, CC BY 4.0

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
The bibliography is included. All links to Lean sources appear on page 3.

Theorem 1 and Corollaries 2 and 3 give the written arguments. For n > 1,
OMA.A129598Proof.main proves divisibility with the infimum convention.
KarttunenLeastTotientPreimage.result proves the existence of a least
positive solution and its divisibility by n times the largest prime factor of n.

Run python3 check.py with Python 3.9 or newer for a separate finite check.
The sieve computes φ(m) through 1000000. It tests the decomposition of
every m and the converse on 30741 admissible pairs within the stated bounds.
For 2 <= n <= 1000 it compares the first two occurrences with the formulas,
counting a second occurrence only when it lies in the sieve range.
All 999 minima and 841 second solutions lie in range. The lower bounds
are attained 346 times in range. At 45 the first two solutions are 675 and
1395. The check uses exact integers and needs no external packages.
