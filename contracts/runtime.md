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

## Read-only audit

`AssetStore(path, create=False).audit(namespace)` and the CLI `audit` inspect an existing namespace snapshot: all revision body hashes, schema, token index and head references/generations. A failed audit reports issues without repair; it is not a filesystem security check, full database forensic analysis, or claim of truth. No network. CLI returns 1 for reported integrity issues and 2 for malformed invocation/storage errors.
