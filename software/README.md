# MAVID software

[Source archive](original/mavid-package-2.0.4.tar.gz) · [Original copyright and conditions](original/Copyright) · [Example check](example.py)

MAVID 2.0.4 was released on February 27, 2006, according to the archived Berkeley download page. The executable identifies itself as version 2.0, build 4. This is the source distribution preserved here. The exact build used in the 2004 article has not been identified.

The Regents of the University of California grant permission for educational, academic and nonprofit use, copying, modification, display and distribution under the conditions in the [original notice](original/Copyright). The notice is included unchanged both inside the archive and alongside it. The software is retired. See the [lab software page](https://pachterlab.github.io/software.html).

## Run the bundled example

From the repository root, run `make example`. The script checks the archive hash, extracts a temporary copy, builds the core library and aligner, and runs the six short sequences and guide tree supplied in `examples/`. It requires Python 3.9 or later, Make, an archiver (`ar`) and a C++17 compiler. The build was checked with Apple Clang 17 on macOS. To select another compiler, set `CXX`.

The script uses C++17 to give the assignments in `bioc/align.cc` lines 80 and 94 defined evaluation order. It allows the legacy `register` keyword in the old headers, uses `-O2` and lets the compiler select its C++ runtime. The C++ files are unchanged. The top-level historical makefile also builds utilities which are outside this check.

The output in `build/` includes the log, copyright notice, FASTA and PHYLIP alignments. The test checks that the formats agree, that the six ungapped input sequences are preserved, that all rows have length 11 and that no column consists entirely of gaps. This test does not exercise genome-scale constraints, the iterative Perl wrapper, the original benchmarks or historical timing claims.
