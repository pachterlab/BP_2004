# MAVID

Nicolas Bray and Lior Pachter, [**MAVID: Constrained Ancestral Alignment of Multiple Sequences**](https://doi.org/10.1101/gr.1960404), *Genome Research* **14**, 693–699 (2004).

[Journal PDF](https://authors.library.caltech.edu/api/records/nb32q-zt780/files/693.full.pdf/content) · [Preprint](https://arxiv.org/abs/q-bio/0311018) · [Manuscript source](manuscript/) · [MAVID software](software/) · [Reproduction notes](reproduction/) · [Provenance](provenance/)

This repository was assembled in 2026 from the authors’ Berkeley archives and the November 2003 preprint. The paper predates GitHub. The [manifest](provenance/manifest.csv) records the dates and checksums of the surviving files.

Corrections to the results in the publication are [here](correction/README.md).

MAVID aligns sequences along a guide tree. At each internal node it infers an ancestral sequence for each of the two child alignments, aligns the ancestors and uses their alignment to merge the two sets of sequences. Matches between genes supply constraints on the order of the aligned positions.

## The CFTR comparison

Table 1 starts with human and zebrafish and adds one species at a time. For each species the authors measured the percentage of alignable exons covered by its alignment to human. With all 21 sequences present, MAVID covered 96% of the zebrafish exons and MLAGAN covered 12%. The difference is 84 percentage points, shown at the right of the first row.

[![Differences in exon coverage between MAVID and MLAGAN for all 210 comparisons in Table 1. The two rightmost columns show absolute coverage in the 21-species alignment.](reproduction/Table1/coverage.svg)](reproduction/Table1/coverage.svg)

[Published percentages](data/table1_journal.csv) · [Original exports](data/original/) · [Cell-by-cell comparison](reproduction/Table1/comparison.csv)

The preprint and the journal agree on all 420 percentages. Two working exports reproduce 418 of them after rounding. The [two differences](reproduction/Table1/differences.csv) are in the opossum row and leave the comparison between methods unchanged. The [reproduction notes](reproduction/) also document the chromosome 20 counts in Figure 3 and the combinatorial example in the introduction.

## What can be reproduced

| Material | What the archive supports |
|---|---|
| [November 2003 manuscript](manuscript/) | Rebuild the preprint with all four figures and Table 1 from the original artwork. |
| [Table 1](reproduction/#table-1) | Compare the archived exports with the preprint and journal, including cells that precede the introduction of a species. |
| [Figure 3](reproduction/#figure-3) | Recalculate the percentages from six archived spreadsheet values. |
| [MAVID 2.0.4](software/) | Build the February 2006 release and check its six-sequence example. The exact executable used for publication is unknown. |

The original 21-species input set, homology maps, intermediate alignments and complete run records have not been recovered. Rebuilding the paper and checking its numerical summaries do not rerun the genome alignments.

## Run locally

Run these commands from the repository root. The first two need only Python 3.9 or later and Make. They work offline.

```sh
make check       # Check hashes, compare the tables and recalculate the numbers
make figures     # Regenerate both retrospective visualizations
make paper       # Requires LaTeX, dvips and Ghostscript
make example     # Requires a C++17 compiler, make and ar
```

The last two commands write to `build/`. See the [software notice](software/original/Copyright) for the Regents’ terms on the historical MAVID distribution. The [2003 server paper](https://doi.org/10.1093/nar/gkg623) describes a separate publication.
