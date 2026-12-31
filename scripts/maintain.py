"""One bounded offline verification entry. No external fetch or release."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
if __package__:
    from .discovery import audit_site
    from .build_release import source_files, source_link_diagnostics, source_manifest
else:
    from discovery import audit_site
    from build_release import source_files, source_link_diagnostics, source_manifest
ROOT=Path(__file__).resolve().parents[1]

def files(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}

def preflight(*, source=None, root=ROOT):
    """Check the actual source membership and manifest before tests or builds."""
    try:
        source=source_files() if source is None else source
        issues=source_link_diagnostics(source, root=root)
    except (OSError, ValueError, UnicodeError) as error:
        return {'source_links':'NOT_EXECUTED','source_manifest':'NOT_EXECUTED',
                'source_link_issues':[], 'source_input_error':str(error)}
    status={'source_links':'FAILED' if issues else 'PASS',
            'source_link_issues':issues}
    try:
        manifest_ok=(root/'SHA256SUMS.txt').read_bytes()==source_manifest(source)
        status['source_manifest']='PASS' if manifest_ok else 'FAILED'
    except OSError as error:
        status.update(source_manifest='FAILED', source_manifest_error=str(error))
    return status

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preflight', action='store_true',
                        help='Check source ZIP link closure and manifest only')
    args=parser.parse_args()
    initial=preflight()
    ready=initial['source_links']=='PASS' and initial['source_manifest']=='PASS'
    if args.preflight:
        print(json.dumps(initial,indent=2))
        return 0 if ready else 1
    status={'local_tests':'NOT_EXECUTED','generated_site':'NOT_EXECUTED',
            'machine_discovery':'NOT_EXECUTED',**initial,
            'upstream':'NOT_CHECKED_BY_THIS_COMMAND','live_service':'NOT_EXECUTED',
            'geo_observations':'NOT_EXECUTED_BY_THIS_COMMAND',
            'growth_outcomes':'NOT_MEASURED','release':'NOT_EXECUTED'}
    if not ready:
        print(json.dumps(status,indent=2))
        return 1
    with tempfile.TemporaryDirectory() as d:
        site=Path(d)/'site'
        test=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=ROOT,capture_output=True,text=True)
        print(test.stdout+test.stderr,file=sys.stderr,end='')
        gen=subprocess.run([sys.executable,str(ROOT/'scripts/build_site.py'),'--output',str(site)],cwd=ROOT,capture_output=True,text=True)
        if gen.returncode:print(gen.stderr,file=sys.stderr)
        match=gen.returncode==0 and files(site)==files(ROOT/'docs')
        discovery=audit_site(site) if gen.returncode==0 else {'status':'FAILED'}
        manifest_ok=(ROOT/'SHA256SUMS.txt').read_bytes()==source_manifest()
        status.update(local_tests='PASS' if test.returncode==0 else 'FAILED',
                      generated_site='PASS' if match else 'FAILED',
                      machine_discovery=discovery['status'],
                      source_manifest='PASS' if manifest_ok else 'FAILED')
        print(json.dumps(status,indent=2))
        return 0 if test.returncode==0 and match and discovery['status']=='PASS' and manifest_ok else 1

if __name__=='__main__':sys.exit(main())
