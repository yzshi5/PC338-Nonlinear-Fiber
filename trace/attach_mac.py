"""Add only validated local-run metadata to a NEW ZIP without running any checker.

Run from the extracted repository: python3 -I trace/attach_mac.py /path/to/PC338_result_FOLDER
No network access. No private folder names or unrecognized fields are copied.
"""
from pathlib import Path
import argparse, datetime, json, re, sys, zipfile
if __name__ == '__main__':
    sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_evidence import ROOT, sha, check, manifest

def inspect(folder):
    pred=(ROOT/'submission/forecast.json').read_bytes()
    out=(ROOT/'check_output.txt').read_bytes()
    check(sha(pred)=='47bdd3e1a0947c3cf294d1307197be337790322cd25a47d3729eca85e57bd6e5','Forecast identity mismatch.')
    check(sha(out)=='de56eb11fad725811dae806a501fa9c8822bc4f8b35ebd0004d64bbf239b0244','Expected output mismatch.')
    check((folder/'submission/forecast.json').read_bytes()==pred,'Different Mac forecast.')
    check((folder/'check_output.txt').read_bytes()==out,'Different Mac output. Check the original before publishing.')
    src=(folder/'run.json').read_bytes()
    data=json.loads(src)
    base={
        'task':'PC-000338',
        'revision':'c8eaa2a1b604f4106a012d66f660644cbb6a8568',
        'forecast_sha256':sha(pred),'output_sha256':sha(out),
        'exit_code':0,'forecast_unchanged':True,
        'input_sha256':{
            'check.py':'ddec487d3883cb4ad342040e64d158c3c467814337861dd866972fe206e52688',
            'records.json':'b752e106f760d80620420ba9a39c65051c2976142fa814c144f8905d68424ff9',
            'benchmark.json':'64af4db44a6cfc04e2aa1ca086b4e3d52120b00f1894e4e1e2ae30dd66988a9b',
            'bessel_bounds.json':'f70a2cdc7b61daffab4cea2597f52533e3e1460967f6e15d5af0490dfc7fe49e'
        }
    }
    for k,v in base.items():
        check(type(data[k]) is type(v) and data[k]==v,'Unexpected run field: '+k)
    check(re.fullmatch(r'3\.\d{1,2}\.\d{1,3}',data['python']),'Unexpected Python version.')
    base['python']=data['python']
    for k in ['started_utc','ended_utc']:
        x=data[k]
        check(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?\+00:00',x),'Unexpected UTC timestamp.')
        datetime.datetime.fromisoformat(x)
        base[k]=x
    check(datetime.datetime.fromisoformat(base['ended_utc'])>=datetime.datetime.fromisoformat(base['started_utc']),'Reversed execution timestamps.')
    base['source_record_sha256']=sha(src)
    base['provenance']='Allowlisted fields from the original local run.json. Original forecast and raw checker output matched this repository byte for byte. Self-reported local record, no external attestation.'
    return (json.dumps(base,indent=2)+'\n').encode()

def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('result_dir',type=Path)
    args=parser.parse_args()
    files=manifest()
    name='trace/mac_run.json'
    check(name not in files,'A Mac record is already included.')
    blob=inspect(args.result_dir)
    dest=ROOT.parent/'PC338_with_mac.zip'
    check(not dest.exists(),'PC338_with_mac.zip already exists. No files changed.')
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for path,digest in files.items():
            raw=(ROOT/path).read_bytes()
            check(sha(raw)==digest,'Source changed during packaging.')
            z.writestr('PC338_with_mac/'+path,raw)
        z.writestr('PC338_with_mac/'+name,blob)
        files[name]=sha(blob)
        z.writestr('PC338_with_mac/MANIFEST.sha256',''.join(files[n]+'  '+n+'\n' for n in sorted(files)))
    print('Verified the original Mac forecast and checker output. Saved PC338_with_mac.zip next to the extracted folder. No upload or checker rerun.')

if __name__=='__main__':
    try:
        run()
    except (KeyError, OSError, ValueError, TypeError) as exc:
        if isinstance(exc, OSError):
            print('Stopped. Check the local directory and required files (run.json, check_output.txt and submission/forecast.json).',file=sys.stderr)
        else:
            print('Stopped.',str(exc) if type(exc)==ValueError else 'Local record format mismatch.',file=sys.stderr)
        sys.exit(2)
