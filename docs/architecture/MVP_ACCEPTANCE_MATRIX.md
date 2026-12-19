# AMS MVP — Functional Acceptance Matrix

**Version:** 0.1.0  
**Status:** IN PROGRESS — CI/API coverage expanded; full UI acceptance still under verification.  
**Related work:** Issue #7  
**Environment:** Docker Compose, PostgreSQL 16, local browser, localhost-only.

## 1. Acceptance evidence classes

- **CI PASS:** executed by the GitHub Actions workflow on the stated commit.
- **USER SMOKE PASS:** user confirmed the app opens and works in their browser; this is a basic smoke test only.
- **NOT VERIFIED:** no direct execution evidence yet.
- **NOT APPLICABLE / DEFERRED:** target architecture capability not implemented in the current MVP.

## 2. Automated acceptance matrix

| ID | Scenario | Evidence method | Current status |
|---|---|---|---|
| MVP-01 | Application image builds and Compose configuration is valid | Docker Compose config + build/start in CI | CI PASS on run 50404711297; repeated on later commits |
| MVP-02 | App and PostgreSQL start; health endpoint reports database connected | Docker health dependency + HTTP health polling | CI PASS on run 50404711297; repeated on later commits |
| MVP-03 | Python unit suite | unittest discover | CI PASS (18 tests on initial complete run; latest run includes same suite) |
| MVP-04 | Browser JavaScript syntax | Node --check on renderer/templates | CI PASS on run 50404711297 and later run |
| MVP-05 | Five courses and 44 lessons | API smoke test | CI PASS on run 50404711297 |
| MVP-06 | Russian and English course/lesson retrieval | API smoke test | CI PASS on run 50404711297 |
| MVP-07 | A2 has ten lessons, dual-track metadata and recommended AB sequence | API smoke test | CI PASS on run 50404711297 |
| MVP-08 | A2 Stack A and Stack B lesson retrieval | API smoke test | CI PASS on run 50404711297 |
| MVP-09 | Foundation and advanced progress remain independent | API writes and subsequent course reads | CI PASS on run 50404711297 |
| MVP-10 | Prompt Lab create/list/update/delete | API smoke test | CI PASS on run 50404711297 |
| MVP-11 | Unknown lesson returns 404 | API smoke test | CI PASS on run 50404711297 |
| MVP-12 | Browser A/B/AB/BA mode selection and lesson counts | Playwright browser test | CI PASS on push run 50405643347; A/B/AB/BA modes exercised in headless browser |
| MVP-13 | Browser reader side panel and fullscreen open/close | Playwright browser test | CI PASS on push run 50405643347 |
| MVP-14 | Browser fullscreen previous/next navigation | Playwright browser test | CI PASS on push run 50405643347 |
| MVP-15 | Generated table of contents and reading-position restore | Existing structural tests + browser test extension | CI PASS for generated TOC and local reading-position storage in Playwright run 50405643347; full reload/restore behavior still needs direct assertion |
| MVP-16 | Seven bilingual templates appear in Academy | Playwright browser test + structural test | CI PASS on push run 50405643347 |
| MVP-17 | Theme toggle | Playwright browser test + structural test | CI PASS on push run 50405643347 |
| MVP-18 | Responsive mobile layout | Playwright browser test + structural CSS checks | CI PASS on push run 50405643347 |
| MVP-19 | Localized content, diagrams, callouts, and template syntax render correctly in real browser | API + Playwright renderer sample + structural tests | PARTIAL: RU/EN API and callout/SVG diagram sample pass in run 50406759970; full content corpus/template syntax and accessibility review remain open |
| MVP-20 | User's local Docker app opens in browser | User confirmation | USER SMOKE PASS |\n| MVP-21 | UI language and learning-content language can be selected independently | Academy 1.0 source requirement; end-to-end test not yet present | NOT VERIFIED — current browser test uses one Academy locale |\n| MVP-22 | Full Academy 1.0 scope: twelve directions, exercises, assessments, competencies, recommendations and learning history | Academy 1.0 source proposal; current MVP inventory | DEFERRED TO STAGE 02 — architecture must support it; not a Stage 01 MVP implementation gate |\n| MVP-23 | Six AI Mentor modes, contextual tutoring, review and assessment | Academy 1.0 source proposal | DEFERRED — AI Mentor is not implemented in current MVP |
| MVP-24 | Homepage service cards open the two implemented services; planned modules remain informational | Playwright browser smoke test, run 50414617166 | PASS — AI Academy and Prompt Lab cards open their corresponding views; keyboard-accessible button controls |

## 3. Target architecture capabilities outside MVP scope

These are not expected to pass MVP functional acceptance and must not be represented as delivered:
- Central authentication and RBAC.
- Multi-user/tenant isolation.
- Knowledge Hub and pgvector retrieval workflows.
- Object-storage service adapter.
- Model Intelligence and Model Gateway.
- Agent execution sandbox and workload identities.
- Automation Center job/event infrastructure.
- Security audit service, managed secrets and rotation.
- Backup/restore automation and production observability.

They remain Stage 01 architecture requirements and future implementation work. The current app must remain local-only.

## 4. Release gate

PR #1 may be integrated only when:
- All automated checks pass on its current head.
- API and browser smoke tests pass.
- Any failures are fixed and re-tested.
- Local user confirmation is recorded as a basic smoke test, without overstating its scope.
- No unresolved data-loss, security-exposure or application-startup defect remains.

PR #2 follows PR #1 and requires its own Pages build/deploy validation after the base branch changes.

**Current decision:** the full Application tests workflow passed on commit f804e0adb64e68346b064dd4662ad13838454c50 in run 50414859842. It includes Python unit tests, JS syntax, Compose config, Playwright installation, Docker build/start, app/DB health, API/curriculum smoke, browser interaction smoke and non-destructive cleanup. Homepage service-card navigation was merged in PR #8; an initial selector ambiguity was corrected in 9d76a5419543192b4fa4820e52aff4f08952e392 and the full suite passed in run 50414617166. Pages deployment passed in run 50414425203. Remaining UI limitations are independent UI/content locale, fresh reload-and-restore, complete Academy corpus and WCAG 2.2 AA.