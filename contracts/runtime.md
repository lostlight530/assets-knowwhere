# Native knowledge asset contract

- Authority: caller-selected input. Namespace and asset IDs are logical identifiers, not access tokens. Database path is explicitly chosen; no scans or automatic ingestion.
- Prepare: validate text/source, compute canonical JSON SHA-256, store immutable body and lexical tokens transactionally. No network dereferencing. Prepared content is not searchable.
- Activate: require expected generation, verify body digest and index, atomically update head. Generation prevents ABA/stale writers. Repeating an already-active revision with the current generation is a no-op.
- Archive: guarded head removal; preserve revision for explicit historical read. A historical read can return archived or prepared content; it is not proof of public availability.
- Search: one read transaction, include null means all eligible local assets, empty means none, excludes win. Rank by distinct query-token overlap; deterministic asset-ID tie break. Not BM25 or semantic retrieval. Missing/corrupt active data fails instead of silently substituting a version.
- Evidence: citations bind namespace, asset, revision, source and text digest; integrity is not source truth, signature or remote provenance.
- Composition: explicit local revision and remote ID binding. Separate remote and local evidence, no implicit identity equivalence, no fallback. Projection plans are not publication. The asset store never imports the SDK.
- Limits: SQLite single-host, trusted local filesystem, no multi-tenant ACL, no distributed durability claims, no PDF parsing, graph, or production equivalence. No automatic purge; future retention policy needs explicit authorization.

中文：准备与激活分离，版本与索引一起核验，当前指针采用代数 CAS，查询使用同一事务快照，归档保留历史引用命名空间是本地逻辑范围而非安全隔离外部组合必须显式绑定，不把远端响应当作本地证据，不隐式降级此合同仅约束独立本地实现

## Database opening modes

The native CLI has two intentional initialization operations: `prepare` and `atlas prepare-native`. They may create a missing native SQLite database and initialize its schema. All other native-store operations require an existing database:
- `head`, `read`, `search`, and `audit` open it with SQLite `mode=ro`.
- `activate` and `archive` open it with SQLite `mode=rw`, without creating a database or initializing schema.

A missing path is therefore an error, not an empty knowledge namespace. `AssetStore(path, create=False)` remains a read-only open for compatibility; `AssetStore(path, create=False, read_only=False)` opens an existing database writable without initialization. When `read_only` is omitted, it defaults to `not create`. `create=True` initializes the schema during construction only; subsequent transactions require an existing file, preventing a deleted path from being silently recreated.

## 数据库打开模式

原生 CLI 只有 `prepare` 与 `atlas prepare-native` 两种初始化操作，可以创建缺失的 SQLite 数据库并初始化表结构；其他原生存储操作都要求数据库已存在：
- `head`、`read`、`search`、`audit` 使用 SQLite `mode=ro` 打开
- `activate`、`archive` 使用 SQLite `mode=rw` 打开，不创建数据库，也不初始化表结构

路径不存在时应明确报错，而不是解释为空知识命名空间；`AssetStore(path, create=False)` 保持原有只读语义；`AssetStore(path, create=False, read_only=False)` 以读写模式打开已有数据库，但不初始化结构；省略 `read_only` 时，默认值为 `not create`；`create=True` 只在构造阶段初始化表结构，之后的事务都要求文件仍然存在，避免路径被删除后静默重建；

## Read-only audit

`AssetStore(path, create=False).audit(namespace)` and the CLI `audit` inspect an existing namespace snapshot: all revision body hashes, schema, token index and head references/generations. A failed audit reports issues without repair; it is not a filesystem security check, full database forensic analysis, or claim of truth. No network. CLI returns 1 for reported integrity issues and 2 for malformed invocation/storage errors.
