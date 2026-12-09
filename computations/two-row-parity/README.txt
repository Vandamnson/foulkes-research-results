Two-row parity unimodality | 6 December 2026
Computer-assisted research draft in characteristic zero

Begin with two-row-parity.txt. The proof uses four required exact
calculations and four supplemental checks. Supporting papers are
included for the specific sections cited, including the sine integral
bounds and partial fractions. Extra exploratory results mentioned
in those papers have their own independent checks outside this zip.

Unpack the entire archive and run in its directory

    python3 -B verify_two_row.py

Use Python 3.10 or later with SymPy, with assertions enabled. No
network access or C++ compiler is required. The runner checks all
archived digests, then compares eight transcripts line by line.
The written arguments linking the calculations to the infinite
statement require mathematical review. This package proves no
unrestricted assertion about Foulkes multiplicities.
