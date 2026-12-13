#!/usr/bin/env python3
"""Rebuild from the EARLIER pilot only, then compare with the verdict and own validation.
No web calls, organizer checker, calibration data, or official outcomes are used for fitting.
"""
import argparse
import datetime as dt
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
from fractions import Fraction as Q
import hashlib
import json
import os
from pathlib import Path
import shutil
import shlex
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / 'evidence'
PILOT = EVIDENCE / 'PC338_Research_Package.zip'
VALIDATION = EVIDENCE / 'PC338_Validation_Package.zip'
PILOT_HASH = '6ad9c3b98192c47e25bf39a54feb272b740a96b49eec9f84bbf90c524d2b1e68'
VAL_HASH = 'cb0c0d6e858e4028f055879caf8db245d20838712cdb5084ebbadfcbf434297d'
PRED_HASH = '47bdd3e1a0947c3cf294d1307197be337790322cd25a47d3729eca85e57bd6e5'
PRE = 'PC338_validation/'
sha = lambda data: hashlib.sha256(data).hexdigest()

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def note(*items):
    print(dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), *items, flush=True)

def run(folder, cmd):
    label = ' '.join('python3' if x == sys.executable else shlex.quote(x) for x in cmd)
    note('RUN', label)
    env = os.environ.copy()
    for k in ['PYTHONPATH','PYTHONHOME','PYTHONOPTIMIZE']:
        env.pop(k,None)
    env.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
    proc = subprocess.run(cmd, cwd=folder, env=env, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True)
    print(proc.stdout, end='',flush=True)
    require(proc.returncode == 0, 'Command failed')
    note('EXIT', proc.returncode)

def develop(folder):
    # Start with the first pilot archive. Do not provide any fitted forecast to fit.py.
    require(sha(PILOT.read_bytes()) == PILOT_HASH, 'Pilot archive mismatch')
    for name in ['fit.py','common.py','prediction.py']:
        shutil.copyfile(ROOT/'derivation'/name, folder/name)
    for name in ['results','reports']:
        (folder/name).mkdir()
    with zipfile.ZipFile(PILOT) as pilot:
        for seed in range(64):
            for n,h in [(24576,256),(32768,384)]:
                filename = 'results/20_%04d_%d_%d_0.25.csv' % (seed,n,h)
                (folder/filename).write_bytes(pilot.read('PC338/'+filename))
    note('Development inputs are 128 tables from 64 paired launch IDs in the first pilot.')
    note('No saved forecast, design targets, new simulations or organizer data staged.')
    # Regenerate the centering integral from its formula. It has no simulation inputs.
    code = ('import json; from prediction import theoretical; '
            'd,_=theoretical(); open("prediction.json","w").write(json.dumps(d))')
    run(folder, [sys.executable,'-c',code])
    output = folder/'forecast/forecast.json'
    require(not output.exists(), 'Fit would reuse a file')
    run(folder, [sys.executable,'fit.py'])
    refit = output.read_bytes()
    note('Regenerated forecast SHA-256', sha(refit))
    return refit

def ppb(data):
    f = json.loads(data)
    require(Q(f['bessel_weight']) == 0 and len(f['exponentials']) == 4, 'Unexpected form')
    terms = [(Q(c['weight']),Q(c['mean'])) for c in f['exponentials']]
    require(all(w>0 and Q(1,16)<=m<=16 for w,m in terms), 'Invalid mixture')
    require(sum(w for w,m in terms)==sum(w*m for w,m in terms)==1, 'Mass or mean not one')
    with localcontext() as ctx:
        ctx.prec=80
        dec=lambda v: D(v.numerator)/D(v.denominator)
        vals = [int((D(10**9)*sum(dec(w)*(-D(s)/dec(m)).exp() for w,m in terms))
                    .to_integral_value(rounding=ROUND_HALF_UP)) for s in (8,12,16,20,24)]
    return vals

def compare(refit,mac):
    submitted=(ROOT/'submission/forecast.json').read_bytes()
    require(sha(submitted)==PRED_HASH, 'Wrong submission')
    note('Submitted forecast SHA-256',sha(submitted))
    forecast=ppb(submitted)
    note('Exact mass and mean are both 1. Forecast in ppb',forecast)
    if refit is not None:
        require(ppb(refit)==forecast, 'Fresh fit differs at scoring precision')
        note('Refit equals submission byte for byte',refit==submitted)
        if refit!=submitted:
            print('Numerical build differs at sub-ppb precision. Keep the archived submission.',flush=True)
    raw=(ROOT/'check_output.txt').read_bytes()
    if mac is not None:
        require((mac/'submission/forecast.json').read_bytes()==submitted, 'Mac forecast differs')
        require((mac/'check_output.txt').read_bytes()==raw, 'Mac checker output differs')
        note('Original Mac forecast and output both match byte for byte.')
    v=json.loads(raw.strip().splitlines()[-1])
    require(v['forecast_ppb_intervals']==[[x,x] for x in forecast], 'Verdict probabilities differ')
    require(v['valid'] is True and v['improves_record'] is True and v['level']=='A' and
            v['milestone']=='L3' and v['score']==v['objective']==-18306, 'Verdict mismatch')
    note('Recorded verdict matches this forecast. No official score has been recomputed here.')
    require(sha(PILOT.read_bytes())==PILOT_HASH,'Pilot archive mismatch')
    require(sha(VALIDATION.read_bytes())==VAL_HASH,'Validation archive mismatch')
    with zipfile.ZipFile(VALIDATION) as val, zipfile.ZipFile(PILOT) as pilot:
        require(val.read(PRE+'forecast/forecast.json')==submitted,'Pre-check forecast differs')
        for name in ['fit.py','common.py','prediction.py','method.md','design.md','launch_appendix.md']:
            require(val.read(PRE+name)==(ROOT/'derivation'/name).read_bytes(), 'Archive mismatch '+name)
        for row in val.read(PRE+'FROZEN.sha256').decode().splitlines():
            digest,name=row.split()
            require(sha(val.read(PRE+name))==digest,'Frozen file changed '+name)
        count=0
        for name in val.namelist():
            if name.startswith(PRE+'results/20_') and '_40960_' not in name:
                require(val.read(name)==pilot.read('PC338/'+name[len(PRE):]),'Development table mismatch')
                count+=1
        require(count==128,'Wrong development table count')
        note('Both archives, 128 shared development tables and the four frozen files agree.')

def validation(root):
    # Only extract our own hash-pinned archive in a fresh directory.
    with zipfile.ZipFile(VALIDATION) as z:
        z.extractall(root)
    work=root/'PC338_validation'
    for name in ['evaluate.py','audit.py','report_numbers.py']:
        run(work,[sys.executable,name])
    get=lambda k: json.loads((work/'reports'/(k+'.json')).read_bytes())
    pair=get('paired')
    require((pair['wins'],pair['cases'],pair['score'],pair['dense_score'])==
            (162,162,-15000,-14933), 'Local comparison changed')
    note('Two-grid local comparisons',pair['wins'], '/',pair['cases'],'worst',pair['score'],
         'double density',pair['dense_score'])
    for n in ('24576','32768','40960'):
        grid=get('grid_'+n)
        note('Local grid',n,'launches',grid['launches'],'mean and 95% interval',grid['raw_mean_ci'],
             'worst',grid['score']['score'],'wins',grid['score']['wins'],'/',grid['score']['cases'])
    note('Local paired bootstrap fraction',pair['bootstrap']['negative_ceiling_share'])
    note('Independent rational scoring audit passed.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-only',action='store_true',help='Use only the Python standard library to check the archived forecast and verdict.')
    parser.add_argument('--mac',type=Path,help='Optional local result directory to compare. The path is not printed.')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        tmp=Path(folder)
        refit=None if args.check_only else develop(tmp)
        compare(refit,args.mac)
        if not args.check_only:
            validation(tmp/'simulations')
    note('Complete.')
