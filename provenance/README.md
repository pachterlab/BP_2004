# Sources and chronology

[File manifest with SHA-256 checksums](manifest.csv) · [Published article](https://doi.org/10.1101/gr.1960404) · [Caltech record](https://authors.library.caltech.edu/records/nb32q-zt780) · [Preprint](https://arxiv.org/abs/q-bio/0311018)

The repository was assembled in December 2026. Dates on the working files are the preserved file modification dates. They may be later than the original experiments. Release dates come from the Berkeley download page and publication dates come from the article and arXiv records. Git history starts with the retrospective deposit.

| Date | Evidence |
|---|---|
| April 24, 2003 | A Linux 0.9 binary distribution survives in the Berkeley backup. |
| September 8–10, 2003 | The workbook named Figure2.xls contains the counts in the published Figure 3. The journal received the manuscript on September 10. |
| September 24, 2003 | An archived alignment in the Berkeley zoo directory contains 13 species. |
| October 28–30, 2003 | The earlier workbook combines MAVID and MLAGAN tables. A later text file more closely matches the printed MAVID rows. |
| November 13, 2003 | The arXiv source includes the manuscript and all five graphics. |
| November 17, 2003 | The journal accepted the revised paper. |
| April 2004 | The article appeared in *Genome Research* 14, 693–699. |
| November 2004 | A later Linux archive contains binaries and a Perl wrapper. |
| February 27, 2006 | Berkeley released the preserved source package, version 2.0.4. |

## Reading the manifest

A populated `path` identifies a file preserved here. A blank path records an external or locally inspected file by checksum only. The article PDF and source tarball are linked. The older binaries, private workbook containers, archived web page and 13-species alignment are recorded for provenance. The repository contains the underlying table exports and a [cell-level extraction of Figure 3](../data/figure3.csv). The raw text files preserve their original newlines, including classic Macintosh carriage returns.

## Limits

The article points to supplemental data at `baboon.math.berkeley.edu/mavid/data/`. That hostname did not resolve during reconstruction. The surviving zoo alignment contains 13 rows of 5,178,978 columns. It omits several species used in the 21-species comparison and cannot reproduce the sequence of smaller alignments in Table 1. Its precise relationship to those runs is unknown.

The original program version, complete input files, masks, homology maps, alignment intermediates, tree iterations and per-exon assignments would be needed for an end-to-end rerun. The 2006 program is preserved separately. Its successful example run is evidence about that release alone.
