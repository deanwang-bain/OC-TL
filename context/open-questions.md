# Open questions

Questions the OI 3.0 documentation does not currently answer. Add to this file rather
than guessing; remove an entry when the mirror answers it.

Each entry: what is unknown, why it matters, who can answer, and what is blocked.

## Undocumented architecture areas

Of 79 pages, **62 carry text, 8 hold only an attachment or diagram, and 9 are genuinely
empty.** *(Recounted 2026-09-21.)* LSEG was filled during the week of 15 September, the
first reduction in the empty set. **All five high-level design pages are still blank.** The distinction matters: an attachment-backed page is documented, just not in
prose, while an empty page means the decision has not been written down anywhere.

**Corrected 2026-09-02.** Earlier counts said 13 empty. Three of those — GLS Feature Set,
Sprint 1 stories, and Bain Taxonomy Mapping — were never empty; their content was
attached as Office files that the sync was dropping. Do not treat a bare page as
undocumented without checking `confluence/_attachments/<page_id>/`.

### Written nowhere — no text, no diagram

**These are the material gaps.** Every one of the high-level design pages the Tech Lead
reviews against is blank. Reviews in these areas rest on judgment, not policy.

| Area | Why it matters | Blocks |
| ---- | -------------- | ------ |
| [Security Design](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/security-design-processing-ai-and-data-19705167996.md) | No written control set for processing, AI, or data | Security review of any SN PR touching auth or data handling |
| [NFR Design Choices](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/nfr-non-functional-design-choices-19704905798.md) | No performance, availability, or scale targets | Judging whether an implementation meets the 30-minute end-to-end goal |
| [Observability & Monitoring](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/observability-logging-notification-monitoring-design-19705430028.md) | No logging or alerting standard | Reviewing instrumentation in SN code |
| [Endpoints & Interfaces Design](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/endpoints-interfaces-design-19704938600.md) | No API contract standard | Reviewing FastAPI surface changes |
| [Deployment Design (CI/CD)](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/deployment-design-ai-compute-data-components-cicd-19705233507.md) | No documented pipeline or environment topology | Release and rollback decisions |
| ~~LSEG~~ | **Partly resolved 2026-09-17.** The page now links example 10-K filings and a "10-K mapping (AMS)" tab in the OpCat end-to-end data map. Both are SharePoint, so outside the mirror, and the **persistence restrictions ADR-007 must enforce are still not written down** | Finding S6 of the ADR review stands |
| ~~Bain Taxonomy Mapping~~ | **Resolved September.** The page now carries text plus `Bain_Taxonomy_-_Cost_bar_reference.xlsx`, and the [cost bar meeting notes](../confluence/oi30/data-requirements/cost-bar-split/meeting-notes-19799244847.md) make the Bain L1–L4 taxonomy the master structure | — |
| [Jobs to be done](../confluence/oi30/overview/jobs-to-be-done-19619577898.md) | Feature trade-offs lack a stated yardstick | Prioritisation calls |

Three further empty pages — [Architecture](../confluence/oi30/architecture-19589234692.md),
[Overview](../confluence/oi30/overview-19618758834.md), and
[Roadmap / Business Requirements](../confluence/oi30/roadmap-business-requirements-19588546617.md)
— are parents whose children hold the content. Those are structural, not gaps.

### Documented as an attachment or diagram only

Content exists but carries no prose, so it will not turn up in a search. Open the file.

| Page | Attachment |
| ---- | ---------- |
| [Technical Architecture](../confluence/oi30/architecture/technical-architecture-19619479668.md) | `OI_3_0_Technical_Architecture_v2.svg` |
| [Data Architecture](../confluence/oi30/architecture/data-architecture-19619840013.md) | `OI_3_0_Data_Architecture.svg` |
| [Logic Architecture](../confluence/oi30/architecture/logic-architecture-19619840005.md) | `OI_3_0_Technical_Architecture.svg` (the logical view, despite the name) |
| [GLS Feature Set](../confluence/oi30/gls-feature-set-19761725586.md) | `OI_3.0_Feature_Overview_1.pptx` |
| [Sprint 1 stories](../confluence/oi30/mvp-sprint-map/sprint-1-stories-dependencies-and-decisions-19763003424.md) | `OI3-Sprint_1_planning.xlsx` |
| [Success metrics](../confluence/oi30/overview/success-metrics-19618758856.md) | `image-20260712-213758.png` |
| [Onboarding tracker](../confluence/oi30/ways-of-working/onboarding-statusneo/onboarding-tracker-19705593880.md) | `image-20260807-111345.png` |
| [Architecture Assessment Tracker](../confluence/oi30/architecture/architecture-assessment-tracker-19853082681.md) | `OppCat_Architecture_Assessment_Tracker_Reviewed.xlsx`, `AI_Architecture_Requirements_v2.1.xlsx` — added 2026-09-22, flagged "empty" by the drift check but only attachment-only, same pattern as Bain Taxonomy/GLS/Sprint 1 before it. Both attachments are themselves largely unfilled templates (Summary sheet shows 0 of 180 requirements addressed as of 29 July), so the assessment process has not actually started, not merely gone unmirrored |

Attachments live in `confluence/_attachments/<page_id>/`. A diagram or spreadsheet cannot
state a threshold or a rule precisely, so where one is the sole source for a decision,
confirm the reading before relying on it.

Other substantive attachments now mirrored, not tied to an empty page: the OI data
dictionary (v1 and v2), `VCC_Calculations.xlsx`, `Industry_Map.xlsx`, the levers library,
cost bar breakdown examples, `A1OI_companies_2025.csv`, and the onboarding and kick-off
decks.

## Undocumented, and asked about

| Question | Status |
| -------- | ------ |
| **Repository structure** — monorepo versus repo-per-service | No page in the space mentions it. Recommendation in `decisions/001` |
| **MCP interface: decided in principle, ungoverned in practice** | The VCC meeting rules OI 3.0 "must expose its own MCP Server" as "a data provider to other Bain systems in future." But the governance checklist that would gate that exposure — `AI_Architecture_Requirements_v2.1.xlsx` rows TA-AI-MCP-01 through 08, attached to [Architecture Assessment Tracker](../confluence/oi30/architecture/architecture-assessment-tracker-19853082681.md) — is unfilled, and Security Design (empty) sets none of the controls. Yes in principle, no completed review. Surfaced 2026-09-23, see `requests/2026-09-23-production-approval-confirmations.md` |
| **Records-policy period for audit trail and agent evidence** | Both are kept past case deletion by design, but no period is set and no storage immutability is applied. Asked of Sandeep 2026-12-29. Decides how long Orange case content outlives a deleted case — see `context/oc-deployed-architecture.md` |
| **What is the QA environment?** | First named 2026-12-29 alongside Dev and UAT. The 24 November answers listed only Dev, UAT and a staging environment being decommissioned. Archie will expect it in the hostname and location lists |
| **No DSAR (Data Subject Access Request) process is documented anywhere** | No page in the mirror describes an end-to-end process for locating, reviewing, or removing an individual's personal data on request. Personal data can plausibly appear — named client contacts and executives in Partner-uploaded documents, Bain personnel in Iris/Sage case data — so this isn't a hypothetical. Surfaced 2026-11-13 answering the GRC intake form's data-processing section, see `requests/2026-09-23-production-approval-confirmations.md` |
| **Greater China rollout has an unresolved data-residency gap** | [Opportunity Catalyst in Greater China](../confluence/oi30/roadmap-business-requirements/opportunity-catalyst-in-greater-china-19853082640.md) states the platform "runs entirely from a single US region," so any mainland-China-billed case moves client data offshore — requiring written client consent and an SOW clause neither the product nor the process currently captures. Nothing in the product enforces this today. Directly relevant to the GRC intake's residency and third-party-processing questions, which default to "No" — that default is only correct if Greater China is excluded from this launch |
| ~~The mirror materially understates what's actually built~~ | **Superseded 2026-11-25.** Engineering's 24 November answers (via the Archie technical sign-off review) give a full, dated account of the real deployed state — distilled into `context/oc-deployed-architecture.md`. Treat that file, not `confluence/`, as authoritative for *deployment* questions (hosting, data stores, networking, AI routing, security posture); `confluence/` still governs design rationale and north-star intent. The personal-OpenAI-key and non-wired-Portkey gaps flagged on 23 November are both closed (PR #368, PR #305/#339/#341 merged for Dev; UAT migration to Portkey in progress) |
| **Glean sandbox access is confirmed, but the mirror says TBD** | [Data Sources summary](../confluence/oi30/data-requirements/data-sources-summary-19619676163.md) marks the Iris-via-Glean and Bain/Client Relationship Mapping rows "sandbox access TBD" — stale per the Tech Lead, 2026-10-06, access is confirmed. The unresolved part is scope, not access: both rows describe the grant's magnitude as "Full Bain content library" / "Bain client portfolio," not a subset scoped to client-prep content. Raised with the KM owner as part of `requests/2026-09-23-production-approval-confirmations.md` |
| **Confidential data page still unresolved** | [Confidential data](../confluence/oi30/roadmap-business-requirements/confidential-data-19689340995.md) reads only "To be decided how to treat it?", despite the VCC meeting's working assumption that all Partner uploads are red by default. This is the specific page a formal data-sensitivity rating would need to cite, and it does not yet support one |
| ~~What GLS actually is~~ | **Answered by the Tech Lead 2026-08-31:** the Global Leadership Summit, mid-to-late October, where OI 3.0 is demonstrated. The [GLS Feature Set](../confluence/oi30/gls-feature-set-19761725586.md) page carries `OI_3.0_Feature_Overview_1.pptx` but no prose — the date and demo scope should be written on the page itself |

## Conflicts to resolve

| Conflict | Detail |
| -------- | ------ |
| ~~Two different architectures~~ | **Resolved.** Architecture Layers documents two deliberate consumption patterns over one headless layer: deterministic via FastAPI, open-ended via FastMCP/MCP. The React app and the agent swarm are both clients, not rival designs |
| ~~Two different AI SDKs~~ | **Resolved by ADR-008:** Microsoft Agent Framework, with Foundry Workflows and Prompt flow rejected on cited retirement dates. Technical Stack and the architecture diagram are stale and should be marked superseded |
| **Hosting: resolved, but inconsistently** | Technology Choices sets an Azure-first rubric with Azure Front Door; the technical architecture diagram still lists Bedrock / Vertex / MS Foundry. The page is newer and more specific — the diagram should be corrected |
| ~~OpenAI named as the peer-search model~~ | **Narrowed 2026-09-20.** The rewritten [Peer Selection Capability](../confluence/peer-selection-capability-19809534070.md) no longer names OpenAI; peer discovery is now "a deterministic CapIQ-based approach and GenAI/web search ranking". The provider conflict is gone from the page — but **"GenAI" names nothing**, so which model serves it, and whether it routes through the Bain gateway, is still unanswered |
| **Web search as a data fallback** | Still present in the rewritten page. Not in any technology position table, and it puts target-company queries to an external service |
| **Two product names are live** | Artefacts now say **Opportunity Catalyst (OC 3.0)** — Jira board OC3, OC3-nn tickets, "OpCat" workbooks — while the space key and most pages still say Opportunity Indicator. No page records the change |
| **Security split exists only in a diagram** | The app-level (StatusNeo) vs infra-level (Bain) RACI is drawn in the technical architecture SVG but written on no page, including the empty Security Design page |
| **Training on Partner input, ruled two ways** | The [VCC overview meeting](../confluence/oi30/meeting-summaries/vcc-overview-meeting-19696746551.md) rules that red (confidential) data — the default class for all Partner uploads — is "never used for model training." The technical-architecture diagram describes an in-scope learning pipeline (SFT on golden cases, RLVR, implicit RLHF from partner edits) writing to per-Partner LoRA adapters, gated by "no training w/o opt-in." A blanket no and an opt-in-gated yes are not the same rule, and neither Security Design nor NFR (both empty) reconciles them. Surfaced 2026-09-23 answering a production-approval questionnaire — see `requests/2026-09-23-production-approval-confirmations.md` |
| ~~Front Door/WAF vs. Cloudflare~~ | **Resolved 2026-11-25, in Bain's favour.** Cloudflare confirmed as the real edge in front of Azure Front Door Premium with WAF for both Dev and UAT — not a deviation, the actual design. The enforcement gap (WAF in Detection/Log-only, nothing actually blocked) flagged 2026-11-23 is also closed: both environments moved to Prevention + Block on 20 November, no exempt path since 22 November |
| **Azure AI Foundry's platform approval was never closed out** | Still open as of 2026-11-25. Engineering's own "still to be confirmed" list (see `context/oc-deployed-architecture.md`) does not include this, and Portkey's provider routes point at project-owned Foundry accounts regardless (Dev: Sweden Central POC account; UAT: East US 2) — so the underlying platform-approval question from the VCC workshop remains unresolved even though the *routing* question (via Portkey) is now answered |
| ~~Two components named "model gateway"~~ | **Fully resolved 2026-11-25.** Portkey is confirmed live for all six Dev agents (merged 18 Nov) and mid-migration for UAT's three agents (draft PR, 24 Nov). Concrete config — gateway URL, workspace, provider routes per model, key storage — recorded in `context/oc-deployed-architecture.md`. Technology Choices and Andromeda are both still stale on this point and need correcting |
| **Red (Restricted) and Confidential (Orange) are being treated as one thing** | The [VCC overview meeting](../confluence/oi30/meeting-summaries/vcc-overview-meeting-19696746551.md) writes "red (confidential)" throughout, as if the two were synonyms. Per Bain's actual classification scheme (surfaced 2026-09-24 via a reviewer on the production-approval questionnaire), **Red = Restricted** and **Confidential = Orange** are two distinct, non-overlapping levels with different requirements. Which one actually applies to Partner uploads has never been ratified — the meeting note's phrasing assumed an equivalence that doesn't exist. Blocks item 1 of `requests/2026-09-23-production-approval-confirmations.md` |
| **Now a fourth classification taxonomy, still unmapped** | Yellow/Green/Orange (2026-10-06) joined the VCC meeting's generic red/orange/green and "Red=Restricted/Confidential=Orange" (2026-09-24). Engineering's 24 November data-flow diagram adds a **fourth, descriptive** scheme — Public, Internal, Personal data, Confidential case content, Licensed third-party data, Credentials and secrets — and states its own mapping to "Bain's classification levels" is "to be confirmed." Four schemes now exist in this record and none has been declared canonical |

## Housekeeping

| Item | Detail |
| ---- | ------ |
| **An orphan page sits outside the tree** | [Peer Selection Capability](../confluence/peer-selection-capability-19809534070.md) is filed at the space root rather than under OI3.0, so it does not appear in the page hierarchy alongside the rest. Worth moving — it is the most detailed implementation spec in the space |

## Product and scope

| Question | Why it matters |
| -------- | -------------- |
| MVP is still "to be signed off" | Scope may move under active development |
| ~~Per-screen data requirements unstable~~ | **Resolved.** All six screens dropped the *update in progress* marker — Screen 03 on 2026-09-01, Screens 04 and 05 during the week of 2026-09-08. Treat the whole set as stable |
| **CapIQ API access is still unavailable** | [Peer Selection Capability](../confluence/peer-selection-capability-19809534070.md) works around it for sprints 1 and 2 using CapIQ *Excel extracts* converted to Parquet. The rate-limit question is deferred, not answered |
| ~~Peer selection weights are illustrative~~ | **Changed 2026-09-20.** Users may now prioritise buckets; unselected criteria are deprioritised rather than ignored. Weights are defaults, not fixed |
| **Sprint 1 closed at 44%** | 22 of 50 items, with scope growing ~127% mid-sprint and no agreed gate. 28 items carried into Sprint 2 |
| **Two delivery blockers are open into Sprint 2** | The VDI-to-laptop migration is incomplete, and OC3-2 (service provisioning) and OC3-48 (environment and access) remain open |
| ADR-001 to ADR-009 are "Accepted, pending Bain architect review" | Rulings may still change under review |
