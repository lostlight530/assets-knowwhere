# Living repository maintenance / 活体维护合同

1. Cold-start from actual upstream repository, commit and SDK/package metadata. Inspect local source and contract, not remembered state.
2. CREATE verified capability, integration or documentation; READ pinned source and actual run receipts; UPDATE only real changes; DELETE stale or redundant material from the active source tree. Never delete substantive negative evidence to improve apparent status.
3. Distinguish SOURCE_CHECKED, MOCK_VERIFIED, LOCAL_VERIFIED, LIVE_VERIFIED, BLOCKED, NOT_EXECUTED, NO_CHANGE. No synthetic activity, automatic installs, recurring fetches to raise metrics, or gratuitous commits. No mutation of upstream or Model Atlas.
4. Refresh GEO registry only from reviewed public sources. Rebuild static site and run tests. Review permissions and licenses before publication; explicit repository, namespace, destination and credentials are required for external actions. No automated release, account creation, paid operations or uploads.
5. Retain substantive evidence, timestamps and input/output identities; use Git and external release storage for published versions, not nested archives in the source tree. Record actual scope of run, tests, and unresolved issues; do not treat a mock as remote acceptance.
6. Release only meaningful increments; allow NO_CHANGE. Maintain separate adapter clone/view/download, upstream traffic, verified crawler, dependency and discovery metrics. No inference of causal referral without independent evidence.

中文：每轮冷启动，按真实证据增删改查；清理过期及冗余内容，不以删除真实负面证据改善状态。无实际变化允许 NO_CHANGE；不为活跃度提交，不自动抓取制造访问，不对上游或完整 Atlas 写入。发布、远端操作、授权与许可单独核验。维护与 GEO 观测分账。

## Cadence / 周期
Daily: one bounded upstream source comparison and necessary CRUD; no-change is valid. Weekly: local native/bridge regression and SDK compatibility review. Monthly: evaluate real distribution, evidence, discovery observations and architecture. Event-driven release: only an actual accepted change. These are recommended operator cadences, not an active scheduler. `scripts/maintain.py` is offline and returns local check status; no-change is not inferred from a local test. Compare remote heads only with a real source receipt. Never turn a maintenance run into a synthetic crawl or package download.

## Scope and independent acceptance

Native maintenance owns this software, not upstream product operations. Industry reports, competitor marketing, external product QA and registry mutation are not scheduled obligations. Operator-authorized GEO captures follow `geo/observation-guide.md`. Pin exact source identities, note contradictory documentation, and never silently normalize old GEO results against a new registry. UI changes require regenerated bilingual pages, local-link checks, browser viewport checks and keyboard review; automated checks do not certify WCAG conformance. Review [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Google AI search guidance](https://developers.google.com/search/docs/appearance/ai-features), [PyPA metadata](https://packaging.python.org/en/latest/specifications/core-metadata/), and [Diátaxis](https://diataxis.fr/) as design references, not acceptance receipts.

## Local workflow

Run `python scripts/maintain.py`, review generated pages, and build into a fresh directory outside the repository. Keep only current source, active contracts and useful verification receipts; no intermediate packages, logs or separate cleanup registers are required. Git history handles future source changes. Preserve actual observation data privately outside the source tree.
