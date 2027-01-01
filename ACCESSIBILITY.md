# Accessibility Statement

## Commitment and scope

The project aims to make its README, research documents, contribution workflows and generated bilingual portal understandable and usable by people with different access needs. This is an ongoing commitment, not a claim of formal conformance

The current portal uses semantic page landmarks, a skip link, explicit document language and responsive layouts. The [initial retained browser receipt](https://github.com/lostlight530/assets-knowwhere/blob/ae00e5437fed5213542fcb1eb6eaeac2ce653370/evidence/ui/browser-check.json), indexed separately from the current portal, covers 36 local Chromium render checks across 12 English and Chinese pages at 1440px and 375px viewports in light mode, plus 1440px in dark mode. It uses set_content with the project stylesheet inlined and external requests blocked. The checks cover main, h1, current-page navigation, language metadata, stylesheet presence and keyboard focus on the skip link

## Verification limits

The receipt is a local rendering check, not a full browser-navigation test or a WCAG conformance audit. Its navigation_roundtrip field is NOT_EXECUTED; static link tests are separate. The repository has not recorded a complete screen-reader test matrix, automated accessibility-tree audit, color-contrast measurement, browser/OS high-contrast review, 200% zoom review or mobile assistive-technology study

The current evidence therefore does not establish WCAG 2.2 AA conformance or universal compatibility. The skip-link focus check does not prove that every interactive control has a visible focus indicator. Generated pages and new interactive content may introduce barriers not covered by the existing render checks

## Reporting a barrier

Use the Accessibility issue form in this repository. Include the affected page or workflow, browser and assistive technology if known, steps to reproduce, expected behavior and actual behavior. Screenshots or short recordings can help when they do not expose private information

Please avoid including personal, medical or other sensitive information. Maintainers will use reports to prioritize accessible corrections and may ask for clarification
