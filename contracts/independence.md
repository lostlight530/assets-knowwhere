# Product independence / 双产品隔离合同

Model Atlas core and this adapter are separately owned, released and governed products. The optional adapter is part of `assets-knowwhere` and is not Model Atlas core code. Never copy, import, vendor, execute or link core code, frontend, research methods implementation, training routines, experimental evidence, personal assets, workflows or release governance into this repository. Never make the core depend on the adapter, Knowhere or GEO, or write back to the core. No shared package or Git submodule. No implicit sync or discovery of core inputs. Core is not a runtime requirement for installing or using standalone discovery / SDK helpers.

The sole interoperability boundary is the original explicitly selected two CSV files (`catalog/model_catalog.csv` and `catalog/source_audit.csv`), read-only, allowlisted projection when the operator requests export. This is a data contract, not code reuse or endorsement. No model cards, CSV data, model weights, logs or evidence from the core ship in this release. Review rights before any external sharing. No reverse projection or rewriting of core claims. Core version identity and adapter version identity remain distinct. The full core archive is used only for private compatibility testing, never packaged. Source identity is not runtime evidence; local replay is not Knowhere retrieval.

中文：完整 Model Atlas 是独立科研软件，`assets-knowwhere` 是独立知识资产软件，Knowhere 互操作为可选能力；只允许显式读取原合同的两份 CSV；禁止复制、导入、运行或内嵌核心代码、前端、科研算法、训练流程及证据，不允许反向写入或将 GEO/Knowhere 依赖注入核心；两个产品不共享发布治理、身份或流量账本；适配器独立运行，数据互操作不等于代码复用或背书；

## Adapter ownership / 适配器维护归属

The adapter implementation is [bridge.py](../knowledge_assets/bridge.py), with commands in [atlas_cli.py](../knowledge_assets/atlas_cli.py). We maintain its input contract, restricted projection, release-bundle validation and local replay. Model Atlas maintains its own source data, research claims and release decisions. The adapter does not need the Atlas executable, frontend or Python packages.

本仓维护的是适配器，不是 Atlas 本体；适配器输出由本仓负责解释，但不能反向改写来源数据、继承来源的科研结论，或代替来源决定是否发布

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

中文：字段被接受不等于全部字段被采用；格式校验不等于重新查证来源事实；文本转义不等于内容安全审查；来源状态只是被读取与检查的输入声明，不是适配器自行完成的网络复核

## Bundle identity and local replay / 回放包身份与本地生命周期

- `export` writes a new bundle containing entry Markdown files and `manifest.json`; it does not overwrite an existing destination. Input CSV files are identified by digest, not copied into the bundle
- Each document has a byte digest. `release_id` hashes the manifest content excluding its own ID, including the explicit version label, input identities and document metadata. A label is not a digest; a changed label can change release identity even when projected text is unchanged
- Bundle loading checks the manifest, declared files, document checksums and UTF-8 decoding. A self-consistent bundle is not proof of authorship, a trusted signature or the truth of its source claims
- `publish` means local replay publication only: retain an immutable release directory and replace the namespace's `current` pointer. Replay namespace names are case-folded; do not assume differently cased names are separate stores
- A case-insensitively reused version label cannot name different retained contents in the same namespace. Explicit historical queries use the release ID; the current pointer is not a historical citation identity
- Query is local lexical matching, not a model benchmark or remote retrieval. Returned records retain `runtime_execution=NOT_ASSERTED`

中文：导出包、回放中的当前版本和历史引用分别管理；本地 `publish` 不上传、不部署、不对外宣告成功；摘要只证明与所记录字节一致，不证明来源可信、许可有效或模型已运行

## Preparing native assets / 准备原生资产

`prepare-native` requires explicitly selected, distinct existing entries. It validates the bundle and prepares cards through the generic native record boundary, using a source URN bound to the release ID and entry. It does not activate them, modify the replay current pointer, upload documents or establish remote bindings.

Preparation is per-card, not one all-or-nothing batch: failure can leave earlier cards prepared; an explicit retry is content-addressed and idempotent for unchanged input. The CLI constructs the native store before processing the bundle, so a failed invocation may leave an initialized database. Inspect actual results before cleanup; never infer that an error left no local files.

中文：准备入库与激活必须分开，原生内容版本与适配器发布包身份必须分开；批量准备中途失败不能假定零写入，也不能自动删除已经准备的版本

## Increment identity / 增量身份

A label-only change can produce a different bundle `release_id` without changing projected document bytes. Preparing that document in the same native namespace changes its source URN and full native revision; its text digest may stay identical. Count a new logical asset, changed text, changed release identity and changed source metadata separately. Retain historical references; do not count re-export or re-preparation as new model knowledge. See the fixture in [test_bridge.py](../tests/test_bridge.py) and [case index](../research/verification.md).

中文：仅版本标签变化可改变回放包身份和原生来源 URN，从而改变完整版本摘要，但正文摘要可保持相同；逻辑资产、正文变化、来源变化及包身份分别统计；不把重复导出计为新增模型知识，保留历史引用

## Maintenance and recovery / 维护与恢复

Keep approved input identities, validated bundles and retained local release directories according to the operator's retention policy; private source CSVs remain with their owner. No automatic upstream sync, reverse projection, history purge or retention schedule is implemented. If publication is interrupted, inspect the `.publish-lock`, retained releases and current pointer before deciding recovery; do not blindly remove a lock or invent an automatic repair guarantee.

Input-schema changes require an explicit adapter contract review before adoption. Preserve current/historical identity separation and fail-closed behavior. Native runtime changes follow [runtime.md](runtime.md); optional remote plans follow [knowhere-integration.md](knowhere-integration.md), not an expanded Atlas authority.

中文：维护适配器不等于维护 Atlas；只因上游新增字段，不代表本仓必须自动接受；恢复、清理与对外分享由操作者明确决定，本合同不授予额外写入或发布权限
