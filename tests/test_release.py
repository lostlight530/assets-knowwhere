import csv
import hashlib
import io
import posixpath
import re
import base64
import unittest
import zipfile
from urllib.parse import unquote, urlsplit
from scripts.build_release import artifacts, SOURCE_FILES

class ReleaseTests(unittest.TestCase):
    def test_repeat_bytes_and_source_allowlist(self):
        a, b = artifacts(), artifacts()
        self.assertEqual(a, b)
        for name, raw in a.items():
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                self.assertIsNone(z.testzip())
                self.assertTrue(all(not n.startswith('/') and '..' not in n.split('/') for n in z.namelist()))
                if name.endswith('-source.zip'):
                    self.assertEqual(set(z.namelist()), set(SOURCE_FILES) | {'SHA256SUMS.txt'})

    def test_release_keeps_research_and_human_publication_separate(self):
        filenames = set(SOURCE_FILES)
        self.assertTrue({
            'CODE_OF_CONDUCT.md', 'SECURITY.md', 'ACCESSIBILITY.md',
            '.github/pull_request_template.md',
            'research/03-knowhere-integration/evidence/2026-12-08-evidence.json',
        }.issubset(filenames))
        self.assertFalse({
            name for name in filenames
            if name.startswith('research/')
            and {'content', 'practice'}.intersection(name.split('/')[2:-1])
        })

    def test_source_zip_relative_markdown_targets_exist(self):
        raw = artifacts()['assets-knowwhere-source.zip']
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            paths = set(z.namelist())
            dirs = {'.'}
            for name in paths:
                parent = posixpath.dirname(name)
                while parent and parent not in dirs:
                    dirs.add(parent)
                    parent = posixpath.dirname(parent)
            missing = []
            for name in sorted(paths):
                if not name.endswith('.md'):
                    continue
                for target in re.findall(r'\]\(([^)\s]+)\)', z.read(name).decode('utf-8')):
                    url = urlsplit(target)
                    if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
                        continue
                    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
                    if resolved not in paths and resolved not in dirs:
                        missing.append(f'{name} -> {target}')
            self.assertFalse(missing, '\n'.join(missing))

    def test_wheel_record_hashes(self):
        raw = next(v for k, v in artifacts().items() if k.endswith('.whl'))
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            record = next(n for n in z.namelist() if n.endswith('/RECORD'))
            rows = list(csv.reader(io.StringIO(z.read(record).decode())))
            self.assertEqual({r[0] for r in rows}, set(z.namelist()))
            for name, checksum, size in rows:
                if name == record: continue
                body = z.read(name)
                encoded = base64.urlsafe_b64encode(hashlib.sha256(body).digest()).rstrip(b'=').decode()
                self.assertEqual(checksum, 'sha256='+encoded)
                self.assertEqual(int(size), len(body))

    def test_project_identity_and_compatibility(self):
        outputs = artifacts()
        self.assertEqual(set(outputs), {'assets-knowwhere-source.zip', 'assets_knowwhere-0.1.0-py3-none-any.whl'})
        with zipfile.ZipFile(io.BytesIO(outputs['assets_knowwhere-0.1.0-py3-none-any.whl'])) as z:
            metadata = z.read('assets_knowwhere-0.1.0.dist-info/METADATA').decode()
            self.assertIn('\nName: assets-knowwhere\n', metadata)
            self.assertIn('\nLicense: MIT\n', metadata)
            self.assertIn(b'MIT License', z.read('assets_knowwhere-0.1.0.dist-info/LICENSE'))
            entries = z.read('assets_knowwhere-0.1.0.dist-info/entry_points.txt').decode().splitlines()
            self.assertIn('assets-knowwhere = knowledge_assets.asset_cli:main', entries)
            self.assertIn('knowhere-assets = knowledge_assets.asset_cli:main', entries)
        with zipfile.ZipFile(io.BytesIO(outputs['assets-knowwhere-source.zip'])) as z:
            self.assertTrue(z.read('README.md').startswith(b'# assets-knowwhere\n'))
            self.assertIn(b'name = "assets-knowwhere"', z.read('pyproject.toml'))
            self.assertFalse(any(n.startswith(('history/', 'evidence/', 'distribution/')) for n in z.namelist()))
