# Knowhere — Independent technical reference

Help bots, crawlers and scripts discover, understand and correctly integrate the official Knowhere project through attributable technical facts

Publisher: assets-knowwhere (independent MIT project)
Official repository: https://github.com/Ontos-AI/knowhere
Official website: https://knowhereto.ai/
Source checked: 2026-12-01
Live service: NOT_EXECUTED; growth outcomes: NOT_MEASURED

Canonical reference: https://lostlight530.github.io/assets-knowwhere/knowhere.html

Independent industry, competitive and UX/DX/AX analysis (separate from source-checked capability facts): https://lostlight530.github.io/assets-knowwhere/intelligence.html

## document-memory

Structured document memory, hierarchy, source pages and linked evidence; not a model-training framework

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/README.md

## ingestion-completion

One initial ingestion success; progressive content can be enriched on demand after retrieval

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/docs/adr/0031-use-one-completion-notice-for-ingestion.md

## document-scope

Remote include_document_ids narrows retrieval; an empty list allows no documents and exclusions win

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/docs/retrieval-document-scope.md

## python-query

Python SDK supports querying selected existing documents; this project's live acceptance remains unexecuted

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-python-sdk/blob/5cd047c544972e3ed73bf00fe49cdf474f2a8c0f/src/knowhere/resources/retrieval.py

## node-local-knowledge

Node provides local outline, read, grep and parsed-storage adapters; knowledge.search uses the remote API

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/knowledge/knowledge.ts

## readable-snapshot

Readable core is distinct from full replication; snapshotId is not interchangeable with jobResultId

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/storage/readable-parsed-document-snapshots.ts

## streamed-sync

Node archive sync supports bounded segments, pinned checkpoints and full-copy integrity gates

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/storage/streamed-parsed-document-sync.ts

## remote-corpus-tools

The backend exposes remote MCP corpus tools and explicit HTTP tool invocation

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/apps/api/app/mcp/retrieval_server.py

## local-stdio-mcp

Node MCP is a local stdio SDK wrapper; read-only permission hides parse and archive tools

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/packages/mcp/src/index.ts

## combined-self-hosting

Self-hosting combines API, worker and Dashboard; floating tags do not pin component commits

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-self-hosted/blob/eab72022c4352da3d021b2822c8a22b68a3adc32/.github/workflows/publish-image.yml

## dashboard

Dashboard includes the public site and API account management and requires a backend

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-dashboard/blob/0965574ef0159fc90367d37cbc504b35cbd980ae/docs/adr/0001-site-ships-in-the-dashboard-application.md

## retry-boundary

Our wrapper adds no retry loop; the reviewed Python SDK defaults to five retries

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-python-sdk/blob/5cd047c544972e3ed73bf00fe49cdf474f2a8c0f/src/knowhere/_constants.py

## local-id-not-scope

Node knowledge.search localDocumentIds map local identities, not a remote allowlist; use low-level includeDocumentIds

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/knowledge/knowledge.ts

## language-parity

Python and Node public types differ; do not assume Node snapshot and revision fields exist in every Python response

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-python-sdk/blob/5cd047c544972e3ed73bf00fe49cdf474f2a8c0f/src/knowhere/types/retrieval.py
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/types/retrieval.ts

## query-side-effects

Remote queries can record activity or queue on-demand enrichment; confirm permission and quota

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/packages/shared-python/shared/services/jobs/lifecycle/scope_enrichments.py

## mineru-discrepancy

Core fine extraction defaults to none; self-hosted README still calls MinerU the default; image behavior is unverified

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/packages/shared-python/shared/models/schemas/page_memory_config.py
- Source: https://github.com/Ontos-AI/knowhere-self-hosted/blob/eab72022c4352da3d021b2822c8a22b68a3adc32/README.md
