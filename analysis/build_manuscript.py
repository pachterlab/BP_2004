"""Typeset the November 2003 preprint. Original files remain unchanged."""
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
src = root/'manuscript'
out = root/'build'
out.mkdir(exist_ok=True)
env = dict(os.environ, SOURCE_DATE_EPOCH='1068718360', FORCE_SOURCE_DATE='1', TZ='UTC')
with tempfile.TemporaryDirectory(dir=out) as tmp:
    work = Path(tmp)
    for ps in (src/'artwork').glob('*.ps'):
        shutil.copyfile(ps,work/ps.name)
    # Original file has classic Macintosh CR newlines. No psfig macros are used.
    tex = (src/'mavid_ps.tex').read_text('ascii')
    tex = tex.replace(r'\usepackage{psfig}', r'\date{13 November 2003}')
    (work/'mavid.tex').write_text(tex, encoding='ascii')
    with (out/'manuscript.log').open('w') as log:
        def run(*args):
            subprocess.run(args, cwd=work, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
        for _ in range(2):
            run('latex','-interaction=nonstopmode','-halt-on-error','-no-shell-escape','mavid.tex')
        if re.search('undefined references|Citation .+ undefined', (work/'mavid.log').read_text()):
            raise ValueError('Unresolved references. See build/manuscript.log')
        run('dvips','-R2','-t','letter','-o','mavid.ps','mavid.dvi')
        run('ps2pdf','-dSAFER','mavid.ps','mavid.pdf')
        shutil.copyfile(work/'mavid.pdf',out/'MAVID-preprint.pdf')
print('Wrote build/MAVID-preprint.pdf')
