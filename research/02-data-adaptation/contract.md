# Data adaptation and product independence / 数据适配与产品独立

Model Atlas and `assets-knowwhere` are independently maintained products. The adapter belongs to `assets-knowwhere`. The implemented interoperability contract reads two explicitly selected files, `catalog/model_catalog.csv` and `catalog/source_audit.csv`, and projects only the documented fields. It requires neither the Model Atlas executable nor its frontend, training code or research environment. Input ownership, release identity and research evidence remain with the source product; the adapter owns its transformation and derived artifacts. It does not write to the source or implicitly synchronize it.

Implementation: [bridge.py](../../knowledge_assets/bridge.py) and [atlas_cli.py](../../knowledge_assets/atlas_cli.py)

## Input-driven research / 输入驱动研究

Unlike native knowledge production, adapter research begins with existing data. Its materials describe actual input structure, semantics and provenance; its analysis examines alignment, quality, transformation and useful derived knowledge; its cases demonstrate conversion, retrieval, versioned replay and application. The historical 128-card case is the current real-data compatibility baseline, not a delivered or persistent corpus. Additional datasets inform research; new runtime formats require implementation and validation.

## Explicit input and projection / 显式输入与投影

| Surface | Current contract / 当前约束 |
|---|---|
| Input root | Caller-selected Atlas directory; only the two named CSV files are read / 调用者显式指定根目录，只读取约定双 CSV |
| CSV schema | Exact ordered headers matching `CAT` or `CAT_EXTENDED`, and `LED`, in `bridge.py`; no guessed future columns / 按现有字段与顺序识别，不猜测未来格式 |
| Alignment | One-to-one `(domain, model_or_variant)` mapping; distinct valid ledger entry IDs; extended catalog IDs must agree / 双表逐项一致，扩展目录中的 ID 必须与来源表相符 |
| Source metadata | Checked date, matching source-check status, accepted source kind and supported reference URLs / 日期、状态、来源类型和引用格式必须满足现有校验 |
| Projected body | `domain`, `family`, `model_or_variant`, `zh_summary`, `en_summary`, `tasks`, `limitations` / 仅投影这些正文白名单字段 |
| Provenance | Entry ID, checked date, source kind, references and the two input-file digests / 附条目身份、来源元数据和双 CSV 摘要 |

Accepting the extended CSV header does not mean exporting every extended field or validating all its research content. For example, extended source-note fields are not projected as research evidence. Each input file is currently bounded at 2,000,000 bytes. Catalog text is escaped for Markdown structure; that does not make arbitrary content trustworthy or safe instructions for an agent.

## Bundle identity and local replay / 回放包身份与本地生命周期

- `export` writes a new bundle containing entry Markdown files and `manifest.json`; it does not overwrite an existing destination. Input CSV files are identified by digest, not copied into the bundle
- Each document has a byte digest. `release_id` hashes the manifest content excluding its own ID, including the explicit version label, input identities and document metadata. A label is not a digest; a changed label can change release identity even when projected text is unchanged
- Bundle loading checks the manifest, declared files, document checksums and UTF-8 decoding. A self-consistent bundle is not proof of authorship, a trusted signature or the truth of its source claims
- `publish` means local replay publication only: retain an immutable release directory and replace the namespace's `current` pointer. Replay namespace names are case-folded; do not assume differently cased names are separate stores
- A case-insensitively reused version label cannot name different retained contents in the same namespace. Explicit historical queries use the release ID; the current pointer is not a historical citation identity
- Query is local lexical matching, not a model benchmark or remote retrieval. Returned records retain `runtime_execution=NOT_ASSERTED`

## Preparing native assets / 准备原生资产

`prepare-native` requires explicitly selected, distinct existing entries. It validates the bundle and prepares cards through the generic native record boundary, using a source URN bound to the release ID and entry. It does not activate them, modify the replay current pointer, upload documents or establish remote bindings.

Preparation is per-card, not one all-or-nothing batch: failure can leave earlier cards prepared; an explicit retry is content-addressed and idempotent for unchanged input. The CLI constructs the native store before processing the bundle, so a failed invocation may leave an initialized database. Inspect actual results before cleanup; never infer that an error left no local files.

## Increment identity / 增量身份

A label-only change can produce a different bundle `release_id` without changing projected document bytes. Preparing that document in the same native namespace changes its source URN and full native revision; its text digest may stay identical. Count a new logical asset, changed text, changed release identity and changed source metadata separately. Retain historical references; do not count re-export or re-preparation as new model knowledge. See the fixture in [test_bridge.py](../../tests/test_bridge.py) and [case index](../verification.md).

## Maintenance and recovery / 维护与恢复

Keep approved input identities, validated bundles and retained local release directories according to the operator's retention policy; private source CSVs remain with their owner. No automatic upstream sync, reverse projection, history purge or retention schedule is implemented. If publication is interrupted, inspect the `.publish-lock`, retained releases and current pointer before deciding recovery; do not blindly remove a lock or invent an automatic repair guarantee.

Input-schema changes require an explicit adapter contract review before adoption. Preserve current/historical identity separation and fail-closed behavior. Native runtime changes follow [Native contract](../01-native-knowledge/contract.md); optional remote plans follow [Integration contract](../03-knowhere-integration/contract.md), the separate integration contract.

## Knowledge and evidence / 知识与证据

Professional research: Actual input identity, schema, denominator, transformations, derived results and replay. Human knowledge: Input-driven data explanation, calculations, version comparison and applied interpretation. The human layer offers complete explanation in each language; the professional layer preserves evidence and methodological depth according to its own question

专业科研：真实输入身份、结构、分母、转换、派生结果与复算；人类知识：数据结构解释、实际计算、版本比较与应用解读；人类层以中英文分别完整表达，科研层按自己的研究问题保留证据与方法深度

## Record cadence / 记录周期

Daily / 日度: `analysis`, `materials`, `cases`, `content` — one corresponding record per logical date in each named directory / 每个所列目录每个逻辑日一份对应记录

As needed / 按需: [Area evidence and cycle index](README.md#record-cadence-and-current-window--记录周期与当前窗口) — one active record per ten-day cycle; historic replay assets and receipts retain their own identity / 十天每类只维护一份周期记录；历史脚本与回执保留，不重复计数
