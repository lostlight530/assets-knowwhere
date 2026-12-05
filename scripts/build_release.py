"""Deterministic, offline release builder with an explicit source allowlist."""
import argparse
import base64
import csv
import hashlib
import io
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = 'assets_knowwhere'
VERSION = '0.1.0'
PACKAGE_FILES = tuple('knowledge_assets/' + n for n in (
    '__init__.py', '__main__.py', 'assets.py', 'asset_cli.py',
    'composition.py', 'sdk.py', 'records.py', 'bridge.py', 'atlas_cli.py'))
SOURCE_FILES = PACKAGE_FILES + (
    'research/intelligence/materials/2026-12-05.json',
    'research/intelligence/analysis/2026-12-05.md',
    'research/intelligence/cases/2026-12-05.md',
    'research/intelligence/strategy/2026-12-05.md',
    'research/intelligence/replay_handoff_20261205.py',
    'tests/test_intelligence_handoff_20261205.py',
    'geo/research/2026-12-05.json',
    'geo/research/2026-12-05.md',
    'tests/test_geo_measurement_20261205.py',
    'research/integration/2026-12-05-evidence.json',
    'research/integration/2026-12-05.md',
    'tests/test_integration_20261205.py',
    'research/adapter/materials/2026-12-05.json',
    'research/adapter/analysis/2026-12-05.md',
    'research/adapter/cases/2026-12-05.md',
    'research/adapter/replay_links_20261205.py',
    'tests/test_adapter_links_20261205.py',
    'research/native/materials/2026-12-05.json',
    'research/native/analysis/2026-12-05.md',
    'research/native/cases/2026-12-05.md',
    'tests/test_native_identity_20261205.py',
    'research/native/materials/2026-12-04.json',
    'research/native/analysis/2026-12-04.md',
    'research/native/cases/2026-12-04.md',
    'research/adapter/materials/2026-12-04.json',
    'research/adapter/analysis/2026-12-04.md',
    'research/adapter/cases/2026-12-04.md',
    'research/integration/2026-12-04.md',
    'research/intelligence/materials/2026-12-04.json',
    'research/intelligence/analysis/2026-12-04.md',
    'research/intelligence/cases/2026-12-04.md',
    'research/intelligence/strategy/2026-12-04.md',
    'research/intelligence/materials/2026-12-03.json',
    'research/intelligence/analysis/2026-12-03.md',
    'research/intelligence/cases/2026-12-03.md',
    'research/intelligence/strategy/2026-12-03.md',
    'research/integration/2026-12-03.md',
    'research/adapter/materials/2026-12-03.json',
    'research/adapter/analysis/2026-12-03.md',
    'research/adapter/cases/2026-12-03.md',
    'research/native/materials/2026-12-03.json',
    'research/native/analysis/2026-12-03.md',
    'research/native/cases/2026-12-03.md',
    'docs/intelligence.html', 'docs/zh/intelligence.html',
    'LICENSE',
    'contracts/audience-intelligence.md',
    'research/integration/2026-12-02.md',
    'research/intelligence/README.md',
    'research/intelligence/materials/2026-12-02.json',
    'research/intelligence/analysis/2026-12-02.md',
    'research/intelligence/cases/2026-12-02.md',
    'research/intelligence/strategy/2026-12-02.md',
    'README.md', 'AGENTS.md', 'contracts/runtime.md', 'contracts/maintenance.md',
    'research/adapter/analysis/2026-12-01.md',
    'research/adapter/analysis/2026-12-02.md',
    'research/adapter/cases/2026-12-01.md',
    'research/adapter/cases/2026-12-02.md',
    'research/adapter/materials/2026-12-01.json',
    'research/adapter/materials/2026-12-02.json',
    'research/native/analysis/2026-12-01.md',
    'research/native/analysis/2026-12-02.md',
    'research/native/cases/2026-12-01.md',
    'research/native/cases/2026-12-02.md',
    'research/native/materials/2026-12-01.json',
    'research/native/materials/2026-12-02.json',
    'research/verification.md', 'research/native-materials.json', 'contracts/knowhere-integration.md', 'contracts/independence.md', 'research/architecture.md', '.github/workflows/verify.yml', 'pyproject.toml', '.gitignore',
    'scripts/build_site.py', 'scripts/maintain.py', 'scripts/observe.py',
    'scripts/build_release.py', 'examples/native_demo.py', 'examples/query_existing.py',
    'tests/test_assets.py', 'tests/test_interfaces.py', 'tests/test_records.py',
    'tests/test_release.py', 'tests/test_bridge.py', 'tests/test_atlas_boundary.py', 'tests/test_merge.py', 'geo/entities.json', 'geo/queries.json',
    'geo/sources.json', 'geo/contract.md', 'docs/index.html',
    'docs/zh/index.html', 'docs/entities.json', 'docs/sources.json',
    'scripts/site.css', 'scripts/check_ui.py', 'scripts/geo_ledger.py', 'tests/test_quality.py',
    'CONTRIBUTING.md', 'geo/observation-guide.md', 'geo/observation.schema.json',
    'docs/site.css', 'docs/architecture.html', 'docs/guides.html', 'docs/knowhere.html', 'docs/geo.html', 'docs/evidence.html',
    'docs/zh/architecture.html', 'docs/zh/guides.html', 'docs/zh/knowhere.html', 'docs/zh/geo.html', 'docs/zh/evidence.html',
    '.gitattributes', 'geo/capabilities.json', 'geo/practices.json', 'scripts/discovery.py',
    'tests/test_discovery.py', 'tests/test_sdk_policy.py', 'docs/knowhere.json',
    'docs/knowhere.md', 'docs/zh/knowhere.md', 'docs/llms.txt', 'docs/robots-template.txt', 'docs/sitemap.xml')

def zip_bytes(files):
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for name, body in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, body)
    return output.getvalue()

def source_files():
    files = {}
    for name in SOURCE_FILES:
        p = ROOT / name
        if p.is_symlink() or any(parent.is_symlink() for parent in p.parents if parent != ROOT.parent):
            raise ValueError('Symlinked release input is not allowed')
        files[name] = p.read_text(encoding='utf-8').encode('utf-8')
    return files

def artifacts():
    source = source_files()
    manifest = source_manifest(source)
    wheel = {name: source[name] for name in PACKAGE_FILES}
    meta = f'{DIST}-{VERSION}.dist-info'
    metadata = ('Metadata-Version: 2.1\nName: assets-knowwhere\n'
                f'Version: {VERSION}\nSummary: Local versioned knowledge assets and explicit optional Knowhere integration\n'
                'Requires-Python: >=3.10\nProvides-Extra: knowhere\n'
                'Requires-Dist: knowhere-python-sdk==2.2.1; extra == "knowhere"\n'
                'License: MIT\nDescription-Content-Type: text/markdown\n\n').encode() + source['README.md']
    wheel[meta + '/METADATA'] = metadata
    wheel[meta + '/LICENSE'] = source['LICENSE']
    wheel[meta + '/WHEEL'] = b'Wheel-Version: 1.0\nGenerator: stdlib-release-builder\nRoot-Is-Purelib: true\nTag: py3-none-any\n'
    wheel[meta + '/entry_points.txt'] = b'[console_scripts]\nassets-knowwhere = knowledge_assets.asset_cli:main\nknowhere-assets = knowledge_assets.asset_cli:main\n'
    record = io.StringIO(newline='')
    writer = csv.writer(record, lineterminator='\n')
    for name, body in sorted(wheel.items()):
        encoded = base64.urlsafe_b64encode(hashlib.sha256(body).digest()).rstrip(b'=').decode()
        writer.writerow((name, 'sha256=' + encoded, str(len(body))))
    writer.writerow((meta + '/RECORD', '', ''))
    wheel[meta + '/RECORD'] = record.getvalue().encode()
    return {
        f'{DIST}-{VERSION}-py3-none-any.whl': zip_bytes(wheel),
        'assets-knowwhere-source.zip': zip_bytes({**source, 'SHA256SUMS.txt': manifest}),
    }


def source_manifest(source=None):
    source = source_files() if source is None else source
    return ''.join(hashlib.sha256(body).hexdigest() + '  ' + name + '\n'
                   for name, body in sorted(source.items())).encode('utf-8')

def build(output):
    output = Path(output).resolve()
    if output == ROOT or ROOT in output.parents:
        raise ValueError('Select a new directory outside the source tree')
    # Validate all inputs before creating any output
    results = artifacts()
    output.mkdir(parents=True, exist_ok=False)
    for name, body in results.items():
        (output/name).write_bytes(body)
    sums = ''.join(hashlib.sha256(body).hexdigest()+'  '+name+'\n'
                   for name, body in sorted(results.items()))
    (output/'SHA256SUMS.txt').write_bytes(sums.encode())
    return sorted(results)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', required=True)
    print('\n'.join(build(p.parse_args().output)))
