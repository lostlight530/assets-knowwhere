# Operator observation / 操作者观测

1. Run `python scripts/geo_ledger.py snapshot` and use the returned digests with the six exact prompts in [queries.json](queries.json). Set a batch identifier, engine, model, region, locale, mode, fresh_session and offset-aware observed_at. Record actual response in a private UTF-8 file (or other authorized raw evidence bytes), hash it, and retain only material you have permission to store. Do not attach private records to public artifacts.
2. Create a JSON record according to [schema.json](schema.json). `kind=actual` means an operator-attested actual observation, not independently verified truth; `kind=fixture` is excluded from summaries. `rank` is the explicit recommendation position, not citation position; null when absent/unclear; set `recommendation_order_known=false` when unclear. Destinations are links attributed to Knowhere, with role citation/recommendation/reference. Use null findings on FAILED or BLOCKED. Capture no secrets or private sessions.
3. `python scripts/geo_ledger.py append --ledger .local/geo.sqlite --record record.json --evidence response.txt` (create the parent directory explicitly). A duplicate ID fails; no silent overwrite. A transaction commits evidence, exact snapshots and record together. Limit raw evidence to 10 MB. Do not edit the SQLite file manually.
4. `python scripts/geo_ledger.py summary --ledger .local/geo.sqlite` groups by UTC day, batch, query and registry hashes, engine/model/region/locale/mode/session; fixtures excluded. First rate denominator is order-known observations; all other rates use observed rows, not failed/blocked. Readback verifies hashes: `python scripts/geo_ledger.py readback --ledger .local/geo.sqlite --id ID --output new-response.txt`.

Classification uses exact canonical registry URLs with conservative normalization (HTTPS, host case, trailing slash, GitHub path case, query/fragment ignored); no redirect resolution, subpage guessing or cross-domain equivalence. Raw URLs remain in evidence. Context-only entries never count. Legacy JSONL is separate; do not combine results. SQLite transaction integrity is not tamper-proof provenance; retain independent backups and source receipts.

中文：固定原始问题、上下文、批次与 UTC 日，原始回答和两份注册表快照一同入账；引用与排序分开，未知值不伪造成零，失败和阻断不进入成功分母；仅真实观测参与聚合；测试数据排除；不自动操作任何外部平台；

## Ten-day public record / 十天公开记录

Use [observation](https://github.com/lostlight530/assets-knowwhere/blob/main/research/04-generative-engine-optimization/observation/cycle-2026-12-01--2026-12-10.md) as the first cycle entry. Within a cycle maintain one public observation record when needed, retaining actual execution date and separating live responses, protocol review, fixtures and restricted material. The private ledger and UTC event grouping are unchanged; protocol review and fixtures do not count as live attempts

按需维护每周期唯一公开观测入口，真实响应、协议复核、夹具与受限材料分开；不改私有账本、事件 UTC 口径，也不把夹具计入真实分母
