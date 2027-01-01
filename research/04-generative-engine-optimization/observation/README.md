# Observation protocol and bounded records / 观测协议与有界记录

- [Operator guide](guide.md), fixed [queries](queries.json) and [schema](schema.json) define actual observation context, authorization, evidence and denominators
- [December 9 state](2026-12-09.json), [December 10 fixture](2026-12-10-fixture.json) and [fixture evidence](fixtures/2026-12-10-evidence.json) are retained static/protocol controls, not real GEO results
- [December 1–10 observation owner](cycle-2026-12-01--2026-12-10.md) retains its recorded scope; later cycles open only after substantive eligible evidence

The explicitly operated [SQLite ledger](../../../scripts/geo_ledger.py) is the current measurement engine; the [legacy JSONL interface](../../../scripts/observe.py) preserves distinct compatibility semantics. Follow the [area contract](../contract.md), keep private/raw responses outside public artifacts, and exclude fixtures from live denominators. This is Git-only navigation, not a measurement or cycle reset.

中文：保留固定协议、对照及历史记录；真实观测需实际授权和证据，旧 JSONL 与现行账本不混算，未执行保持原状态
