"""One bounded offline verification entry. No external fetch or release."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
if __package__:
    from .discovery import audit_site
    from .build_release import source_manifest
else:
    from discovery import audit_site
    from build_release import source_manifest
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
        discovery=audit_site(site) if gen.returncode==0 else {'status':'FAILED'}
        manifest_ok=(ROOT/'SHA256SUMS.txt').read_bytes()==source_manifest()
        status={'local_tests':'PASS' if test.returncode==0 else 'FAILED','generated_site':'PASS' if match else 'FAILED','machine_discovery':discovery['status'],'source_manifest':'PASS' if manifest_ok else 'FAILED','upstream':'NOT_CHECKED_BY_THIS_COMMAND','live_service':'NOT_EXECUTED','geo_observations':'NOT_EXECUTED_BY_THIS_COMMAND','growth_outcomes':'NOT_MEASURED','release':'NOT_EXECUTED'}
        print(json.dumps(status,indent=2));return 0 if test.returncode==0 and match and discovery['status']=='PASS' and manifest_ok else 1
if __name__=='__main__':sys.exit(main())
