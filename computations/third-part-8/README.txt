Three rows with third part eight | 6 December 2026
Computer-assisted proof draft in characteristic zero

Start with eight-uniform.txt for the theorem and the division into cases.
For even gaps read newton-alt-eight.txt, with newton-tail.txt and
low-twist.txt for the underlying identities. For odd gaps through 21
read eight-fixed.txt. For the other odd gaps use the two incidence
PDFs, eight-uniform.txt and eight-middle.txt. The third-part-seven
paper supplies background for the Gaussian expansion. Separate audit
notes document which arguments received a second check.

Unpack the entire zip. In its directory run

    python3 -B verify_eight.py

Use Python 3.10 or later and a C++17 compiler with signed __int128
and GMP including gmpxx. Set CXX or GMP_PREFIX if needed. Assertions
must be enabled. The runner uses a temporary build directory and
compares the nine printed transcripts line by line. No network access
is needed. The digest file covers every other member of this archive.

Replaying the calculations verifies the finite checks. The deductions
extending them to infinite ranges must also be read and checked.
The claim concerns exactly three rows with last part eight. It does
not settle unrestricted three rows or the ordinary Foulkes conjecture.
