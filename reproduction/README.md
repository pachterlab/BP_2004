# Reproduction notes

These checks were performed in December 2026. [The journal article](https://doi.org/10.1101/gr.1960404) supplies the page and figure numbers. The scripts preserve the reported numbers alongside the recalculations.

## Table 1

The table on page 697 contains 20 rows per method and 20 alignment sizes, from two sequences to 21. Human is present throughout. Zebrafish enters at size 2, dunnart at size 3 and so on. Each method therefore has 210 measured percentages and 190 positions before a species enters. The working files put zeros in the latter positions. The paper prints dashes. The check uses the order of entry to distinguish those placeholders from measured zeros, including MLAGAN’s zero coverage for dunnart at size 6.

The October 28 spreadsheet `combinedtable.xls` interleaves the rows of [mavidtable.txt](../data/original/mavidtable.txt) and [mlagantable.txt](../data/original/mlagantable.txt). All 800 numeric entries agree with those files, including the placeholders. The October 30 export [tablenewnew.txt](../data/original/tablenewnew.txt) labels each row “clumped”. Its match to the printed MAVID values makes it the closest surviving candidate for those rows. The code uses this entire file, with no substitutions from another version.

| Working export | Method compared | Matches after rounding | Differences |
|---|---|---:|---:|
| October 28, mavidtable.txt | MAVID | 122 / 210 | 88 |
| October 30, tablenewnew.txt | MAVID | 208 / 210 | 2 |
| October 28, mlagantable.txt | MLAGAN | 210 / 210 | 0 |

The last two files agree with 418 of 420 percentages after rounding to the nearest whole percent. The exceptions are both for opossum.

| Sequences | Last species added | October 30 | Preprint and journal | MLAGAN |
|---:|---|---:|---:|---:|
| 18 | Mouse | 92% | 90% | 72% |
| 20 | Macaque | 90% | 92% | 72% |

The two MAVID values occur in opposite order. Neither the export nor the printed table establishes which order follows from the original alignments. Both versions give higher MAVID coverage in these two comparisons and agree at size 21. The checks found the same direction, including ties at printed precision, in all 210 comparisons. The comparisons reuse species and sequences, so the counts of wins and ties are descriptive.

[Analysis](../analysis/reproduce.py) · [Printed table](../data/table1_journal.csv) · [All comparisons](Table1/comparison.csv) · [Differences](Table1/differences.csv) · [New visualization](Table1/coverage.svg)

## CFTR rerun

[Comparison report](CFTR/MAVID-CFTR.pdf) · [Results by species](CFTR/coverage.csv) · [Archived files](../provenance/#cftr-archive)

We removed the gaps from the deposited alignment to recover all 21 sequences, including 22,911,222 positions. We ran the unmodified [February 2006 release of MAVID](../software/) using the midpoint-rooted deposited tree as the first guide, then realigned the sequences using the tree inferred from the first pass. The guide for the first pass therefore carries information from the original alignment.

We used human GENSCAN predictions from UCSC hg16 and translated sequence matches to construct anchors, and used low-complexity and repeated sequences to reconstruct masks. To score the alignments, we selected 127 human coding segments from ten genes in the region and used TBLASTX to identify eligible comparisons in each species. We counted a segment as covered if at least 70% of its bases were paired and at least 50% of the paired bases matched.

| 21-species result | Archived alignment | First pass | Second pass |
|---|---:|---:|---:|
| Exon–species comparisons covered | 1,619 / 1,784 | 1,649 / 1,784 | 1,647 / 1,784 |
| Zebrafish segments covered | 23 / 25 | 24 / 25 | 20 / 25 |
| Internal splits shared with the deposited tree | 18 / 18 | 15 / 18 | 16 / 18 |

The pooled counts use the same reconstructed panel throughout. Table 1 reports separate percentages by species. The first pass recovered 94.9% of the archived human–other species coordinate pairs within the selected coding segments and 80.0% across the region. The last four columns of the [CSV](CFTR/coverage.csv) give the archived and shared counts for the whole region, then for the coding segments.

We also ran separate alignments on the first 2 through 8, 18 and 20 species in the paper’s order. Adding fugu as the eighth species increased zebrafish coverage from 68% to 96%, close to the reported change from 72% to 96%. At three species we obtained 44% for zebrafish, compared with 96% in Table 1. The opossum counts were identical at 18 and 20 species, so the rerun cannot resolve the reversal in the working export.

The original executable may have behaved differently from version 2.0.4. The available files do not allow us to separate that effect from differences in the guide trees, masks, homology map or scoring panel. The report describes a separate test of an indexing change in the 2006 release. Neither pass in the table uses that change.

## Figure 3

The first six cells of column A in `Sheet1` of **Figure2.xls** contain 6, 250, 1,609, 1,787, 88 and 187. Despite the filename, these match all six labels in **Figure 3** on page 696, in order. The categories in the [CSV](../data/figure3.csv) come from the figure legend. The two other worksheets are empty.

Mouse and rat anchors together cover 1,787 + 88 + 187 = **2,062** distinct exons. A further 1,609 exons were aligned without anchors. The total is 3,671 aligned exons. All six counts sum to 3,927, of which 3,921 are in the homology map.

| Quantity | Caption | All 3,927 exons | 3,921 mapped exons |
|---|---:|---:|---:|
| Covered by anchors | 53.5% | **52.5%** | 52.6% |
| Covered by alignment | 93.6% | **93.5%** | 93.6% |

The caption’s 53.5% does not follow from either denominator. Its 93.6% is consistent with the mapped exons. The conclusion that the alignment covers many additional exons beyond those covered by anchors holds with either denominator.

![Reconstruction of the six counts in Figure 3](Figure3/coverage.svg)

[Calculated percentages](Figure3/coverage.csv) · [Preprint artwork](../manuscript/artwork/Figure3.ps)

## Counting alignments

Page 693 gives two examples of how rapidly the number of alignments grows. Under the usual convention, sequences are labelled, order within each sequence is preserved and no column consists entirely of gaps. For three sequences of length five there are **32,193,253** alignments. The introduction gives more than 14 billion. For five such sequences there are **1,050,740,615,666,453,461**, consistent with the approximation in the paper.

There is a possible explanation for the first number. **Five sequences of length three** have **14,638,956,721** alignments. Interchanging the number of sequences and their length would account for the sentence. The historical files do not establish how the wording arose.

The [script](../analysis/reproduce.py) computes the counts twice. First, remove the last column by choosing a nonempty subset of rows with residues remaining and decrementing the corresponding lengths. The empty alignment has count one. Second, for each possible width $w$, place the $n$ residues of each of the $k$ rows in distinct columns and use inclusion–exclusion to remove all-gap columns. The total is

$$
\sum_{w=n}^{kn}\sum_{j=n}^{w}(-1)^{w-j}\binom{w}{j}\binom{j}{n}^{k}.
$$

Both calculations agree for two through five sequences of length five and for five sequences of length three. This example illustrates the size of the search space. The numbers do not enter the alignment algorithm.

[Counts](alignment_counts.csv)

## Independent checks

`make check` decodes the digit glyphs in [Table1.ps](../manuscript/artwork/Table1.ps) and compares all 800 positions with the [journal transcription](../data/table1_journal.csv). The PostScript reader is specific to this file. The two editions agree on all 420 percentages and 380 dashes.

To repeat the checks against external files, use any combination of the options below. The [manifest](../provenance/manifest.csv) identifies the files used. The PDF comparison requires Poppler’s `pdftotext`. The optional workbook comparison requires `xlrd` and the authors’ two original workbooks. Their contents have been exported as data files.

```sh
python3 analysis/verify.py --journal /path/to/693.full.pdf
python3 analysis/verify.py --arxiv /path/to/arxiv.src
python3 analysis/verify.py --workbooks /path/to/workbooks
```
