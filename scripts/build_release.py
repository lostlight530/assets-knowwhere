"""Deterministic, offline release builder with an explicit source allowlist."""
import argparse
import base64
import csv
import hashlib
import io
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = 'assets_knowwhere'
VERSION = '0.1.0'
PACKAGE_FILES = tuple('knowledge_assets/' + n for n in (
    '__init__.py', '__main__.py', 'assets.py', 'asset_cli.py',
    'composition.py', 'sdk.py', 'records.py', 'bridge.py', 'atlas_cli.py'))
SOURCE_FILES = PACKAGE_FILES + (
    ".gitattributes",
    ".github/workflows/verify.yml",
    "ACCESSIBILITY.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    ".github/ISSUE_TEMPLATE/accessibility.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/research_proposal.yml",
    ".github/pull_request_template.md",
    ".gitignore",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "README.md",
    "contracts/maintenance.md",
    "docs/architecture.html",
    "docs/entities.json",
    "docs/evidence.html",
    "docs/geo.html",
    "docs/guides.html",
    "docs/index.html",
    "docs/intelligence.html",
    "docs/knowhere.html",
    "docs/knowhere.json",
    "docs/knowhere.md",
    "docs/llms.txt",
    "docs/robots-template.txt",
    "docs/site.css",
    "docs/sitemap.xml",
    "docs/sources.json",
    "docs/zh/architecture.html",
    "docs/zh/evidence.html",
    "docs/zh/geo.html",
    "docs/zh/guides.html",
    "docs/zh/index.html",
    "docs/zh/intelligence.html",
    "docs/zh/knowhere.html",
    "docs/zh/knowhere.md",
    "examples/native_demo.py",
    "examples/query_existing.py",
    "pyproject.toml",
    "research/01-native-knowledge/README.md",
    "research/01-native-knowledge/analysis/2026-12-01.md",
    "research/01-native-knowledge/analysis/2026-12-02.md",
    "research/01-native-knowledge/analysis/2026-12-03.md",
    "research/01-native-knowledge/analysis/2026-12-04.md",
    "research/01-native-knowledge/analysis/2026-12-05.md",
    "research/01-native-knowledge/cases/2026-12-01.md",
    "research/01-native-knowledge/cases/2026-12-02.md",
    "research/01-native-knowledge/cases/2026-12-03.md",
    "research/01-native-knowledge/cases/2026-12-04.md",
    "research/01-native-knowledge/cases/2026-12-05.md",
    "research/01-native-knowledge/contract.md",
    "research/01-native-knowledge/materials/2026-12-01.json",
    "research/01-native-knowledge/materials/2026-12-02.json",
    "research/01-native-knowledge/materials/2026-12-03.json",
    "research/01-native-knowledge/materials/2026-12-04.json",
    "research/01-native-knowledge/materials/2026-12-05.json",
    "research/01-native-knowledge/materials/baseline.json",
    "research/02-data-adaptation/README.md",
    "research/02-data-adaptation/analysis/2026-12-01.md",
    "research/02-data-adaptation/analysis/2026-12-02.md",
    "research/02-data-adaptation/analysis/2026-12-03.md",
    "research/02-data-adaptation/analysis/2026-12-04.md",
    "research/02-data-adaptation/analysis/2026-12-05.md",
    "research/02-data-adaptation/cases/2026-12-01.md",
    "research/02-data-adaptation/cases/2026-12-02.md",
    "research/02-data-adaptation/cases/2026-12-03.md",
    "research/02-data-adaptation/cases/2026-12-04.md",
    "research/02-data-adaptation/cases/2026-12-05.md",
    "research/02-data-adaptation/contract.md",
    "research/02-data-adaptation/experiments/replay_links_20261205.py",
    "research/02-data-adaptation/materials/2026-12-01.json",
    "research/02-data-adaptation/materials/2026-12-02.json",
    "research/02-data-adaptation/materials/2026-12-03.json",
    "research/02-data-adaptation/materials/2026-12-04.json",
    "research/02-data-adaptation/materials/2026-12-05.json",
    "research/03-knowhere-integration/README.md",
    "research/03-knowhere-integration/analysis/2026-12-01.md",
    "research/03-knowhere-integration/analysis/2026-12-02.md",
    "research/03-knowhere-integration/analysis/2026-12-03.md",
    "research/03-knowhere-integration/analysis/2026-12-04.md",
    "research/03-knowhere-integration/analysis/2026-12-05.md",
    "research/03-knowhere-integration/contract.md",
    "research/03-knowhere-integration/evidence/2026-12-01-evidence.json",
    "research/03-knowhere-integration/evidence/2026-12-02-evidence.json",
    "research/03-knowhere-integration/evidence/2026-12-03-evidence.json",
    "research/03-knowhere-integration/evidence/2026-12-04-evidence.json",
    "research/03-knowhere-integration/evidence/2026-12-05-evidence.json",
    "research/03-knowhere-integration/experiments/replay_pdf_geometry_20261204.py",
    "research/04-generative-engine-optimization/README.md",
    "research/04-generative-engine-optimization/analysis/2026-12-01.md",
    "research/04-generative-engine-optimization/analysis/2026-12-02.md",
    "research/04-generative-engine-optimization/analysis/2026-12-03.md",
    "research/04-generative-engine-optimization/analysis/2026-12-04.md",
    "research/04-generative-engine-optimization/analysis/2026-12-05.md",
    "research/04-generative-engine-optimization/contract.md",
    "research/04-generative-engine-optimization/materials/2026-12-01.json",
    "research/04-generative-engine-optimization/materials/2026-12-02.json",
    "research/04-generative-engine-optimization/materials/2026-12-03.json",
    "research/04-generative-engine-optimization/materials/2026-12-04.json",
    "research/04-generative-engine-optimization/materials/2026-12-05.json",
    "research/04-generative-engine-optimization/observation/guide.md",
    "research/04-generative-engine-optimization/observation/queries.json",
    "research/04-generative-engine-optimization/observation/schema.json",
    "research/04-generative-engine-optimization/registry/capabilities.json",
    "research/04-generative-engine-optimization/registry/entities.json",
    "research/04-generative-engine-optimization/registry/practices.json",
    "research/04-generative-engine-optimization/registry/sources.json",
    "research/05-audience-competitive-intelligence/README.md",
    "research/05-audience-competitive-intelligence/analysis/2026-12-01.md",
    "research/05-audience-competitive-intelligence/analysis/2026-12-02.md",
    "research/05-audience-competitive-intelligence/analysis/2026-12-03.md",
    "research/05-audience-competitive-intelligence/analysis/2026-12-04.md",
    "research/05-audience-competitive-intelligence/analysis/2026-12-05.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-01.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-02.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-03.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-04.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-05.md",
    "research/05-audience-competitive-intelligence/contract.md",
    "research/05-audience-competitive-intelligence/experiments/replay_handoff_20261205.py",
    "research/05-audience-competitive-intelligence/materials/2026-12-01.json",
    "research/05-audience-competitive-intelligence/materials/2026-12-02.json",
    "research/05-audience-competitive-intelligence/materials/2026-12-03.json",
    "research/05-audience-competitive-intelligence/materials/2026-12-04.json",
    "research/05-audience-competitive-intelligence/materials/2026-12-05.json",
    "research/05-audience-competitive-intelligence/strategy/2026-12-01.md",
    "research/05-audience-competitive-intelligence/strategy/2026-12-02.md",
    "research/05-audience-competitive-intelligence/strategy/2026-12-03.md",
    "research/05-audience-competitive-intelligence/strategy/2026-12-04.md",
    "research/05-audience-competitive-intelligence/strategy/2026-12-05.md",
    "research/01-native-knowledge/analysis/2026-12-06.md",
    "research/01-native-knowledge/analysis/2026-12-07.md",
    "research/01-native-knowledge/cases/2026-12-06.md",
    "research/01-native-knowledge/cases/2026-12-07.md",
    "research/01-native-knowledge/materials/2026-12-06.json",
    "research/01-native-knowledge/materials/2026-12-07.json",
    "research/02-data-adaptation/analysis/2026-12-06.md",
    "research/02-data-adaptation/analysis/2026-12-07.md",
    "research/02-data-adaptation/cases/2026-12-06.md",
    "research/02-data-adaptation/cases/2026-12-07.md",
    "research/02-data-adaptation/materials/2026-12-06.json",
    "research/02-data-adaptation/materials/2026-12-07.json",
    "research/03-knowhere-integration/analysis/2026-12-06.md",
    "research/03-knowhere-integration/analysis/2026-12-07.md",
    "research/03-knowhere-integration/evidence/2026-12-06-evidence.json",
    "research/03-knowhere-integration/evidence/2026-12-07-evidence.json",
    "research/04-generative-engine-optimization/analysis/2026-12-06.md",
    "research/04-generative-engine-optimization/analysis/2026-12-07.md",
    "research/04-generative-engine-optimization/materials/2026-12-06.json",
    "research/04-generative-engine-optimization/materials/2026-12-07.json",
    "research/05-audience-competitive-intelligence/analysis/2026-12-06.md",
    "research/05-audience-competitive-intelligence/analysis/2026-12-07.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-06.md",
    "research/05-audience-competitive-intelligence/cases/2026-12-07.md",
    "research/05-audience-competitive-intelligence/materials/2026-12-06.json",
    "research/05-audience-competitive-intelligence/materials/2026-12-07.json",
    "research/05-audience-competitive-intelligence/strategy/2026-12-06.md",
    "research/05-audience-competitive-intelligence/strategy/2026-12-07.md",
    "research/01-native-knowledge/analysis/2026-12-08.md",
    "research/01-native-knowledge/materials/2026-12-08.json",
    "research/02-data-adaptation/analysis/2026-12-08.md",
    "research/02-data-adaptation/materials/2026-12-08.json",
    "research/02-data-adaptation/materials/2026-12-09-cross-kind.json",
    "research/03-knowhere-integration/analysis/2026-12-08.md",
    "research/03-knowhere-integration/evidence/2026-12-08-evidence.json",
    "research/03-knowhere-integration/evidence/2026-12-09-evidence.json",
    "research/04-generative-engine-optimization/analysis/2026-12-08.md",
    "research/04-generative-engine-optimization/materials/2026-12-08.json",
    "research/05-audience-competitive-intelligence/analysis/2026-12-08.md",
    "research/05-audience-competitive-intelligence/materials/2026-12-08.json",
    "research/05-audience-competitive-intelligence/cases/2026-12-08.md",
    "research/05-audience-competitive-intelligence/strategy/2026-12-08.md",
    "research/README.md",
    "research/architecture.md",
    "research/verification.md",
    "scripts/build_release.py",
    "scripts/build_site.py",
    "scripts/check_ui.py",
    "scripts/discovery.py",
    "scripts/geo_ledger.py",
    "scripts/maintain.py",
    "scripts/observe.py",
    "scripts/site.css",
    "tests/test_adapter_links_20261205.py",
    "tests/test_assets.py",
    "tests/test_atlas_boundary.py",
    "tests/test_bridge.py",
    "tests/test_discovery.py",
    "tests/test_geo_measurement_20261205.py",
    "tests/test_integration_20261205.py",
    "tests/test_intelligence_handoff_20261205.py",
    "tests/test_interfaces.py",
    "tests/test_merge.py",
    "tests/test_native_identity_20261205.py",
    "tests/test_quality.py",
    "tests/test_records.py",
    "tests/test_release.py",
    "tests/test_sdk_policy.py",
)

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

def source_link_diagnostics(source=None, *, root=ROOT):
    """Classify relative Markdown links against the exact release allowlist.

    An absolute GitHub locator is an external reference, not an archive member.
    This check is offline and does not verify remote URL availability.
    """
    source = source_files() if source is None else source
    paths = set(source) | {'SHA256SUMS.txt'}
    dirs = {'.'}
    for name in paths:
        parent = posixpath.dirname(name)
        while parent and parent not in dirs:
            dirs.add(parent)
            parent = posixpath.dirname(parent)
    issues = []
    for name in sorted(source):
        if not name.endswith('.md'):
            continue
        body = source[name].decode('utf-8')
        for match in re.finditer(r'\]\(([^)\s]+)\)', body):
            target = match.group(1)
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
            if resolved.startswith('../') or resolved == '..' or resolved.startswith('/'):
                status = 'OUTSIDE_RELEASE_ROOT'
                advice = 'Use a repository-local archive member or an explicit absolute source locator'
            elif resolved in paths or resolved in dirs:
                continue
            elif (root / resolved).exists():
                status = 'GIT_ONLY_TARGET'
                advice = 'Use the canonical absolute GitHub locator (fixed commit for frozen evidence); do not expand the allowlist just to satisfy a link'
            else:
                status = 'MISSING_REPOSITORY_TARGET'
                advice = 'Correct the repository target or remove the invalid reference; do not bypass the release gate'
            issues.append({
                'source': name, 'line': body.count('\n', 0, match.start()) + 1,
                'target': target, 'resolved': resolved, 'status': status, 'advice': advice,
            })
    return issues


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
