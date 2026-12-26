"""Build the archived 2006 program in a temporary directory and verify its bundled example."""
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile

root = Path(__file__).resolve().parents[1]
out = root/'build'
out.mkdir(exist_ok=True)
archive = root/'software/original/mavid-package-2.0.4.tar.gz'
if sha256(archive.read_bytes()).hexdigest() != '9cfb216635ba463e8cb6de4e5e661c9e9c6d408af50a449af018ebfd11cf896a':
    raise ValueError('Unexpected archive. Check provenance/manifest.csv.')

def fasta(file):
    result = {}
    for entry in file.read_text().split('>')[1:]:
        label,*lines = entry.splitlines()
        if label.strip() in result:
            raise ValueError('Duplicate example label')
        result[label.strip()] = ''.join(lines)
    return result

with tempfile.TemporaryDirectory(dir=out) as tmp:
    with tarfile.open(archive) as files:
        for member in files:
            if member.isdir():
                continue
            path = Path(tmp)/member.name
            if not member.isfile() or not path.resolve().is_relative_to(Path(tmp)):
                raise ValueError(member.name)
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_bytes(files.extractfile(member).read())
    code = Path(tmp)/'mavid-package-2.0.4'
    if (code/'Copyright').read_bytes() != (archive.parent/'Copyright').read_bytes():
        raise ValueError('Copyright notice differs from the original')
    compiler = os.environ.get('CXX','c++')
    # C++17 sequences the right-hand side before the assignment target.
    # The historical headers use register, which Clang rejects by default.
    flags = [f'CPP={compiler}', 'CPP_OPTIONS=-std=c++17 -Wno-register -O2']
    with (out/'example.log').open('w') as log:
        def run(*args):
            subprocess.run(args, cwd=code, stdout=log,stderr=subprocess.STDOUT,check=True)
        run(compiler,'--version')
        run('make','-C','bioc','bioc',*flags)
        run('make','-C','mavid','mavid',*flags,'LINK_OPTIONS=-L../bioc -lbioc -lm')
        examples = code/'examples'
        subprocess.run(['../mavid/mavid','tree','seqs'],cwd=examples,timeout=30,
                       stdout=log,stderr=subprocess.STDOUT,check=True)
    raw = fasta(examples/'seqs')
    aligned = fasta(examples/'mavid.mfa')
    lines = (examples/'mavid.phy').read_text().splitlines()
    phy = {p[0]:''.join(p[1:]) for p in map(str.split,lines[1:]) if p}
    if not (len(raw)==6 and raw=={k:v.replace('-','') for k,v in aligned.items()}
            and lines[0].split()==['6','11'] and aligned==phy
            and all(len(v)==11 for v in aligned.values())
            and all(set(col)!={'-'} for col in zip(*aligned.values()))):
        raise ValueError('The bundled example failed alignment checks.')
    for name in ('mavid.mfa','mavid.phy'):
        shutil.copyfile(examples/name, out/name)
    shutil.copyfile(code/'Copyright',out/'Copyright')
print('Verified 6 input records, 11 columns and agreement between FASTA and PHYLIP.')
