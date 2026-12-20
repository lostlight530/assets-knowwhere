import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from knowledge_assets.bridge import BridgeError, export, publish, query

CAT = ["domain","family","model_or_variant","zh_summary","en_summary","tasks","strengths","limitations","implementation_ecosystem","primary_reference"]
LEDGER = ["entry_id","domain","model_or_variant","reference_urls","source_kind","audit_status","checked_at","audit_note"]
WRN = "https://arxiv.org/abs/1605.07146"
OTHER = "https://arxiv.org/abs/1611.05431"

class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.atlas = self.root / "atlas"
        (self.atlas / "catalog").mkdir(parents=True)
        self.store = self.root / "store"
        self.write()

    def write(self, *, summary="Residual family", reference=OTHER, references=f"{OTHER} ; {WRN}",
              entry="MLDL-048", status=None, strengths="Fast", limitations="Not a benchmark",
              checked_at="2026-11-20"):
        if status is None:
            status = f"OFFICIAL_SOURCE_CONTENT_CHECKED_{checked_at}"
        with (self.atlas/"catalog/model_catalog.csv").open("w",encoding="utf-8",newline="") as out:
            csv.writer(out).writerows([CAT,["Vision","Residual","ResNeXt / Wide ResNet","残差",summary,"Vision",strengths,limitations,"PyTorch",reference]])
        with (self.atlas/"catalog/source_audit.csv").open("w",encoding="utf-8",newline="") as out:
            csv.writer(out).writerows([LEDGER,[entry,"Vision","ResNeXt / Wide ResNet",references,"paper_or_research_record",status,checked_at,"private note must not be exported"]])

    def bundle(self, version="v1", directory="bundle"):
        return export(self.atlas, self.root/directory, version)

    def test_deterministic_and_minimal(self):
        (self.atlas/"history").mkdir()
        (self.atlas/"history/private.md").write_text("secret_history")
        a,b=self.bundle(),self.bundle(directory="again")
        self.assertEqual(a,b)
        files = {p.name:p.read_bytes() for p in (self.root/"bundle").iterdir()}
        self.assertEqual(files, {p.name:p.read_bytes() for p in (self.root/"again").iterdir()})
        self.assertNotIn(b"secret_history", b"".join(files.values()))
        self.assertNotIn(b"private note", b"".join(files.values()))
        self.assertEqual(a["document_count"],1)

    def test_source_identity_and_card_projection_change_independently(self):
        # Synthetic test inputs, not a reconstruction of a historical source row.
        base = self.bundle()
        base_doc = base["documents"][0]
        base_card = (self.root / "bundle/MLDL-048.md").read_bytes()
        cases = (
            ("strengths", {"strengths": "Unprojected field sentinel"},
             "model_catalog.csv", None),
            ("limitations", {"limitations": "Synthetic scope note"},
             "model_catalog.csv", b"- limitations: Synthetic scope note"),
            ("checked", {"checked_at": "2026-11-21"},
             "source_audit.csv", b"Source identity checked: 2026-11-21"),
            ("references", {"references": f"{OTHER} ; https://example.org/new-reference"},
             "source_audit.csv", b"<https://example.org/new-reference>"),
        )
        for label, changes, source_name, marker in cases:
            with self.subTest(field=label):
                self.write(**changes)
                variant = self.bundle(directory=label)
                changed_sources = {
                    path for path, digest in base["source_files"].items()
                    if variant["source_files"][path] != digest
                }
                self.assertEqual(changed_sources, {f"catalog/{source_name}"})
                self.assertNotEqual(variant["release_id"], base["release_id"])
                card = (self.root / label / "MLDL-048.md").read_bytes()
                card_digest = variant["documents"][0]["document_sha256"]
                self.assertIn(b"Runtime execution: NOT_ASSERTED", card)
                if marker is None:
                    self.assertEqual(card, base_card)
                    self.assertEqual(card_digest, base_doc["document_sha256"])
                else:
                    self.assertNotEqual(card, base_card)
                    self.assertNotEqual(card_digest, base_doc["document_sha256"])
                    self.assertIn(marker, card)

    def test_release_citations_and_idempotency(self):
        a=self.bundle()
        self.assertEqual(publish(self.root/"bundle",self.store,"atlas"),a["release_id"])
        self.assertEqual(publish(self.root/"bundle",self.store,"atlas"),a["release_id"])
        self.write(summary="New width comparison")
        b=self.bundle("v2","next")
        publish(self.root/"next",self.store,"atlas")
        current=query(self.store,"atlas","Wide ResNet")
        old=query(self.store,"atlas","Wide ResNet",a["release_id"])
        self.assertEqual(current[0]["release_id"],b["release_id"])
        self.assertEqual(old[0]["release_id"],a["release_id"])
        self.assertIn(WRN, old[0]["reference_urls"])
        self.assertEqual(old[0]["entry_id"],"MLDL-048")
        self.assertEqual(old[0]["runtime_execution"],"NOT_ASSERTED")
        self.assertNotEqual(old[0]["document_sha256"],current[0]["document_sha256"])
        self.assertEqual(query(self.store,"atlas","nonexistent"),[])
        with self.assertRaises(BridgeError):
            query(self.store,"other","Wide ResNet")

    def test_label_only_change_preserves_text_identity(self):
        from knowledge_assets.assets import AssetStore
        from knowledge_assets.bridge import prepare_native

        paths = [self.atlas/'catalog'/name for name in ('model_catalog.csv', 'source_audit.csv')]
        before = [p.read_bytes() for p in paths]
        first = self.bundle('v1')
        second = self.bundle('v2', 'next')
        self.assertNotEqual(first['release_id'], second['release_id'])
        self.assertEqual(first['source_files'], second['source_files'])
        self.assertEqual(first['documents'], second['documents'])
        self.assertEqual((self.root/'bundle/MLDL-048.md').read_bytes(),
                         (self.root/'next/MLDL-048.md').read_bytes())
        native = AssetStore(self.root/'native.sqlite')
        ns, entry = 'atlas', 'MLDL-048'
        a = prepare_native(self.root/'bundle', native, ns, [entry])['documents'][0]
        b = prepare_native(self.root/'next', native, ns, [entry])['documents'][0]
        self.assertNotEqual(a['revision'], b['revision'])
        self.assertEqual(a['document_sha256'], b['document_sha256'])
        old = native.read(ns, entry, a['revision'])
        new = native.read(ns, entry, b['revision'])
        self.assertEqual(old['citation']['content_sha256'], new['citation']['content_sha256'])
        self.assertNotEqual(old['source'], new['source'])
        self.assertEqual(native.head(ns, entry)['generation'], 0)
        native.activate(ns, entry, a['revision'], expected_generation=0)
        native.activate(ns, entry, b['revision'], expected_generation=1)
        self.assertEqual(native.read(ns, entry, a['revision']), old)
        publish(self.root/'bundle', self.store, ns)
        publish(self.root/'next', self.store, ns)
        self.assertEqual(query(self.store, ns, 'Wide ResNet')[0]['release_id'], second['release_id'])
        self.assertEqual(query(self.store, ns, 'Wide ResNet', first['release_id'])[0]['release_id'],
                         first['release_id'])
        self.assertEqual([p.read_bytes() for p in paths], before)

    def test_multiple_namespaces_remain_independent(self):
        a=self.bundle()
        publish(self.root/"bundle",self.store,"atlas-a")
        self.write(summary="Revision")
        b=self.bundle("v2","next")
        publish(self.root/"next",self.store,"atlas-b")
        self.assertEqual(query(self.store,"atlas-a","Wide ResNet")[0]["release_id"],a["release_id"])
        self.assertEqual(query(self.store,"atlas-b","Wide ResNet")[0]["release_id"],b["release_id"])

    def test_nonpublic_url_or_inconsistent_source_fails(self):
        for kwargs in ({"reference":"file:///secret"}, {"references":WRN}, {"references":f"{OTHER} ; https://localhost/admin"}, {"references":f"{OTHER} ; https://user:secret@example.org/"},{"references":f"{OTHER} ; https://example.org/?access_token=secret"}):
            with self.subTest(kwargs=kwargs):
                self.write(**kwargs)
                with self.assertRaises(BridgeError):
                    self.bundle()
                self.assertFalse((self.root/"bundle").exists())

    def test_path_injection_and_forged_status_fails(self):
        for kwargs in ({"entry":"../escape"}, {"status":"RUNTIME_PASS"}):
            with self.subTest(kwargs=kwargs):
                self.write(**kwargs)
                with self.assertRaises(BridgeError): self.bundle()

    def test_input_symlink_refused(self):
        source=self.atlas/"catalog/source_audit.csv"
        target=self.root/"ledger.csv"
        source.rename(target)
        try:
            source.symlink_to(target)
        except OSError as exc:
            if getattr(exc, 'winerror', None) == 1314:
                self.skipTest('Windows host does not grant symlink creation privilege')
            raise
        with self.assertRaises(BridgeError): self.bundle()

    def test_tampered_next_release_never_publishes(self):
        a=self.bundle()
        publish(self.root/"bundle",self.store,"atlas")
        self.write(summary="New")
        self.bundle("v2","next")
        (self.root/"next/MLDL-048.md").write_text("modified")
        with self.assertRaises(BridgeError): publish(self.root/"next",self.store,"atlas")
        self.assertEqual(query(self.store,"atlas","Wide ResNet")[0]["release_id"],a["release_id"])

    def test_different_content_cannot_reuse_release_label(self):
        a=self.bundle()
        publish(self.root/"bundle",self.store,"atlas")
        self.write(summary="New")
        self.bundle("v1","next")
        with self.assertRaises(BridgeError): publish(self.root/"next",self.store,"atlas")
        self.assertEqual(query(self.store,"atlas","Wide ResNet")[0]["release_id"],a["release_id"])

    def test_sdk_plan_requires_explicit_entries_and_never_uploads(self):
        manifest=self.bundle()
        base=[sys.executable,"-m","knowledge_assets", "atlas","sdk-plan","--bundle",str(self.root/"bundle"),"--namespace","atlas"]
        bad=subprocess.run(base+["--entry","../escape"],capture_output=True,text=True,check=False)
        self.assertEqual(bad.returncode,2)
        result=subprocess.run(base+["--entry","MLDL-048"],capture_output=True,text=True,check=True)
        plan=json.loads(result.stdout)
        self.assertEqual(plan["mode"],"PLAN_ONLY_NOT_EXECUTED")
        self.assertEqual(plan["release_id"],manifest["release_id"])
        self.assertEqual(len(plan["documents"]),1)
        row=plan["documents"][0]
        self.assertEqual(row["create"]["source_type"],"file")
        self.assertEqual(row["create"]["namespace"],plan["qualified_namespace"])
        self.assertEqual(row["create"]["file_name"],"MLDL-048.md")
        self.assertEqual(row["sha256"],manifest["documents"][0]["document_sha256"])
        self.assertFalse(self.store.exists())

    def test_cli_invalid_inputs_are_nonzero_and_dont_create_output(self):
        result = subprocess.run([sys.executable, "-m", "knowledge_assets", "atlas", "export", "--atlas", str(self.root/"missing"), "--output", str(self.root/"out"), "--version","v1"], capture_output=True,text=True,check=False)
        self.assertEqual(result.returncode,2)
        self.assertFalse((self.root/"out").exists())
        self.assertNotIn("Traceback",result.stderr)

if __name__ == "__main__":
    unittest.main()
