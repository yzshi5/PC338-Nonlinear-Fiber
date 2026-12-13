"""Emit a fresh JSONL command log to stdout. No network or official replay."""
import datetime, hashlib, json, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
for argv in [['trace/check_evidence.py'],['reproduce.py']]:
    start=now()
    p=subprocess.run([sys.executable,'-I',*argv],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    end=now()
    if p.returncode:
        raise SystemExit('Command failed. Inspect the failed step in a local shell.')
    text=p.stdout.decode('utf-8')
    if any(t in text for t in ['/Users/','/workspace/','/home/','/tmp/','hf_', 'ghp_', 'Bearer ']):
        raise SystemExit('Review output for paths or credentials before saving.')
    print(json.dumps(dict(record='post-verdict independent-data reanalysis',started_utc=start,ended_utc=end,
                     command=['python3','-I',*argv],python=sys.version.split()[0],
                     combined_output=text,output_sha256=hashlib.sha256(p.stdout).hexdigest(),
                     exit_code=p.returncode),ensure_ascii=False),flush=True)
