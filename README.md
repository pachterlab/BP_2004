# MAVID

Nicolas Bray and Lior Pachter, [**MAVID: Constrained Ancestral Alignment of Multiple Sequences**](https://doi.org/10.1101/gr.1960404), *Genome Research* **14**, 693–699 (2004).

[Journal PDF](https://authors.library.caltech.edu/api/records/nb32q-zt780/files/693.full.pdf/content) · [Preprint](https://arxiv.org/abs/q-bio/0311018) · [Manuscript source](manuscript/) · [MAVID software](software/) · [Reproduction notes](reproduction/) · [Provenance](provenance/)

This repository was assembled in 2026 from the authors’ Berkeley archives and the November 2003 preprint. The paper predates GitHub. The [manifest](provenance/manifest.csv) records the dates and checksums of the surviving files.

Corrections to the results in the publication are [here](correction/README.md).

MAVID aligns sequences along a guide tree. At each internal node it infers an ancestral sequence for each of the two child alignments, aligns the ancestors and uses their alignment to merge the two sets of sequences. Matches between genes supply constraints on the order of the aligned positions.

## Rerunning MAVID on the CFTR region

We recovered the [original 21-species alignment and tree](provenance/#cftr-archive) and reran MAVID. **The rerun reproduced overall exon coverage to within 1.7 percentage points.** Of 1,784 exon–species comparisons in a reconstructed test set, the archived alignment covered 1,619 and the rerun covered 1,649. Reconstructing the tree from the archived alignment reproduced all 39 branch lengths to five decimal places.

Some individual comparisons differed substantially. One possible explanation is the change in software version. We used MAVID 2.0.4, released in February 2006, nearly two years after publication. We could not isolate the effect of the version because the original build is unknown and we also had to reconstruct the repeat masks, alignment constraints and exon list. See the [three-page report](reproduction/CFTR/MAVID-CFTR.pdf) and [results by species](reproduction/CFTR/coverage.csv).

## The CFTR comparison

Table 1 starts with human and zebrafish and adds one species at a time. For each species the authors measured the percentage of alignable exons covered by its alignment to human. With all 21 sequences present, MAVID covered 96% of the zebrafish exons and MLAGAN covered 12%. The difference is 84 percentage points, shown at the right of the first row.

[![Differences in exon coverage between MAVID and MLAGAN for all 210 comparisons in Table 1. The two rightmost columns show absolute coverage in the 21-species alignment.](reproduction/Table1/coverage.svg)](reproduction/Table1/coverage.svg)

[Published percentages](data/table1_journal.csv) · [Original exports](data/original/) · [Cell-by-cell comparison](reproduction/Table1/comparison.csv)

The preprint and the journal agree on all 420 percentages. Two working exports reproduce 418 of them after rounding. The [two differences](reproduction/Table1/differences.csv) are in the opossum row and leave the comparison between methods unchanged. The [reproduction notes](reproduction/) also document the chromosome 20 counts in Figure 3 and the combinatorial example in the introduction.

## What can be reproduced

| Material | What the archive supports |
|---|---|
| [November 2003 manuscript](manuscript/) | Rebuild the preprint with all four figures and Table 1 from the original artwork. |
| [CFTR rerun](reproduction/#cftr-rerun) | Compare two new 21-species alignments with the archived MAVID alignment and reconstruct the deposited tree. |
| [Table 1](reproduction/#table-1) | Compare the archived exports with the preprint and journal, including cells that precede the introduction of a species. |
| [Figure 3](reproduction/#figure-3) | Recalculate the percentages from six archived spreadsheet values. |
| [MAVID 2.0.4](software/) | Build the February 2006 release and check its six-sequence example. The exact executable used for publication is unknown. |

The commands below check the historical files and published summaries. The separate [CFTR rerun](reproduction/#cftr-rerun) covered ten of the twenty alignment sizes in Table 1. We did not rerun MLAGAN.

## Run locally

Run these commands from the repository root. The first two need only Python 3.9 or later and Make. They work offline.

```sh
make check       # Check hashes, compare the tables and recalculate the numbers
make figures     # Regenerate both retrospective visualizations
make paper       # Requires LaTeX, dvips and Ghostscript
make example     # Requires a C++17 compiler, make and ar
```

The last two commands write to `build/`. See the [software notice](software/original/Copyright) for the Regents’ terms on the historical MAVID distribution. The [2003 server paper](https://doi.org/10.1093/nar/gkg623) describes a separate publication.
