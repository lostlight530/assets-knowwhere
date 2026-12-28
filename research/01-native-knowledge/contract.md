# Native knowledge asset contract / 原生知识资产契约

[Runtime](../../knowledge_assets/assets.py) · [Record interface](../../knowledge_assets/records.py) · [CLI](../../knowledge_assets/asset_cli.py) · [Research](README.md)

## Identity

| Field | Meaning |
|---|---|
| namespace + asset_id | Logical asset identity |
| revision | SHA-256 of canonical schema/title/text/source JSON |
| generation | CAS counter for the current head |
| content_sha256 | Text-only digest |
| source | Caller-asserted HTTPS/URN provenance |

## Lifecycle

- Prepare validates explicit records and transactionally stores immutable revisions and lexical tokens; no network dereferencing or automatic ingestion
- Activate verifies body digest and index, then changes the head using expected-generation CAS; same revision and current generation is a no-op
- Archive removes the current head while preserving historical revisions
- Read resolves any explicit stored revision; search considers active heads only and returns citations binding namespace, asset, revision, source and text digest
- Search uses one read snapshot, case-folded word tokens and individual CJK characters; rank by distinct overlap with asset-ID tie break. include=None selects all eligible local assets, empty selects none, excludes win
- Audit checks body hashes, schema, token index and head references/generations without repair. A persisted archived head must retain at least one historical revision and have generation ≥ 2 (activation followed by archive); a prepared-only asset need not have a head. These necessary conditions do not establish the complete historical transition sequence. CLI exit 1 reports integrity failure; exit 2 reports malformed input/storage error

## Inputs and storage

The four-field record is asset_id, title, text, source; namespace is separate. Identifiers are 1–80 ASCII letters/digits/dot/underscore/hyphen, starting with a letter or digit. Limits: title 500 characters, text 2,000,000 UTF-8 bytes, source 2,048 characters; search limit 1–100, default 10

| Operation | SQLite mode |
|---|---|
| prepare, atlas prepare-native | May initialize selected database |
| head, read, search, audit | mode=ro, existing database |
| activate, archive | mode=rw, existing database; no initialization |

`AssetStore(path, create=False)` defaults to read-only; `read_only=False` permits existing-store writes. Resolve the selected path once at construction. Creation permission ends after initialization

## Recovery and scope

Stale generation requires fresh head inspection. Corrupt candidates or eligible active content fail rather than substitute versions. Each operation owns a transaction; multi-command workflows are not atomic. Backups require an SQLite-consistent operator-managed method. Current implementation is single-host SQLite on a trusted filesystem; namespace is a retrieval scope, not tenant ACL. No built-in migration, backup/restore, purge or retention scheduler. Digests establish integrity, not source truth; [remote bindings](../03-knowhere-integration/contract.md) retain separate evidence

中文：显式输入、不可变版本、受控激活、历史引用与只读审计；本地状态由原生内核自主维护

## Knowledge and evidence / 知识与证据

Professional research: Source-attributed native knowledge questions, identity models, local method and reproducible cases. Human knowledge: Native knowledge concepts, identity, lifecycle, quality and applications. The human layer offers complete explanation in each language; the professional layer preserves evidence and methodological depth according to its own question

专业科研：来源关联的原生知识问题、身份模型、本地方法与可复核案例；人类知识：原生知识概念、身份、生命周期、质量与应用；人类层以中英文分别完整表达，科研层按自己的研究问题保留证据与方法深度

## Record cadence / 记录周期

Daily / 日度: `analysis`, `materials`, `cases`, `content` — one corresponding record per logical date in each named directory / 每个所列目录每个逻辑日一份对应记录
