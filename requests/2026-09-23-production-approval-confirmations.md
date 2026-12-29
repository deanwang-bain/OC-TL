---
date: 2026-09-23
requester: "Sponsor / governance function (production approval gate, item owners: Sponsor & Technical Lead, Technical Lead, Engineering)"
subject: "Eight-item 'what we need from you' confirmation set gating production approval"
type: "design deviation"
recommendation: "blocked"
status: "awaiting sign-off"
---

# Request: Production approval confirmations (8 items)

## Asked for

A governance/approval gate has sent an 8-item confirmation list before it will approve
OI 3.0 / OC 3.0 for production. Item 1 (hosting, risk rating, data sensitivity) is marked
**blocks approval**; items 2–4 are owned by the Technical Lead, items 5–8 by Engineering.
This assesses what the mirror already answers versus what is a genuine, unresolved gap —
per CLAUDE.md, the latter goes to `context/open-questions.md` rather than being guessed
at here.

## Existing rulings, by item

**1. Hosting, risk rating, data sensitivity — blocks approval.**
Hosting is written down: [Technology Choices](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/technical-stack/technology-choices-19751338017.md)
is Azure-first throughout (Container Apps, Front Door, Azure SQL, AI Foundry), and is the
newer, controlling source over the technical-architecture diagram, which still shows
hosting as an undecided *Bedrock / Vertex / MS Foundry* choice (already tracked in
`context/open-questions.md` under "Hosting: resolved, but inconsistently"). No page
assigns a **risk rating**: [Security Design](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/security-design-processing-ai-and-data-19705167996.md)
is genuinely empty. **Sensitivity** is asserted in a meeting but not ratified on the page
meant to hold it: the
[VCC overview meeting](../confluence/oi30/meeting-summaries/vcc-overview-meeting-19696746551.md)
records "all Partner uploads are treated as red (confidential) data by default," while
the dedicated [Confidential data](../confluence/oi30/roadmap-business-requirements/confidential-data-19689340995.md)
page still reads only "To be decided how to treat it?"

**2. StatusNeo engineer access to Bain systems.**
[Onboarding — StatusNeo](../confluence/oi30/ways-of-working/onboarding-statusneo-19640975400.md)
lists Bain IT provisioning and a VRA/data-classification kick-off as Day-1/Week-1 items
with owners still "TBC." [Andromeda](../confluence/oi30/ways-of-working/onboarding-statusneo/andromeda-bains-agentic-ai-platform-19691733117.md)
confirms the split — StatusNeo owns application/agent logic, Bain owns DevOps/cloud
infra/CI/CD — but no page enumerates which Bain systems or data that access reaches.
`context/open-questions.md` already tracks the concrete blocker: the VDI-to-laptop
migration is incomplete, and access tickets OC3-2 and OC3-48 are still open into Sprint 2.
No access matrix exists anywhere in the mirror.

**3. Does the application learn from Partner input.**
Direct, unreconciled conflict. The VCC meeting rules it out for the data class that
covers all Partner uploads by default: red data must be "never exposed across Partners
and never used for model training." The technical-architecture diagram describes the
opposite for a later stage — an in-scope learning pipeline (SFT on golden cases, RLVR,
implicit RLHF from partner edits) writing to per-Partner LoRA adapters, gated by "no
training w/o opt-in" and "no cross-Partner flow." Neither Security Design nor NFR
(both empty) reconciles a blanket rule against an opt-in-gated pipeline.

**4. Is the MCP interface being published for other teams.**
Decided in principle: the VCC meeting states "OI 3.0 must expose its own MCP Server — it
will be a data provider to other Bain systems in future, not only a consumer," and
Technology Choices' north-star delta names a widening from "OI 3.0 only" to "other Bain
teams via the platform API and platinum layer" as "a new trust boundary." But the
governance checklist that would gate that exposure —
`AI_Architecture_Requirements_v2.1.xlsx`, rows TA-AI-MCP-01 through 08, attached to the
new [Architecture Assessment Tracker](../confluence/oi30/architecture/architecture-assessment-tracker-19853082681.md)
page — is unfilled. So: yes in principle, no completed review.

**5. WAF in front of the public address.**
Technology Choices §7 states it plainly: **Front Door Premium with WAF, Adopt** — an
Azure managed-service position. Whether that specific instance is Bain's shared,
centrally-run tenant or a project-provisioned one is not stated; Andromeda frames
centrally-run networking/TLS as an Andromeda capability but explicitly says OI 3.0 is
not on Andromeda yet, and StatusNeo instead provisions "from Bain's existing templates."

**6. Approved CI/CD tool, and access to Bain's internal search.**
[Deployment Design](../confluence/oi30/architecture/opportunity-indicator-architecture-high-level/deployment-design-ai-compute-data-components-cicd-19705233507.md)
is empty. The superseded Technical Stack page only says "Azure DevOps or equivalent."
This workspace's own `decisions/002-deployment-target-for-gls.md` recommends GitHub
Actions for the GLS deploy — a Tech Lead recommendation, not a Bain ruling — and the
Architecture Assessment Tracker's own reviewed tracker marks both tool and platform as
**"TOOL TBD" / "PLATFORM TBD"** as of 22 September, confirming Bain's own assessment
has this open too. Internal search: onboarding lists Glean API sandbox access as an
unconfirmed dependency (owner "KM owner TBC"); the VCC meeting's action item to confirm
with Glean/IRIS on data access was still open as of 4 August.

**7. Route to the AI models.**
Technology Choices §4 is authoritative: **API Management GenAI gateway, Adopt** — "every
model call passes the gateway, so changing a model is a configuration change and never a
code change," with model selection deliberately deferred to deployment. Andromeda names
a *different* component for the same job: "Model gateway — governed access, no data
leaving Bain" for running Claude Sonnet/Opus. The mirror never states whether these are
the same gateway under two names or two separate components.

**8. Three tools outside centrally-run platforms — monitoring, interim data store,
product analytics.**
The one item Technology Choices answers directly and completely: **Datadog** ("Alternative
APM, Buy, optional" — Azure Monitor/App Insights is the adopted central baseline),
**Pendo** ("Buy, existing" licence) for product analytics, and **Parquet** ("per-run
analytical files... in SharePoint" at MVP) as the interim data store. All three already
carry a recorded position in `tools/known_tools.json`. The only residual gap is that
Technology Choices itself is still "Draft for review," so no `decisions/` entry records
a Tech Lead sign-off on these three specifically.

## Assessment

Four items (5, 7, 8, and half of 6) are answerable today by citing Technology Choices —
routine, and citing the rubric is the correct response rather than raising a fresh
request. Four items (1, 2, 3, 4) and the CI/CD half of 6 rest on pages that are either
empty (Security Design, Deployment Design, NFR) or contain an unreconciled conflict
between an earlier meeting ruling and a later architecture diagram. Signing off on 1–4 as
"confirmed" without resolving those conflicts would be recording an answer the source
material does not actually give.

**Cost of yes (confirming 1–4 as-is):** treats a diagram detail (the learning pipeline,
the model-gateway split) as settled when it contradicts an explicit meeting ruling, and
records a risk rating and data classification that no one has actually signed.

**Cost of no (holding 1–4 open):** blocks production approval per item 1's own stated
status, and stalls confirmation of items the Technical Lead owns directly (2–4).

## Recommendation

**Split response.**

1. **Confirm now, citing Technology Choices directly:** items 5, 7 (with the caveat that
   "the gateway" needs a single canonical name — API Management GenAI gateway or
   Andromeda's model gateway, not both), and 8.
2. **Confirm partially, flag the rest:** item 6 — internal search and CI/CD platform are
   genuinely undecided (Bain's own Architecture Assessment Tracker says so), not just
   unmirrored.
3. **Cannot confirm without a ruling:** items 1, 2, 3, 4. Each needs a decision, not more
   research — the material gap is that Security Design, NFR, and Deployment Design have
   never been written, and one direct conflict (item 3, training) needs the meeting
   ruling and the architecture diagram reconciled before an answer can be given either
   way. Recommend escalating 1–4 to the architecture workshop rather than treating them
   as confirmable from what exists today.

New gaps and conflicts surfaced here that were not yet in `context/open-questions.md`
have been added there (see below) so they don't need re-discovering next time this comes
up.

## Round 2 — reviewer follow-ups (2026-09-24)

The submitted answers came back with per-item adequacy ratings and reviewer groups
attached. Sharper asks, addressed in order:

**1 (still blocks approval).** The reviewer caught something the source material itself
gets wrong: the VCC meeting writes "red (confidential)" as if the two were the same
thing, but Bain's scheme has **Red = Restricted** and **Confidential = Orange** as
distinct, non-overlapping levels — added to `context/open-questions.md`. Which one
actually applies to Partner uploads has not been ratified either way; that ratification,
plus a decision on the self-assessed **Low** risk rating, is the Sponsor/Technical Lead's
call, not something to infer from documentation that itself conflates the two terms.
Given Partner uploads are high-sensitivity and the output reaches client-facing decks,
the risk-rating direction (Low vs. High) deserves the same scrutiny the reviewer gave
it — but the number to record is a decision, not a lookup.

**2.** Reviewer flagged a real contradiction: "no infrastructure-level access" for
StatusNeo doesn't square with StatusNeo also being named as the one provisioning the
environment (round 1, item 5/6 answer). Account type (e.g., Entra guest/B2B vs.
contractor) and the specific list of data systems reached "as required" are not written
down anywhere in the mirror — this is a genuine gap, not a documentation-lookup miss.

**6.** GitHub Actions is confirmed for the release pipeline (Bain's own Architecture
Assessment Tracker no longer marks this TBD as of this round). Glean access is approved
in principle, but *what the approved access covers* (which content, read-only vs.
broader) is still unstated in onboarding — same gap as round 1, now sharpened to "scope
of grant" rather than "is it approved."

**7 — corrected.** The Tech Lead confirms model traffic is routed through **Portkey**,
Bain's standard AI gateway — not the API Management/Azure AI Foundry path this document
originally cited from Technology Choices. Portkey appears nowhere in the OI30 mirror;
Technology Choices §4 and the Andromeda page are both stale on this point and should be
corrected to name it. See the updated `context/open-questions.md` entry.

**8.** Datadog and Pendo are confirmed as answered. Two follow-ups remain genuinely open:
SharePoint retention/purge policy for the Parquet interim store, and the specific usage
data Pendo collects — neither is written down; Engineering needs to supply both.

## Round 3 — data types and client scope (2026-10-06)

A reviewer asked two further questions directly, not tied to one of the original 8 items:

**What document/data types are intended to be uploaded.** Per the
[Data Sources summary](../confluence/oi30/data-requirements/data-sources-summary-19619676163.md)
and [Screen 01: Target Setup](../confluence/oi30/data-requirements/data-requirements-per-screen/screen-01-target-setup-19710967811.md):
public/third-party data (CapIQ financials, SEC EDGAR 10-K/10-Q, LSEG/Refinitiv analyst
reports and consensus estimates, public earnings-call transcripts, Glassdoor/Fishbowl);
Partner-uploaded documents (adjusted financials, analyst/industry reports, factor decks,
RFPs, client briefs — sensitivity depends on what the Partner actually uploads); and
internal Bain content read via Glean/Iris (past case summaries, account relationship
mapping, ARC cost-lever benchmarks, expert-interview notes — Bain's own confidential
content, not client-provided).

On classification: a third taxonomy has now entered the conversation (Yellow/Green/
Orange), alongside the VCC meeting's generic red/orange/green and the prior round's
Red=Restricted/Confidential=Orange. Logged in `context/open-questions.md`. Whichever
scheme is ratified, the Partner-upload path is the one to classify against, since it can
carry client-shared content the public sources never would.

**Prospective vs. existing clients.** Both, by design — not an open question. The
[Vision](../confluence/oi30/overview/vision-19617939629.md) page's lead use case is "a
first discussion with a client" (no existing relationship required to resolve a target),
while [requirement 7.2](../confluence/oi30/roadmap-business-requirements/requirements-the-high-level-principles-19665354783.md)
has the agent use "existing client context... to inform peer selection and narrative"
when a relationship exists. Screen 01's Account Relationship Card (key account partner,
past Bain cases) renders conditionally after target resolution — it is not a gate, so a
target with no prior Bain relationship resolves and proceeds identically, just without
that card populated.

## Round 4 — confidentiality determination and Glean scope (2026-10-06)

Two follow-ups embedded in the reviewer's notes on Round 3, both answerable now:

**Does any of this data include client-specific confidential information, and what
classification should the tool carry?** Yes. Two of the three tiers from Round 3 can
carry it: Partner-uploaded documents (client-shared financials, RFPs, briefs) and the
Iris/Sage case and relationship data (past engagement detail, account history) are both
client-specific by nature, not public. The tool's classification should be set by its
most sensitive input, not averaged across sources — **Orange (Confidential) at minimum**,
consistent with Iris case data's classification in Round 3's taxonomy. Treating the tool
as Yellow/Green because CapIQ and public filings are low-sensitivity would be answering
from the wrong tier.

**Is Glean access scoped to client-prep data types, or broader?** Sandbox access itself is
now confirmed (per the Tech Lead, 2026-10-06) — the mirror's [Data Sources summary](../confluence/oi30/data-requirements/data-sources-summary-19619676163.md)
is stale on this point, still marking it "sandbox access TBD." Scope is a separate
question and, as documented, is **broader than client-prep data types**: the same page
describes the Iris-via-Glean grant's magnitude as "Full Bain content library," and the
Bain/Client Relationship Mapping row (same Glean API) as "Bain client portfolio" — both
the full corpus, not a subset. Recommend this be an explicit ask to the KM owner now that
access itself is unblocked: scope the grant to the content types Screens 01–05 actually
retrieve (target-company cases, account relationship data, comparable OI studies, ARC
benchmarks) rather than leaving it at full-library breadth by default.

## Round 5 — technical sign-off gate, 7 items (2026-10-13)

A sharper, more technical round arrived with its own item numbering (2, 5–11). Two of
these surface real conflicts the mirror hasn't recorded before, not just missing detail.

**2 — Vendor access, Managed Access model.** Confirmed: the StatusNeo/Bain ownership
split (StatusNeo owns application/agent logic; Bain owns DevOps, cloud infra, CI/CD) is
documented in Andromeda. **Not yet confirmed**: whether the specific "Managed Access"
pattern asked for — named third-party Entra ID per engineer, Bain-managed device or VDI
only — is what is actually deployed. No access matrix exists in the mirror naming the
data systems reached. This needs IT/onboarding to answer directly, not a documentation
lookup.

**5 — Web filter template and Cloudflare.** This is now a potential **wrong-product**
finding, not a missing detail. Technology Choices adopts Front Door Premium with WAF;
Cloudflare is never named anywhere in the mirror. If Cloudflare is genuinely Bain's
standard edge, Front Door needs to go through Infrastructure as a formal deviation
decision rather than stand as the default. Logged in `context/open-questions.md`. The
template name and the list of public web addresses are both unrecorded — Engineering
needs to supply both regardless of which product is used.

**6 — IaC tool and Glean reference.** GitHub Actions is confirmed and fine for the
release pipeline. The IaC tool (HCP Terraform vs. CloudLaunch-Env0) is named nowhere in
the mirror — CloudLaunch appears once, for provisioning a Snowflake instance, not as a
general IaC choice. For Glean: sandbox access is confirmed (Round 4), but the approver's
name and a citable reference for the in-principle approval, plus the exact content the
read-only grant covers, are still unrecorded.

**7 — Portkey configuration and Foundry's approval status.** The actual Portkey config
and the specific models behind it are not documented anywhere and need to come from
Engineering directly. Separately: Azure AI Foundry's platform approval was **never
closed out** — the VCC meeting's own action item to validate it against Bain's approved
platform list has no recorded resolution, and Technology Choices adopts it regardless.
Logged as its own conflict in `context/open-questions.md`. Technology Choices and the
Andromeda page both need updating once Portkey and the approved model platform are
confirmed.

**8 — Data store and retention.** Unchanged from Round 2: Datadog is confirmed primary.
SharePoint retention/purge policy and the Pendo usage-data scope are still unrecorded —
Engineering to supply.

**9 — Diagrams.** A plain system overview plus a data-flow diagram labelling each
information category by classification is a reasonable ask given Round 4 set the
baseline at Confidential. This is a new artifact to produce, not a documentation lookup
— can draft one from the data sources and classification bands already established
across Rounds 3–4 (CapIQ/public filings = low; Iris case and relationship data = Orange;
Partner uploads = Orange) if useful, flagged as a draft pending Engineering's
authoritative version.

**10 — Out-of-date documents.** Identifiable from the mirror: the data-platform
statement (superseded Technical Stack names Snowflake as a current enterprise
analytical platform; Technology Choices has it as north-star only, Parquet at MVP — the
same staleness already flagged for ADR-008), and the gateway/model statements from item
7 above (Technology Choices and Andromeda both need the Portkey correction). The
**login** and **calculation** statements referenced aren't identifiable from the mirror
as currently searched — need the specific page/statement cited before a correction can
be drafted.

**11 — Personal cloud accounts.** Acknowledged as an action item, not a documentation
question: protocol testing needs to move off personal Azure accounts onto a Bain-owned
sandbox. This is a commitment to execute, not something the mirror can confirm has
already happened.

## Round 6 — adequacy follow-ups on items 2–8 (2026-10-13)

A reviewer scored each item and gave item-specific follow-ups. Items 3 and 4 are closed;
2, 5, 6, 7, 8 need another pass, addressing the follow-up text directly rather than the
original question.

**3 — Closed.** No further answer needed. If a learning capability is added later, it
goes back through Archie (the TRA-linked governance gate named in the technical
architecture diagram) before it can proceed — noted for future reference, not acted on
now.

**4 — Closed.** No further answer needed. Publishing the MCP interface externally is
explicitly out of scope for this review and will need its own review when it happens.

**2 — the contradiction, specifically.** The reviewer is right that "no
infrastructure-level access" and "StatusNeo is provisioning" (our Round 1/2 answer to
item 5) can't both be true as stated. Proposed reconciliation, pending IT confirmation:
StatusNeo engineers hold named, third-party-marked Entra ID guest (B2B) accounts with no
standing Azure portal or subscription-level access; "provisioning" means StatusNeo
submits infrastructure-as-code changes through the Bain-owned CI/CD pipeline, which Bain
reviews and applies — so StatusNeo never holds infrastructure credentials directly, only
pipeline-mediated change requests. This is a proposed clarification, not yet a confirmed
operational fact — flagged as such. The specific data-systems list is still outstanding.

**5 — Infrastructure sign-off and the template.** Two distinct asks: (a) formal sign-off
from the Infrastructure team to continue using Front Door Premium WAF instead of
Cloudflare (Bain's stated standard edge) — this is being sought now, not yet obtained;
(b) the WAF template name, and confirmation of whether an env0 template was used —
neither is confirmed; Engineering to supply.

**6 — Glean's approved access scope.** Still the one open piece: what content the
approved, confirmed Glean access actually covers. Access itself has been confirmed since
Round 4 — only the scope is outstanding, pending the KM owner.

**7 — Portkey, restated.** The response on file for this item still reads "Azure API
Management, GenAI gateway pattern," which is the pre-correction answer from before Round
2. Replacing it: model traffic routes through **Portkey**, Bain's approved AI gateway —
Technology Choices' API Management framing is what needs correcting, not what's in use.

**8 — SharePoint retention.** Still outstanding: what data is held in the SharePoint
interim store, how long it remains, and when it's purged. Not yet defined; Engineering
to supply.

## Round 7 — AI & ML governance intake form (2026-11-13)

A different form surfaced — the AI & ML section of what appears to be the formal GRC
intake. Six fields, answered from what's already established across Rounds 1–6:

**AI capabilities.** Agentic synthesis over retrieved data: entity resolution, peer
discovery and benchmarking (deterministic CapIQ-based plus GenAI/web-search ranking),
case-for-change narrative framing, lever prioritisation, cost-bar and NWC calculation
(OI 3.0's own engine, not VCC's), RAG-grounded chat grounded in CapIQ/LSEG/10-K/Iris
content with source citation, confidence scoring per data completeness, and
format-neutral exhibit/deck generation.

**AI model(s).** Routed through **Portkey**, Bain's approved AI gateway (per Round 2/6
correction) — model selection is deferred to deployment per Technology Choices, not
fixed in the architecture. Whether the named agent/model platform in the architecture
docs (Azure AI Foundry) is itself on Bain's approved list is **still unresolved** — the
VCC workshop's own action item to validate it was never closed out (`context/open-questions.md`).
Not presenting this as settled.

**User-provided input data in custom model.** No, by default — red/confidential Partner
data is "never used for model training" per the VCC meeting ruling, matching Legal's
no-training condition (item 3, Closed in Round 6). A later-stage, opt-in-gated learning
capability is described in the architecture diagram but not implemented; it goes back
through Archie for review before any activation. Partner-Private data is session-scoped
and "evaporates on close."

**Personal data in custom model.** No — follows from the no-training answer above, and
from Technology Choices' explicit decision not to build a vector store or any persistent
reusable retrieval index at MVP or north star "unless retrieval quality is measured to
be insufficient." Retrieval is on-demand against existing systems (CapIQ, LSEG,
Glean/Iris), not a persistent index OI 3.0 builds and reuses itself.

**AI Transparency Mechanisms.** Transparency is a stated design requirement, not an
add-on: every number must be drillable to source, reasoning, and confidence level.
Mechanisms in the design: RAG-grounded responses citing sources rather than pure LLM
inference, a per-datapoint confidence score driven by source completeness, a Log tab
recording agent routing/classification decisions, a Sources tab showing retrieved and
uploaded documents, and an audit log of inputs/outputs/metadata per deck generated
(VCC meeting action item).

**AI Human Oversight process.** "Partner retains judgment; agents do synthesis" is the
stated operating principle — "AI as enabler, not decision-maker." Hard gates block
progress on critical missing input (e.g., unresolved conflict-of-interest or
data-residency checks, missing financials for a private target); soft gates proceed but
flag lower confidence. The partner reviews and can override every agent proposal
(peer set, framing, lever ranking) before it reaches a client-facing deck, and is
accountable for what goes in front of the client.

**AI Ethical Considerations (Fairness + Bias).** No page in the mirror states a fairness/
bias policy — this isn't covered by written governance, only by mitigations visible in
the architecture and test plan. The tool doesn't process personal or demographic data
about individuals (per the "no personal data in custom model" answer above), so
classic fairness-in-decisions-about-people doesn't directly apply; the bias risks that
do apply are analytical: skewed peer comparability, source bias, and LLM hallucination.
Mitigations already in the design: the partner can always override an agent's peer
proposal and sees the comparability rationale behind it rather than a black-box result;
every recommendation requires source-level traceability specifically so hallucination is
demonstrable, not assumed absent (per [UX workshop open questions](../confluence/oi30/roadmap-business-requirements/ux-workshops-open-questions-from-dev-team-19714244769.md),
item 11); and the [agent validation test plan](../confluence/oi30/architecture/agent-validation-test-plan-19765133323.md)
treats judge variability/bias in automated quality scoring as a named risk, mitigated by
versioning judges/rubrics and calibrating against an analyst-reviewed sample. Not
presenting this as a ratified ethics policy — it's the set of concrete mitigations the
mirror actually supports.

## Round 8 — GRC intake, data storage and processing (2026-11-13)

Eight fields on data storage/processing. Two of the form's pre-filled defaults ("No
integrations," "No — personal data is not processed by [a] 3rd party") are very likely
wrong for this application and should not be submitted as-is.

**Data Storage Systems.** Azure SQL Database (application/OI state, Serverless General
Purpose) with Azure SQL ledger tables for the audit trail; Redis (application state);
Azure Blob Storage (immutable, legal-hold policy, for audit); SharePoint (Parquet-format
per-run analytical files, Partner-uploaded documents, native Foundry-agent retrieval);
Azure Key Vault (source credentials). Snowflake is north-star only, not current.

**Bain, Client or 3rd party integrations.** The "No integrations" default is wrong. Live
integrations: CapIQ, SEC EDGAR, LSEG/Refinitiv, Glassdoor/Fishbowl, FRWD (3rd
party/licensed data); AI model provider(s) behind Portkey; Pendo (product analytics);
Datadog (optional monitoring) — plus Bain-internal: Aura, Iris/Glean (Sage), ARC Data,
GitHub Actions. This needs correcting before submission.

**Data storage, processing, and transmission locations.** "United States" is correct
today — [Opportunity Catalyst in Greater China](../confluence/oi30/roadmap-business-requirements/opportunity-catalyst-in-greater-china-19853082640.md)
confirms the platform "runs entirely from a single US region." It will need revisiting
if Greater China offices are brought on, since mainland-China cases default to a
different cloud entirely by Bain policy.

**Data Residency Requirements.** "No — no residency requirements" is only correct if
Greater China is out of scope for this launch. Per the same page: mainland-China-billed
cases require written client consent and an SOW data-transfer clause before any work
starts, and nothing in the product enforces this today — logged as its own entry in
`context/open-questions.md`. Hong Kong cases carry no additional requirement.

**Does any personal data leave Bain's infrastructure or get processed by a third
party?** The "No" default is very likely wrong. Data is sent to multiple third parties —
CapIQ, LSEG, SEC EDGAR, Glassdoor/Fishbowl, FRWD, and the AI model provider(s) reached
via Portkey (OpenAI, Claude, and Azure AI are all named as "in the current design" per
the Greater China assessment), plus Pendo and Datadog if enabled. Whether any of that
specifically qualifies as *personal* data hasn't been assessed — recommend answering
"Yes" and listing sub-processors rather than submitting "No."

**Sub-processors.** Draft list, to be confirmed by Engineering rather than treated as
final: CapIQ (financials), LSEG/Refinitiv (analyst reports), SEC EDGAR (public filings),
Glassdoor/Fishbowl (workforce sentiment), FRWD (CPG benchmarks), the AI model provider(s)
behind Portkey (prompt/context data for inference — provider still unconfirmed, see item
7 above), Pendo (usage analytics), Datadog (telemetry, if adopted).

**Retention and purge.** Mixed. Partner-Private session data is session-scoped and
evaporates on close — not retained. The audit trail is immutable with a legal-hold
policy — retained indefinitely by design. The SharePoint interim store's retention/purge
policy is still undefined — the same open item carried since Round 2.

**DSAR (Data Subject Access Request) process.** Not documented anywhere in the mirror —
a genuine, unaddressed gap, now logged in `context/open-questions.md`. Personal data can
plausibly appear in Partner-uploaded documents and Iris/Sage case data, so this needs
building before launch rather than answered with a placeholder.

## Round 9 — access controls and privacy configuration (2026-11-13)

**Access controls.** Who: end users are Partners, authenticated via Entra SSO; engineers
are StatusNeo, under the Managed Access model proposed in Round 6 (named guest accounts,
no standing infrastructure access); admins are Bain's platform team. What's in place:
Role-Based Data Access (RBDA) is a stated architectural principle across every
architecture page — access controlled independently of the consuming app or agent,
enforced at the data/service boundary rather than only in the UI, with row-/column-level
security, least-privilege authorization, and workload identity for agent-to-service
calls. Documents carry role-based access control natively via SharePoint; the audit
trail sits in Azure SQL ledger tables. **Genuinely open, not yet resolved**: Technology
Choices' own list of undecided items names "role set per case and what each role gates"
and "whether per-document/MNPI access control ships at MVP or later" as open decisions —
so the principle is firm, the concrete role model isn't finalised yet.

**Can users control how their data is used? (opt-outs).** No documented self-service
opt-out exists for analytics, personalisation, AI features, or data sharing. The closest
related mechanisms are policy-level defaults rather than user-configurable settings: no
cross-Partner data flow by design, and no model training without affirmative opt-in
(opt-in, not an opt-out toggle). Recommend answering that user-controlled opt-outs don't
exist today, rather than implying a settings panel that isn't there.

**Where are privacy controls configured?** There's no dedicated privacy-settings panel,
for admins or end users — by default, this means everything is enforced centrally rather
than left to individual Partners: entitlement logic at the BFF, Azure identity services,
Key Vault, and SharePoint's native RBAC. So the honest framing is "centrally enforced by
design, because no individual-level privacy toggle exists," not "centrally configured in
a named admin console" — no such console is described anywhere in the mirror.

## Round 10 — hosting, infrastructure provisioning, CI/CD (2026-11-13)

Another section of the GRC intake. Two more pre-filled defaults are very likely wrong,
on top of the two flagged in Round 8.

**Hosting Type.** "Bain Managed Cloud" is correct; should be specified as **Azure**
specifically, not left generic — Technology Choices is Azure-first throughout, no other
provider is named anywhere in the mirror.

**Hosting Cloud Environments** (list all cloud accounts/subscriptions). Not documented
anywhere — genuine gap. Can't be filled from the mirror; needs the actual Azure
subscription/tenant identifiers from Engineering.

**Infrastructure Provisioning (env0 IaC) — flag the default.** "Yes, using a standard,
unmodified env0 template" should not be submitted without checking first. Our own
`decisions/002-deployment-target-for-gls.md` (2026-08-31) explicitly **deferred**
infrastructure-as-code for the GLS deployment in favour of a manual, one-command deploy,
and cites the Agent Validation Test Plan placing IaC validation outside MVP QA scope
entirely, excluding Terraform, Bicep, PSRule and Checkov. Bain's own Architecture
Assessment Tracker (September) still listed the IaC tool as "TOOL TBD." If IaC has since
been adopted for MVP build-out post-GLS, that's news this request doesn't have — get
current-state confirmation from Engineering before accepting the pre-filled "Yes."

**Infrastructure Template** (exact name/version). Not documented — same gap flagged in
Round 5, still open.

**Has Public Endpoints? — flag the default.** "No" is very likely wrong. Technology
Choices adopts Front Door Premium with WAF specifically because the application has an
internet-facing endpoint for Partners to reach — a WAF has nothing to protect if there's
no public endpoint. Recommend "Yes," described as WAF-protected via Front Door with
private endpoints and public access disabled on the origin behind it.

**Hybrid/Dedicated Connectivity.** "No" is plausible and not contradicted by anything in
the mirror — no ExpressRoute/VWAN is named anywhere. Treating this as likely accurate,
but on an absence of documentation rather than an explicit confirmed "No."

**Code Repositories.** Out of reach from this workspace by design — this review
workspace is explicitly separate from StatusNeo's product codebase (per `CLAUDE.md`), so
the actual repository URLs aren't something to guess at. Needs StatusNeo/Engineering to
supply directly.

**CI/CD Pipeline level, and details.** Tool is confirmed as **GitHub Actions**. Per
`decisions/002`, the GLS-era pipeline was deliberately thin: PR gates blocking merge
(unit, contract, lint, CodeQL, secret scan, dbt compile), then on merge — integration
tests, golden fixtures, property tests, image scan — followed by a one-command deploy to
a single environment (`az containerapp up`). Multi-environment promotion, blue/green,
and a manual production approval gate were not part of that GLS-era setup. Whether a
fuller pipeline (and a manual approval gate specifically) has since been built for
MVP/production is unconfirmed — needs Engineering to confirm current state rather than
assuming the GLS-era thin pipeline still describes it.

## Round 11 — application security controls (2026-11-13)

This section's toggles default to "No" across the board (HTTPS, security headers,
injection/XSS, session management, cookies, CSRF) — that reads as an unanswered default,
not a genuine negative assessment, and none should be submitted without checking first.

**Input & Output Sanitization.** Confirmed from Technology Choices §9.4: "Content Safety
at the gateway is the control" for prompt injection — select **"AI model inputs are
validated and sanitized before processing."** Everything else in this multi-select
(output sanitization before DB write, malware scanning on uploads, schema validation on
uploads, parameterized queries/ORM) isn't explicitly confirmed in the mirror. Don't check
"controls are documented and consistently applied across all input/output types" or "no
formal controls are in place" — neither is accurate; the honest middle is "controls are
in place but not consistently applied," pending Engineering confirming the rest.

**Secrets Management Platform.** Confirmed: **Azure Key Vault** only — "Source
credentials: Key Vault references, Adopt" (Technology Choices §7). Not plaintext env
vars, not hard-coded.

**Service authentication.** Confirmed: **Yes – Managed Identity.** Workload identity is
named as a cross-cutting platform capability across every architecture page — this is
the Azure Managed Identity pattern, not shared credentials.

**Penetration testing vs. automated scanning — these are different questions.**
Confirmed automated scanning: **GitHub Advanced Security** (CodeQL + secret scanning),
per `decisions/002` and Technology Choices' testing sections. A named *container/image*
scanner isn't confirmed (decisions/002 mentions "image scan on merge" without naming the
tool — could be GHAS's own, Trivy, or Wiz). Whether an actual human-driven **penetration
test engagement** has occurred is genuinely undocumented — don't conflate GHAS (static/
secret scanning) with a pentest; flag the pentest-engagement status as needing the
Security team to confirm directly.

**HTTPS and certificates.** The "No" default is very likely wrong — Front Door
terminates TLS and origins run on private endpoints with public access disabled, which
requires HTTPS throughout. Recommend "Yes," confirmed by Engineering.

**Sensitive data in client-side environments.** Here "No" is likely the *correct*
answer, unlike the other toggles in this section — Technology Choices' rejection of
Next.js specifically cites the BFF pattern holding tokens/secrets server-side rather than
exposing them to the client ("blurs the boundary the BFF exists to hold").

**Security headers, secure session management, secure cookie configuration, CSRF
protections.** None of these four are confirmed either way in the mirror. The BFF/SSO
pattern makes "Yes" plausible for several of them by common framework default, but
nothing states it explicitly — recommend getting an explicit Engineering confirmation
for each rather than accepting the pre-filled "No" or guessing "Yes."

## Round 12 — patching and maintenance plan (2026-11-13)

Confirmed from Technology Choices §9.4's control table: **static analysis** — CodeQL via
GitHub Advanced Security, every pull request; **dependency vulnerabilities** — Dependabot,
with alerts treated as blocking rather than advisory, continuous; **container image
scanning** — Microsoft Defender for Cloud plus Trivy in the pipeline, every build; **secret
scanning** — GitHub secret scanning with push protection, every push. Infrastructure-level
patching is handled by Microsoft as part of the managed Azure services in use (Container
Apps, Azure SQL, etc.) rather than patched manually, with Microsoft Defender for Cloud
providing continuous posture management across the environment (§7, Adopt).

This also closes the one open piece from Round 11 — the container/image scanning tool
is now confirmed as **Microsoft Defender for Cloud and Trivy**, not left as "unconfirmed."

**Honest gap**: no explicit SLA is documented for how quickly a blocking Dependabot
alert must be resolved once raised, or a stated cadence for non-blocking/low-severity
findings. The model is continuous and gate-based (patch when a scan flags something,
not on a calendar), but if the reviewer wants a specific time-to-remediate figure,
that needs Engineering to supply it.

## Round 13 — confirmed against a fresh sync, not stale cache (2026-11-13)

Triggered a manual Confluence sync (`workflow_dispatch` on `confluence-sync.yml`) to rule
out the three still-missing Round 10 fields (hosting subscription/tenant ID, env0
template name+version, code repository URL) being a sync-lag artefact rather than a real
gap. The sync succeeded and picked up one new page — [Testing an Quality](../confluence/oi30/architecture/testing-an-quality-20035436698.md)
(QA strategy, added 2026-11-12). None of the three fields appear in it or anywhere else
in the refreshed mirror. The new page's own "Open Decisions" list corroborates the
gap directly: **"Official post-GLS QA environment and deployment cadence"** is listed as
still needing team agreement, dated this week — consistent with Round 10's finding that
post-GLS infrastructure specifics haven't been written down, not merely unmirrored.

## Round 14 — code-level review supersedes documentation (2026-11-23)

A reviewer with direct access to StatusNeo's infrastructure/application repositories,
Terraform state, and Portkey logs returned findings that contradict several answers
this workspace gave from `confluence/` alone. This is a different kind of input than
Rounds 1–13: it's ground truth from the actual system, not a documentation gap. Items
5, 6, 7, 8, 11, 12, 13 are Engineering/StatusNeo's to answer with real evidence (a
config, a log line, a merged PR) — **not answerable from this workspace**, which has no
access to those repositories, and fabricating evidence here would be worse than useless
in a security sign-off. Items 2 and 14 are Technical Lead-owned; the reviewer's own
comment supplies enough ground truth to draft corrected answers now, recorded below and
given to the user directly in-chat.

**What this changes going forward**: `context/open-questions.md` now carries a standing
entry that the mirror describes what was decided, not what's deployed, given the
confirmed gaps (Cloudflare+Front Door live in Dev/UAT; PostgreSQL/Redis/Blob in place of
Azure SQL/SharePoint; Dev running in Germany West Central / Sweden Central rather than
US-only; Portkey specified in contracts but not wired into Dev/UAT agent calls; a
personal OpenAI key still referenced for local dev). Any future answer to this
questionnaire that touches deployed infrastructure should be flagged for Engineering
verification against the live system rather than answered from Technology Choices alone.

**Other reviews — recommendation given to the user directly, not drafted here**: a risk
rating recommendation (Low → High), a Data Privacy relay of three findings (deferred PII
redaction control, Pendo capturing full names, the form's internal contradiction on
third-party personal-data processing), and corrected Security answers (headers and TLS
confirmed present on live sites, contradicting the form's "No"). See chat for the
delivered text — these are time-sensitive relays better sent now than re-derived later.

## Round 15 — Engineering's full answer set, via Archie (2026-11-25)

Engineering returned a complete, dated answer to every Round 14 item (`Archie_OC.xlsx`,
24 Nov 2026) — real evidence, not documentation: hostnames, PR numbers, Terraform state,
a WAF-mode fix already shipped, and a commit-history remediation already completed. This
is distilled in full into `context/oc-deployed-architecture.md`, which now supersedes
`confluence/` for deployment questions. Summary of resolution:

**Closed**: item 2 (vendor access — system list, provisioning owner, and commit-history
remediation all supplied, including a now-enforced `@bain.com`-only push ruleset), item 7
(Portkey — live for Dev, migrating for UAT, full config given), item 11 (personal cloud
accounts — corrected, PR #368), item 12 (Cloudflare lock — Prevention + Block live since
20 Nov), item 14 (all four form corrections given with evidence), the Security section of
Other Reviews (headers/TLS/sessions/cookies/CSRF all confirmed Yes against the live site,
pentest honestly stated as not done), and the Data Governance condition (Beta is
confirmed internal-data-only, no client documents).

**Partially closed, something still outstanding**: item 5 (template/hostnames answered;
CloudLaunch template version still unconfirmed), item 6 (tool question closed; Glean
reference is a described sandbox, not yet a cited ticket/document), item 8 (stores and
Pendo corrected; classification mapping and several retention/deletion dates still "to be
confirmed"), item 13 (full picture given; several dates for merging to `main` and
splitting the Terraform workspace still "to be given").

**Not closed — this is a disclosure, not a fix**: the Data Privacy condition of 7 October
(personal data removed/redacted before upload) is **not met** — PII/DLP detection and
redaction don't exist and are now explicitly planned for January, after the Beta.
Engineering is requesting interim acceptance (Beta-only internal data, Bain-only access,
per-case visibility) rather than claiming the condition is satisfied. That acceptance is
Data Privacy's call, not something this workspace or Engineering can self-grant.

**Risk rating**: still explicitly "to be set" — Engineering supplied facts, not a
rating. See `context/oc-deployed-architecture.md` for the updated reasoning: more
reassuring on scope (Beta-only, no client documents, de-identified Pendo), unchanged on
the PII-redaction gap Data Privacy's approval was conditioned on.

## Round 16 — classification per system, and retention (2026-12-29)

**Classification — a recommendation for the Tech Lead to confirm with Data Governance.**
No page in the mirror defines Bain's levels. What the record holds comes from reviewers
on this request: Red = Restricted, Orange = Confidential, Orange is the top level for
this tool (Round 14, item 9), CapIQ and public filings are Yellow or Green and Iris case
data is Orange (Round 3). Yellow's and Green's formal names are not stated anywhere.
Rule applied: a store takes the level of the most sensitive thing it holds.

| System | Recommended | Why | Condition |
| ------ | ----------- | --- | --------- |
| GitHub (core, UI, infra) | Yellow | Code, Terraform, settings; secrets live in Key Vault | No case data or uploaded documents committed as test fixtures |
| PostgreSQL | Orange | Case records and text extracted from Partner uploads | — |
| Blob Storage | Orange | Partner uploads, parser output, evidence | Holds the Yellow CapIQ snapshot too; if Bain classifies per container, `company-search` alone is Yellow |
| Redis | Orange | Users' Entra tokens and names in sessions | Status streams carry ids only |
| Key Vault | Orange | Keys that open the Orange stores | Confirm Bain does not put credentials in Red; if it does, this is the tool's only Red |
| Service Bus | Yellow | Events carry ids, hashes and codes only (item 9) | Becomes Orange if any message carries file names or document text |
| Foundry | Orange | Chat history and document sections sent for extraction | — |
| Log Analytics, Datadog | Yellow | Designed to hold no document or prompt content | Failed spans go to logs as lines, so this design needs checking, not assuming |
| Snowflake | Yellow | Licensed company data only, no case data | — |
| Portkey | Orange | Prompts carry case content and upload sections | Its stored level depends on whether Bain's workspace logs request bodies |
| Glean sandbox | Orange | IRIS case records | — |

Not on Archie's list but in the record: Document Intelligence (processes uploads,
Orange), Pendo (object id, role, page addresses with case ids, Yellow), Event Grid
(as Service Bus). Personal data is a separate flag from level: object ids and names
sit in Redis, PostgreSQL, logs and Pendo whatever their level.

**Retention**: values as set are recorded in `context/oc-deployed-architecture.md`.
Still open: TLZ-LA and Datadog retention (Bain DevOps), and the records-policy period
for audit and evidence (Sandeep). Once that period is known, enforce it with a
time-based immutability policy on the `audit` and `evidence` containers — soft delete
is recovery, not retention.

## Sign-off

_Tech Lead decision and date — pending._
