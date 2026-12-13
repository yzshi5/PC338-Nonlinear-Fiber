"""Check a PC-338 reconstruction locally with the Python standard library.
No original session is assumed. Hashes test consistency, not independent priority.
"""
import csv
import json
import hashlib
from datetime import datetime
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
TRACE = ROOT / 'trace'
sha = lambda x: hashlib.sha256(x).hexdigest()
def check(value, label):
    if not value:
        raise ValueError(label)

def manifest():
    files = {}
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, name = line.split('  ', 1)
        p = ROOT/name
        check(name not in files and not p.is_symlink() and ROOT in p.resolve().parents, 'Unsafe file path')
        check(sha(p.read_bytes()) == h, 'File differs from manifest: '+name)
        files[name]=h
    print('Repository manifest verified.',len(files),'listed files.')
    return files

def main():
    with (TRACE/'archive_inventory.csv').open(newline='') as f:
        listing=list(csv.DictReader(f))
    check(len(listing)==584, 'Unexpected inventory size')
    tables={}
    for name in ('PC338_Research_Package.zip','PC338_Validation_Package.zip'):
        rows=[x for x in listing if x['archive']==name]
        with ZipFile(ROOT/'evidence'/name) as z:
            check(sorted(x['member'] for x in rows)==sorted(z.namelist()),'Archive member list')
            check(len(z.namelist())==len(set(z.namelist())),'Duplicates')
            for row in rows:
                path=row['member']
                info=z.getinfo(path)
                check(info.file_size==int(row['bytes']),'File size')
                check(row['zip_time_unspecified_zone']==datetime(*info.date_time).isoformat(),'ZIP time')
                check(row['sha256']==sha(z.read(path)),'Member hash')
                short=path.split('/',1)[1]
                if short.startswith('results/'):
                    tables.setdefault(short,[]).append(row['sha256'])
            prefix=rows[0]['member'].split('/')[0]+'/'
            for line in z.read(prefix+'MANIFEST.sha256').decode().splitlines():
                digest, member=line.split('  ',1)
                check(digest==sha(z.read(prefix+member)), 'Inner manifest failed')
            if name.startswith('PC338_Validation'):
                for line in z.read(prefix+'FROZEN.sha256').decode().splitlines():
                    digest, member=line.split('  ',1)
                    check(digest==sha(z.read(prefix+member)), 'Freeze check failed')
                check(z.read(prefix+'forecast/forecast.json')==(ROOT/'submission/forecast.json').read_bytes(),'Forecast')
            print(name,len(rows),'members verified.')
    overlap=[v for v in tables.values() if len(v)==2]
    check(len(overlap)==128 and all(v[0]==v[1] for v in overlap),'Development overlap')
    print('Identical development tables in both archives:',len(overlap))
    times=[x['source_file_mtime_utc'] for x in listing if '/results/30_' in x['member']]
    check(len(times)==176 and all(times),'Fresh tables')
    def when(suffix):
        a=[x['source_file_mtime_utc'] for x in listing if x['member']=='PC338_validation/'+suffix]
        check(len(a)==1 and a[0],'Missing source time')
        return a[0]
    print('Reported source modification times, UTC')
    print('Forecast:',when('forecast/forecast.json'))
    print('Freeze manifest:',when('FROZEN.sha256'))
    print('Earliest fresh result:',min(times))
    check(when('forecast/forecast.json')<=when('FROZEN.sha256')<min(times),'Recorded order')
    entries=[json.loads(x) for x in (TRACE/'reconstructed_steps.jsonl').read_text().splitlines()]
    check(len(entries)==14 and [r['id'] for r in entries]==list(range(1,15)),'Reconstruction entries')
    for item in entries:
        p=ROOT/item['output']
        check(ROOT in p.resolve().parents and sha(p.read_bytes())==item['sha256'],'Log mismatch')
    print('Preserved output hashes verified:',len(entries))
    with (TRACE/'milestones.csv').open(newline='') as f:
        for r in csv.DictReader(f):
            name=r['file']
            if name=='forecast.json' or name.startswith(('PC338_Research_', 'PC338_Validation_')):
                p=ROOT/('submission' if name=='forecast.json' else 'evidence')/name
                check(sha(p.read_bytes())==r['source_sha256'],'Milestone hash')
    print('Timestamps describe saved files and cannot establish what the agent read or when.')
    print('No organizer checker or restricted benchmark data were used in these checks.')

if __name__=='__main__':
    main()
    if (ROOT/'MANIFEST.sha256').is_file():
        manifest()
