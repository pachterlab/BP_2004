"""Reconcile archival percentages and counts. Python 3.9+, standard library."""
from collections import Counter
import csv
from decimal import Decimal, ROUND_HALF_UP
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
OUT = ROOT / 'reproduction'
METHODS = ('MAVID', 'MLAGAN')
SIZES = range(2, 22)


def write(name, header, rows):
    path = OUT / name
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


def journal():
    with (DATA / 'table1_journal.csv').open() as f:
        reader = csv.reader(f)
        assert next(reader) == ['method','species', *map(str, SIZES)]
        rows = list(reader)
    assert len(rows) == 40
    order = [line[1] for line in rows[::2]]
    assert len(set(order)) == 20
    table = {}
    for i, (method, species, *values) in enumerate(rows):
        assert method == METHODS[i % 2] and species == order[i // 2]
        assert len(values) == 20
        for n, token in zip(SIZES, values):
            if n < i // 2 + 2:
                assert token == ''
            else:
                assert 0 <= int(token) <= 100
                table[method, species, n] = int(token)
    return order, table


def load(name, label, order):
    # The later file uses bare CR as the line separator. Split on whitespace
    # after reading in universal-newline mode. Keep measured zeros distinct
    # from the zero placeholders before a species first enters the alignment.
    rows = [s.split() for s in (DATA/'original'/name).read_text().splitlines() if s.strip()]
    assert len(rows) == len(order)
    values = {}
    for start, (row, species) in enumerate(zip(rows, order), 2):
        assert '_'.join(row[:-20]) == label + '_' + species
        for n, token in zip(SIZES, row[-20:]):
            val = Decimal(token)
            assert 0 <= val <= 100
            if n < start:
                assert val == 0
            else:
                values[species, n] = val
    assert len(values) == 210
    return values


def percent(x):
    return int(x.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def table1():
    order, published = journal()
    early = load('mavidtable.txt', 'MAVID', order)
    later = load('tablenewnew.txt', 'clumped', order)
    ml = load('mlagantable.txt', 'MLAGAN', order)
    print('MAVID matches by file, out of 210')
    for name, values in [('mavidtable.txt', early), ('tablenewnew.txt', later)]:
        print(name, sum(percent(v) == published['MAVID', sp, n] for (sp,n),v in values.items()))
    result, differences, comparison = [], [], Counter()
    for (method, species, n), observed in published.items():
        source = (later if method == 'MAVID' else ml)[species, n]
        row = [method, species, n, source, percent(source), observed, percent(source)-observed]
        result.append(row)
        if row[-1]:
            differences.append(row)
    for sp,n in later:
        a,b = (published[m,sp,n] for m in METHODS)
        assert (a>b)-(a<b) == (percent(later[sp,n])>percent(ml[sp,n]))-(percent(later[sp,n])<percent(ml[sp,n]))
        comparison['MAVID' if a>b else 'MLAGAN' if b>a else 'tie'] += 1
    headers = ['method','species','alignment_size','archived_pct','rounded_pct','journal_pct','difference_pp']
    write('Table1/comparison.csv', headers, result)
    write('Table1/differences.csv', headers, differences)
    print('Published comparisons by higher exon coverage', dict(comparison))
    print('Differences from later MAVID and MLAGAN exports')
    for row in differences:
        print(*row)
    assert len(result) == 420
    assert [r[:3]+r[4:6] for r in differences] == [
        ['MAVID', 'Opossum', 18, 92, 90], ['MAVID', 'Opossum', 20, 90, 92]]
    assert all(r[2] != 21 for r in differences)


def figure3():
    with (DATA/'figure3.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert [r['source_cell'] for r in rows] == [f'Sheet1!A{i}' for i in range(1,7)]
    outside, uncovered, added, both, rat, mouse = [int(r['exons']) for r in rows]
    anchored = both + rat + mouse
    aligned = anchored + added
    mapped = aligned + uncovered
    total = mapped + outside
    assert (total, mapped, anchored, aligned) == (3927, 3921, 2062, 3671)
    out = []
    for name, value, caption in [('Anchored', anchored, '53.5'), ('Aligned', aligned, '93.6')]:
        for d in [total, mapped]:
            pct = Decimal(100 * value) / d
            out.append([name, value, d, f'{pct:.1f}', caption])
            print(name, value, '/', d, f'{pct:.1f}%')
    write('Figure3/coverage.csv', ['category','count','denominator','percent','caption_percent'], out)


@lru_cache(None)
def count(lengths):
    """Distinct ordered column paths. Rows are labelled, all-gap columns forbidden."""
    if not any(lengths):
        return 1
    options = [(0,1) if n else (0,) for n in lengths]
    # Symmetry saves storage only. Each labelled choice contributes once.
    return sum(count(tuple(sorted(n-d for n,d in zip(lengths, step))))
               for step in product(*options) if any(step))


def inclusion_exclusion(k, n):
    # Choose n positions per sequence in a width-w matrix, then exclude
    # empty columns by inclusion-exclusion. The maximum width is k*n.
    return sum((-1)**(w-j)*comb(w,j)*comb(j,n)**k
               for w in range(n, k*n+1) for j in range(n,w+1))


def counts():
    result = []
    for k in range(2,6):
        n = count((5,)*k)
        assert n == inclusion_exclusion(k,5)
        print(k, 'length-five sequences', f'{n:,}', 'alignments')
        result.append([k, 5, n])
    assert result[1][-1] == 32193253 and result[3][-1] == 1050740615666453461
    # Swap the number of sequences and their length in the three-row example.
    other = count((3,)*5)
    assert other == inclusion_exclusion(5,3) == 14638956721
    result.append([5, 3, other])
    print('5 length-three sequences', f'{other:,}', 'alignments')
    write('alignment_counts.csv', ['sequences','length','alignments'], result)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable all checks.')
    table1()
    figure3()
    counts()
