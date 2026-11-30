import tempfile
import unittest
from pathlib import Path
from knowledge_assets.bridge import BridgeError

class AtlasBoundaryTests(unittest.TestCase):
    def test_no_core_imports(self):
        import ast
        root=Path(__file__).resolve().parents[1]
        for p in (root/'knowledge_assets').glob('*.py'):
            for node in ast.walk(ast.parse(p.read_text())):
                if isinstance(node,ast.Import): self.assertFalse(any(n.name.split('.')[0] in ('model_atlas','modelatlas') for n in node.names))
                if isinstance(node,ast.ImportFrom): self.assertNotIn((node.module or '').split('.')[0],('model_atlas','modelatlas'))

    def test_extended_csv_contract(self):
        import csv
        from knowledge_assets.bridge import CAT, CAT_EXTENDED, LED, export
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'input'; (a/'catalog').mkdir(parents=True)
            row=dict.fromkeys(CAT_EXTENDED,'private-extended-field')
            row.update(dict(zip(CAT,['Vision','Residual','Example','测试','Test','Classification','Strength','Limitation','Python','https://example.org/paper'])))
            row['entry_id']='MLDL-001'
            c=a/'catalog/model_catalog.csv'; l=a/'catalog/source_audit.csv'
            def write():
                with c.open('w',encoding='utf-8',newline='') as f:
                    w=csv.DictWriter(f,fieldnames=CAT_EXTENDED); w.writeheader();w.writerow(row)
            write()
            with l.open('w',encoding='utf-8',newline='') as f:
                csv.writer(f).writerows([LED,['MLDL-001','Vision','Example','https://example.org/paper','official_documentation','OFFICIAL_SOURCE_CONTENT_CHECKED_2026-11-20','2026-11-20','private-note']])
            out=Path(d)/'bundle'; self.assertEqual(export(a,out,'v1')['document_count'],1)
            self.assertNotIn('private-extended-field',(out/'MLDL-001.md').read_text())
            row['entry_id']='MLDL-002';write()
            with self.assertRaises(BridgeError):export(a,Path(d)/'bad','v2')
