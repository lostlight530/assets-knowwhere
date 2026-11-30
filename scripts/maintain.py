"""One bounded offline verification entry. No external fetch or release."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
ROOT=Path(__file__).resolve().parents[1]

def files(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}

def main():
    with tempfile.TemporaryDirectory() as d:
        site=Path(d)/'site'
        test=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=ROOT,capture_output=True,text=True)
        print(test.stdout+test.stderr,file=sys.stderr,end='')
        gen=subprocess.run([sys.executable,str(ROOT/'scripts/build_site.py'),'--output',str(site)],cwd=ROOT,capture_output=True,text=True)
        if gen.returncode:print(gen.stderr,file=sys.stderr)
        match=gen.returncode==0 and files(site)==files(ROOT/'docs')
        status={'local_tests':'PASS' if test.returncode==0 else 'FAILED','generated_site':'PASS' if match else 'FAILED','upstream':'NOT_CHECKED_BY_THIS_COMMAND','live_service':'NOT_EXECUTED','geo_observations':'NOT_EXECUTED_BY_THIS_COMMAND','release':'NOT_EXECUTED'}
        print(json.dumps(status,indent=2));return 0 if test.returncode==0 and match else 1
if __name__=='__main__':sys.exit(main())
