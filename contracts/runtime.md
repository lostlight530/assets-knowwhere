# Native knowledge asset contract

- Authority: caller-selected input. Namespace and asset IDs are logical identifiers, not access tokens. Database path is explicitly chosen; no scans or automatic ingestion.
- Prepare: validate text/source, compute canonical JSON SHA-256, store immutable body and lexical tokens transactionally. No network dereferencing. Prepared content is not searchable.
- Activate: require expected generation, verify body digest and index, atomically update head. Generation prevents ABA/stale writers. Repeating an already-active revision with the current generation is a no-op.
- Archive: guarded head removal; preserve revision for explicit historical read. A historical read can return archived or prepared content; it is not proof of public availability.
- Search: one read transaction, include null means all eligible local assets, empty means none, excludes win. Rank by distinct query-token overlap; deterministic asset-ID tie break. Not BM25 or semantic retrieval. Missing/corrupt active data fails instead of silently substituting a version.
- Evidence: citations bind namespace, asset, revision, source and text digest; integrity is not source truth, signature or remote provenance.
- Composition: explicit local revision and remote ID binding. Separate remote and local evidence, no implicit identity equivalence, no fallback. Projection plans are not publication. The asset store never imports the SDK.
- Limits: SQLite single-host, trusted local filesystem, no multi-tenant ACL, no distributed durability claims, no PDF parsing, graph, or production equivalence. No automatic purge; future retention policy needs explicit authorization.

中文：准备与激活分离，版本与索引一起核验，当前指针采用代数 CAS，查询使用同一事务快照，归档保留历史引用；命名空间是本地逻辑范围而非安全隔离；外部组合必须显式绑定，不把远端响应当作本地证据，不隐式降级；此合同仅约束独立本地实现

## Native ownership / 原生维护归属

Native knowledge assets include source-attributed knowledge materials, subject analysis and practical applications, in addition to the lifecycle implementation. [Public records](../research/native-materials.json) provide the current material baseline and [verification](../research/verification.md) identifies existing cases. Independent knowledge production is research-question-driven; the runtime accepts the resulting explicit records regardless of subject. Data adaptation has its own input-driven contract.

中文：原生资产包括独立知识素材、专题分析、应用案例及运行内核；研究问题驱动知识生产，原生接口接受明确记录，不限定知识主题；数据适配另有输入合同

The implementation authority is [assets.py](../knowledge_assets/assets.py), with the explicit record boundary in [records.py](../knowledge_assets/records.py) and command handling in [asset_cli.py](../knowledge_assets/asset_cli.py). This module owns the local asset lifecycle, not the Atlas CSV schema, remote publication state or GEO evidence ledger. It runs without Atlas data, a Knowhere service, credentials or a model.

本模块只维护本地资产生命周期，不拥有 Atlas 数据定义、远端发布状态或 GEO 证据账本；不依赖外部产品在线，也不因存在适配器而自动导入任何资料

## Identity and state / 身份与状态

| Identity | Meaning / 含义 |
|---|---|
| `namespace + asset_id` | Logical asset identity; the same content can belong to separate assets / 逻辑资产身份，相同内容可以属于不同资产 |
| `revision` | SHA-256 of canonical schema/title/text/source JSON; changing any body field changes identity / 规范化正文对象的摘要，正文任一字段变化都会改变身份 |
| `generation` | Compare-and-swap counter on the current head, not a content version or date / 当前指针的并发控制计数，不是内容版本号或日期 |
| `content_sha256` | Text-only digest in a citation, distinct from the full revision digest / 引用中的纯文本摘要，不等于完整版本摘要 |

Prepare stores a revision without changing the head. Activate selects an explicitly named, checked revision with the expected generation. Archive removes current visibility but retains revisions. Read resolves an explicit revision regardless of whether it is prepared, active or archived. Search considers active heads only. Thus stored, active, searchable, cited and externally published are not interchangeable states.

准备只保存版本，激活才改变当前指针；归档只撤下当前可检索状态，不删除历史；显式历史读取可以读到未激活或已归档内容；曾被引用不代表现在仍处于激活状态，更不代表已经对外发布

## Input and retrieval contract / 输入与检索约束

- `prepare_record` accepts exactly `asset_id`, `title`, `text`, `source`; the namespace is supplied separately. No directory discovery, format conversion or automatic metadata completion
- Namespace and asset identifiers use 1–80 ASCII letters/digits/dot/underscore/hyphen, starting with a letter or digit. Titles, text and source must be nonblank strings; current limits are 500 title characters, 2,000,000 UTF-8 text bytes and 2,048 source characters
- A source is a local assertion using the accepted HTTPS/URN form, never fetched or authenticated by this store. Do not put secrets in source metadata
- Search defaults to at most 10 results and accepts a limit of 1–100. It case-folds word tokens and individual CJK characters; distinct query-token overlap determines score, then asset ID breaks ties
- `include=None` means all eligible assets in the selected namespace; an empty include means none; excludes win. Scope controls retrieval, not filesystem access or tenant authorization

中文：输入由调用者明确提供，不扫描、不补全、不自动理解文件；检索是确定性的本地词法基线，不把分数当作概率、语义相似度或事实可信度；范围过滤不等于权限系统

## Failure and maintenance / 失败与维护

- A stale generation requires a fresh `head` read and an explicit decision, not blind retries. Repeating the already-current revision with the current generation is a no-op
- A corrupt candidate is not activated; corrupt eligible active content makes search fail instead of falling back or silently omitting it. Audit reports the stored snapshot and does not repair it
- Each native operation owns a transaction; a sequence of CLI commands is not one batch transaction. Do not claim end-to-end atomicity across modules
- Keep the chosen database and the identifiers needed by callers for historical readback. Backups require an operator-managed SQLite-consistent method; copying a live file or deleting WAL/SHM is not a backup policy supplied by this module
- The current interface has no revision purge, schema-migration workflow, backup/restore command or retention scheduler

中文：并发冲突先读现状再决策，损坏先报告而非静默修复；维护本模块不能替其他模块改发布指针或清除历史；备份、恢复、迁移和保留期限由操作者另行管理，不以文档描述冒充已有能力

## Database opening / 数据库打开模式

| Operation / 操作 | Mode / 模式 | Initialization / 初始化 |
|---|---|---|
| `prepare`, `atlas prepare-native` | Writable / 可写 | May create the selected database / 可创建指定数据库 |
| `head`, `read`, `search`, `audit` | SQLite `mode=ro` | Existing database only / 只打开已有数据库 |
| `activate`, `archive` | SQLite `mode=rw` | Existing database, no schema initialization / 不建库、不补建结构 |

`AssetStore(path, create=False)` is read-only; `create=False, read_only=False` opens existing data writable. If omitted, `read_only` defaults to `not create`. Creation is limited to construction; later transactions require the file to exist. The selected path is resolved once at construction, so subsequent operations on the same store do not follow changes to the process working directory. This is path continuity under a trusted local filesystem, not protection against file replacement or filesystem attacks.

中文：路径缺失是错误，不是空知识库；初始化许可不延续到后续事务，文件删除后不会被静默重建；构造时固定数据库绝对路径，后续工作目录变化不会切换存储对象；这不是针对文件替换或不可信文件系统的安全隔离

## Read-only audit

`AssetStore(path, create=False).audit(namespace)` and the CLI `audit` inspect an existing namespace snapshot: stored revision body hashes, revision-body schema, token index and head references/generations. This is not complete SQLite schema validation. A failed audit reports issues without repair; it is not a filesystem security check, full database forensic analysis, or claim of truth. No network. CLI returns 1 for reported integrity issues and 2 for malformed invocation/storage errors.
