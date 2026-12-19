Exponential counterexamples to Guyot's square-root state complexity conjecture
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Compile note.tex with Tectonic 0.17.0 using
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is inline.

Run the finite checks with Python 3 using
    python3 check.py
The first table tests equation (1) on every bit vector and coordinate for
k = 1 through 12, using greedy subsequence matching. The following 16
rows give the outcomes for the empty suffix, a, b, c and d,
in that order. The prefix eps denotes the empty word. The last table
gives the number of distinct left quotients for the original word and
the word with the final swap, for m = 4 through 8. Each letter occurs
three times, so the only candidates for square roots are permutations of
subsets. The script tests these by greedy subsequence matching, collects
every suffix of each accepted word under its corresponding prefix, and
adds the empty quotient. Theorem 3 gives the proof for all m >= 4.

Reproduce Proposition 5 with a C++17 compiler
    c++ -std=c++17 -O3 maxima.cpp -o maxima
    ./maxima
Each line reports the length, the number of representatives without a
singleton at that length, the maximum through that length, and a witness.
The final two maxima are 17 and 20. The cap of six letters applies only
to the enumeration through length thirteen.
