# Verification tests / 测试入口

These are bounded local regression and policy checks, not dated research records. Start with [maintenance](../contracts/maintenance.md#engineering) and run the existing [maintenance program](../scripts/maintain.py) from checkout root in a compatible Python environment.

| Test group | Purpose |
|---|---|
| test_assets, test_records, test_native_identity, test_merge, test_interfaces | Native revision, scope, identity, lifecycle and public CLI contracts |
| test_bridge, test_atlas_boundary, test_adapter_links | Explicit data adaptation inputs and replay boundaries |
| test_integration, test_sdk_policy | Optional retrieval interface and controlled local callback/scope policy |
| test_discovery, test_geo_measurement, test_quality | Deterministic site, registry, observation protocol, accessibility/link and layout boundaries |
| test_intelligence_handoff | Local consumer models and bounded comparative evidence |
| test_release | Exact source ZIP path membership, deterministic package, source-link preflight and manifest checks |

Maintain tests when the corresponding code/contract changes. A green test is not live service, real GEO, product adoption or scientific acceptance. Date-suffixed regression names preserve original scenario identity. This README is Git-only navigation, not an added source ZIP or wheel member.

中文：测试负责既有接口、边界和回归，不是新增日度科研文件；按实际代码与合同变化修正，不将夹具或绿色 CI 当作真实观测
