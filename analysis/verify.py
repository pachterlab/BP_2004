"""Check the repository against both independently typeset versions of Table 1."""
import argparse
import bisect
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import tarfile

from reproduce import DATA, ROOT


def check_manifest():
    with (ROOT/'provenance/manifest.csv').open() as src:
        files = list(csv.DictReader(src))
    for item in files:
        if item['path']:
            contents = (ROOT/item['path']).read_bytes()
            assert len(contents) == int(item['bytes']), item
            assert sha256(contents).hexdigest() == item['sha256'], item
    print('Archive hashes verified for', sum(bool(i['path']) for i in files), 'files in the repository.')


def read_preprint():
    # In the arXiv PostScript each number is a sequence of bitmap glyph
    # references. This key was transcribed visually from the rendered table.
    # Both 4U and 0D draw a seven. Coordinates here are specific to this file.
    marks = dict(zip('0W 2K 0G 5D 7O 5I 6Y 4U 0D 4I 3X 7M'.split(), '01234567789-'))
    ps = (ROOT/'manuscript/artwork/Table1.ps').read_text('ascii')
    starts = sorted({float(x) for x in re.findall(
        r'^([\d.]+) 2244 [\d.]+ 5404.8 re', ps, re.M) if float(x)>1000})
    assert len(starts)==20
    grid = [['']*20 for _ in range(40)]
    for x, y, code in re.findall(
            r'^(\d+) (\d+) (?:\d+ \d+ /)?([A-Za-z0-9]+)(?: ,|\n\$C)', ps, re.M):
        if int(x) < starts[0]:
            continue
        i = round((7544-int(y))/135.12)
        j = bisect.bisect_right(starts, int(x))-1
        assert 0 <= i < 40 and 0 <= j < 20
        grid[i][j] += marks[code]
    assert all(s=='-' or s.isdigit() for row in grid for s in row)
    return grid


def verify_table(pdf):
    with (DATA/'table1_journal.csv').open() as f:
        journal = list(csv.reader(f))[1:]
    assert read_preprint() == [[v or '-' for v in row[2:]] for row in journal]
    print('Preprint and journal transcription agree on 420 values and 380 dashes.')
    if pdf:
        page = subprocess.check_output(['pdftotext','-f','5','-l','5','-layout',str(pdf),'-'],
                                       encoding='utf-8')
        rows = [line.replace('—','-').split() for line in page.splitlines()
                if line.strip().startswith(('MAVID ', 'MLAGAN ')) and len(line.split())==22]
        assert rows == [[v or '-' for v in row] for row in journal]
        print('Journal PDF p. 697 matches the journal transcription, including row labels.')


def verify_workbooks(folder):
    import xlrd
    book = xlrd.open_workbook(str(folder/'Figure2.xls')).sheet_by_name('Sheet1')
    with (DATA/'figure3.csv').open() as f:
        assert [int(r['exons']) for r in csv.DictReader(f)] == book.col_values(0)
    combined = xlrd.open_workbook(str(folder/'combinedtable.xls')).sheet_by_index(0)
    assert (combined.nrows,combined.ncols) == (40,21)
    for offset, file in enumerate(('mavidtable.txt','mlagantable.txt')):
        for i, line in enumerate((DATA/'original'/file).read_text().splitlines()):
            label,*tokens = line.split()
            values = combined.row_values(2*i+offset)
            assert label.replace('_',' ')==values[0]
            assert list(map(float,tokens))==values[1:]
    print('Six Figure2.xls counts and all 800 early workbook fields verified.')


def verify_arxiv(tar):
    with tarfile.open(tar) as archive:
        for file in sorted((ROOT/'manuscript/artwork').glob('*.ps')):
            assert archive.extractfile(file.name).read() == file.read_bytes()
        text = archive.extractfile('mavid_ps.tex').read().decode('ascii')
        assert text == (ROOT/'manuscript/mavid_ps.tex').read_text('ascii')
    print('All five graphics match arXiv byte for byte. TeX matches after newline normalization.')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--journal',type=Path,help='Caltech copy of 693.full.pdf. Requires pdftotext.')
    parser.add_argument('--arxiv',type=Path,help='Original source tarball for q-bio/0311018v1.')
    parser.add_argument('--workbooks',type=Path,help='Directory containing the two original Excel files. Requires xlrd.')
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O so that verification checks are enabled.')
    check_manifest()
    verify_table(args.journal)
    if args.arxiv:
        verify_arxiv(args.arxiv)
    if args.workbooks:
        verify_workbooks(args.workbooks)
