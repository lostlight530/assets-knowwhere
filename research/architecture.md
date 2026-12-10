# Architecture / 架构

## Five research areas

| Area | Inputs and outputs | Implementation |
|---|---|---|
| [01 Native knowledge](01-native-knowledge/contract.md) | Research questions → source-attributed records, analysis and applications | assets.py, records.py, asset_cli.py |
| [02 Data adaptation](02-data-adaptation/contract.md) | Explicit existing data → transformations, derived knowledge and replay | bridge.py, atlas_cli.py |
| [03 Knowhere integration](03-knowhere-integration/contract.md) | Upstream interfaces → technical findings and explicit interoperability | composition.py, sdk.py |
| [04 GEO](04-generative-engine-optimization/contract.md) | Product and industry knowledge → public representations and observations | discovery.py, build_site.py, geo_ledger.py |
| [05 Product intelligence](05-audience-competitive-intelligence/contract.md) | Public sources → comparison, audience, UX/DX/AX and strategy | Independent research and experiments |

01–03 retain autonomous governance; 04–05 create Knowhere external product value through independent inquiry. These are parallel research domains, not sequential execution stages

## Runtime and identity

Native SQLite stores immutable revisions; guarded generation CAS selects an active head. Local lexical search uses active heads; historical reads use explicit revision identity. The adapter validates its two CSV inputs and owns an independent release-bundle lifecycle. Selected derived cards enter the native record interface without activation. Knowhere plans and explicit bindings preserve distinct local revision, release and remote document identities. No native dependency on the remote SDK

## Knowledge and evidence flow

01 produces knowledge from research questions; 02 derives knowledge from actual inputs. 03 provides optional technical interoperability and evidence. 05 investigates product fit and external needs independently; 04 represents appropriate findings and verified product facts for human and machine discovery. Observation feedback may inform further research; it does not change engineering ownership

Shared contracts, reproducible tests, source manifests and deterministic builds support all areas. Generated public artifacts are downstream of maintained sources. Historical evidence preserves the reviewed version and execution scope

## Classified research increments / 分类研究增量

[Five-area index](README.md) · [Verification and historical evidence](verification.md) · [Previous architecture and dated research navigation](https://github.com/lostlight530/assets-knowwhere/blob/3f1729f33ca00f256ed3606a2a96988b39aee192/research/architecture.md)

中文：五区平行研究、自主治理、显式互操作、证据驱动验证及开放知识传播

## Record cadence / 记录周期

The [daily and ten-day record matrix](../contracts/maintenance.md#daily-and-ten-day-records--日度与十天周期) applies across both knowledge layers. Daily research and human records remain distinct; experiments, registry readbacks and observation records are maintained on demand in one owning record per applicable ten-day window. This does not change registry source files, runtime behavior or authority

两层独立记录，日度各对应一份；实验、注册表核对与观测按需十天每类一份，不改变正式注册表、运行时或权限边界
