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

## CFTR archive

The Internet Archive preserved the [supplement page](https://web.archive.org/web/20040404191504/http://baboon.math.berkeley.edu/mavid/data/), the [21-species alignment](https://web.archive.org/web/20051111191129id_/http://baboon.math.berkeley.edu/mavid/data/zoo21_mavid.mfa.gz) and the [neighbor-joining tree](https://web.archive.org/web/20031220003328id_/http://baboon.math.berkeley.edu/mavid/data/zoo21_mavid.ph). The alignment has 7,338,564 columns. Its gzip header is dated November 18, 2003. The archived tree is an output of the analysis. The 13-species Berkeley file recorded above is a different alignment.

To verify the tree, we computed the fraction of mismatches for each pair of species, using only columns in which both rows contain A, C, G or T. Neighbor joining on those 210 distances recovered all 18 internal splits and all 39 branch lengths at the precision stored in the tree file.

The [rerun](../reproduction/#cftr-rerun) uses the sequences recovered from the 21-species alignment. The original program build, masks, homology maps, intermediate trees and per-exon assignments remain unavailable. The gzip date alone cannot establish which alignment was scored for the October 2003 working exports.
