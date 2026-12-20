# Native knowledge source inventory / 原生知识原始库存

This inventory contains independently authored, attributed knowledge records. It is input for an explicitly selected local store, not an active database, a set of external standards reproduced in full, or a release package

这里保存自主写作的双语知识条目，按事实出处引用，不复制规范原文或把应用示例冒充观察。由操作者选择本地存储接入，不自动激活、不上传

| Intake layer / 入库层 | Distinct asset IDs / 独立逻辑资产 | Evidence / 依据 |
| --- | ---: | --- |
| Existing / 既有 | 58 | [Undated baseline / 基线](../materials/baseline.json) has 6 records; Dec 1–7 dated input arrays have 52, counted by distinct `asset_id` |
| Added Dec 20 / 本批新增 | 58 | [Typed records / 四字段记录](records-2026-12-20.json) |
| Combined / 合计 | 116 | Count logical IDs once, not citations, titles, revisions, daily archives or examples |

Five source slices: repository-native preparation, lookup and audit (13); W3C PROV-O and Web Annotation (13); JSON Schema 2020-12 and RO-Crate 1.1 (13); JSON, URI and language-tag interchange rules (13); HTTP representation and validation boundaries (6). Each item states a practical application and retains a source URL. Standards descriptions do not imply repository conformance or runtime feature support

五组原始记录分别覆盖本仓原生行为、证据溯源与引文定位、结构验证与研究打包、数据交换与语言标记、HTTP 表示与回读。标准说明不等于本仓已实现该标准；目录与日度分析、实验、读物继续独立，不计作新日档

## Prepare a disposable local copy / 本地准备示例

From the repository root, the following prepares only this batch into a temporary database. It reopens every revision by exact ID; it does not activate the records or import them into a working store

在仓库根目录运行以下示例，只将本批准备到临时数据库，并按精确修订回读；不激活、不接入工作库

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import json
from knowledge_assets.assets import AssetStore
from knowledge_assets.records import prepare_record

path = Path("research/01-native-knowledge/inventory/records-2026-12-20.json")
rows = json.loads(path.read_text(encoding="utf-8"))
with TemporaryDirectory() as tmp:
    store = AssetStore(Path(tmp) / "native.sqlite")
    for row in rows:
        revision = prepare_record(store, "native-stock", row)
        assert store.read("native-stock", row["asset_id"], revision)["text"] == row["text"]
    print(store.audit("native-stock"))
```
