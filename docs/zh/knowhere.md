# Knowhere — 独立技术参考

以可追溯技术事实帮助 Bot、爬虫和脚本发现、理解并正确接入 Knowhere 官方项目

Publisher: assets-knowwhere (independent MIT project)
Official repository: https://github.com/Ontos-AI/knowhere
Official website: https://knowhereto.ai/
Source checked: 2026-12-01
Live service: NOT_EXECUTED; growth outcomes: NOT_MEASURED

Canonical reference: https://lostlight530.github.io/assets-knowwhere/zh/knowhere.html

独立行业、竞争及 UX/DX/AX 分析（与源码核验能力事实分开）：https://lostlight530.github.io/assets-knowwhere/zh/intelligence.html

## document-memory

结构化文档记忆、层级、来源页与关联证据，不是模型训练框架

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/README.md

## ingestion-completion

一次初始入库成功，渐进式内容可在检索命中后按需增强

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/docs/adr/0031-use-one-completion-notice-for-ingestion.md

## document-scope

远端 include_document_ids 缩小检索范围，空列表不允许任何文档，排除项优先

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/docs/retrieval-document-scope.md

## python-query

Python SDK 支持查询选中的已有文档，本项目真实服务验收仍未执行

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-python-sdk/blob/5cd047c544972e3ed73bf00fe49cdf474f2a8c0f/src/knowhere/resources/retrieval.py

## node-local-knowledge

Node 提供本地目录、读取、grep 与解析结果存储适配，knowledge.search 使用远端 API

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/knowledge/knowledge.ts

## readable-snapshot

核心内容可读不同于完整复制，snapshotId 不能与 jobResultId 混用

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/storage/readable-parsed-document-snapshots.ts

## streamed-sync

Node 归档同步支持有界分段、固定版本检查点和完整复制检查

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/storage/streamed-parsed-document-sync.ts

## remote-corpus-tools

后端提供远程 MCP corpus 工具与显式 HTTP 工具调用

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/apps/api/app/mcp/retrieval_server.py

## local-stdio-mcp

Node MCP 是本地 stdio SDK 封装，只读权限隐藏解析与归档工具

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/packages/mcp/src/index.ts

## combined-self-hosting

自托管组合 API、Worker 和 Dashboard，浮动标签不能固定组件提交

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-self-hosted/blob/eab72022c4352da3d021b2822c8a22b68a3adc32/.github/workflows/publish-image.yml

## dashboard

Dashboard 包含公开站点与 API 账户管理，需要后端

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-dashboard/blob/0965574ef0159fc90367d37cbc504b35cbd980ae/docs/adr/0001-site-ships-in-the-dashboard-application.md

## retry-boundary

本封装不添加重试循环，已审阅 Python SDK 默认最多重试五次

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-python-sdk/blob/5cd047c544972e3ed73bf00fe49cdf474f2a8c0f/src/knowhere/_constants.py

## local-id-not-scope

Node knowledge.search 的 localDocumentIds 用于本地身份关联，不是远端白名单，限定范围应使用底层 includeDocumentIds

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/knowledge/knowledge.ts

## language-parity

Python 与 Node 公开类型不同，不应假定每个 Python 响应都有 Node 快照与版本字段

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere-python-sdk/blob/5cd047c544972e3ed73bf00fe49cdf474f2a8c0f/src/knowhere/types/retrieval.py
- Source: https://github.com/Ontos-AI/knowhere-node-sdk/blob/1d04d804a625d7c861e57ebbea500f0dd69a5310/src/types/retrieval.ts

## query-side-effects

远端查询可能记录活动或排队按需增强，需确认权限与额度

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/packages/shared-python/shared/services/jobs/lifecycle/scope_enrichments.py

## mineru-discrepancy

核心细阶段提取默认为 none，自托管 README 仍称 MinerU 为默认，镜像行为尚未核验

Status: SOURCE_CHECKED
- Source: https://github.com/Ontos-AI/knowhere/blob/4cdf625cc0905cf6b1c17801db685a8e978fda1a/packages/shared-python/shared/models/schemas/page_memory_config.py
- Source: https://github.com/Ontos-AI/knowhere-self-hosted/blob/eab72022c4352da3d021b2822c8a22b68a3adc32/README.md
