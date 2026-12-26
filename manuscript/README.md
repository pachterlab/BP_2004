# The November 2003 preprint

[mavid_ps.tex](mavid_ps.tex) is the authors’ original Macintosh file, including its carriage-return line endings. After newline normalization its contents match the [arXiv source](https://arxiv.org/src/q-bio/0311018v1). The four figures and Table 1 in [artwork](artwork/) are the unmodified PostScript files from the arXiv submission. The journal article was received on September 10, 2003 and accepted in revised form on November 17, four days after the arXiv posting.

Run `make paper` from the repository root. The [build script](../analysis/build_manuscript.py) typesets a temporary copy with LaTeX, dvips and Ghostscript. It replaces the unused `psfig` package import with the arXiv submission date to avoid stamping the manuscript with the current date. It produces `build/MAVID-preprint.pdf`. Modern fonts and line breaks can differ from the historical PDF.

| Artwork | Subject | Scope of reconstruction |
|---|---|---|
| [Figure 1](artwork/Figure1.ps) | Progressive alignment on a tree | Original schematic |
| [Figure 2](artwork/Figure2.ps) | Constraints from an outgroup | Original schematic |
| [Figure 3](artwork/Figure3.ps) | Exon coverage on chromosome 20 | Original chart and [recalculation from archived counts](../reproduction/#figure-3) |
| [Figure 4](artwork/Figure4.ps) | Tree of 242 sequences | Original rendering only |
| [Table 1](artwork/Table1.ps) | CFTR benchmark | Original table and [working file comparison](../reproduction/#table-1) |

The [published article](https://doi.org/10.1101/gr.1960404) and [preprint](https://arxiv.org/abs/q-bio/0311018) are distinct versions. Journal page references refer to the former.
