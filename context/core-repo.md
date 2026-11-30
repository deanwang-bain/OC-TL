# `nextgen-opportunity-catalyst-core` — snapshot of `main`, 29 November

*Source: a zip of the repository handed over on 30 November (`…-core-main`). It carries no git
history, so it shows what is on `main` and nothing about when or how it got there. Newest
amendment dates in the ADRs are 2026-11-29, which dates the snapshot. Nothing here is from
Confluence; where this and the mirror disagree, this describes what is built and the mirror
describes what was written down. Earlier account of the as-built system:
[workshops/2026-10-28-system-and-data-architecture.md](workshops/2026-10-28-system-and-data-architecture.md).*

## Shape

3,037 files; about 223k lines of Python and 54k of TypeScript (the hand-built BFF), tests excluded.

| Part | What is there |
| ---- | ------------- |
| **12 services** | experience-bff (TypeScript), identity, case, compliance, audit, company-search, evidence, peer-curation, realtime, **document**, calculation-engine, and search-build-job (a Container Apps job). In the workshop, document-service was *designed, not hosted*; it is now the largest Python service by test count |
| **6 Foundry agents** | peer-discovery, chat-assistant, gls-narrative, deck-planner, deck-writer, and **document-analyst** (new since the workshop) |
| **5 shared packages** in `packages/` | `oc-service-runtime`, `oc-agent-runtime`, `oc-case-data`, `oc-snowflake-client`, `oc-service-testkit`, resolved by path, not a package index (OI3-379, SN ADR-0046) |
| **Database project** | one migration stream per owner under `database/migrations/` (10 streams, including `case-data`), a release job, and a rule that startup never migrates production |
| **Governance** | `governance/service-standards/` plus a checker, `oc-standards`, run in CI and before review; discovery replaces hand-kept registries |
| **Security review** | `security-review/`: a repeatable model-assisted scan with an evidence register |
| **Utilities** | data-product (Capital IQ to Gold), entity-normaliser, search-index-builder, glean-sandbox, document-parsing PoC, journey-docs portal |

Roughly 9,000 test functions across services, agents and packages (a grep count, not CI output).
Per-component coverage floors are set in `coverage-thresholds.json`, 80–98 % for services and
packages. CI covers PR gating, Trivy image scans, agent and service deploys to `dev`, document
evals, a scheduled image scan and a QA report aggregator. **A merge deploys nothing to `dev` on
its own** in the README's account; the deploy workflow's own description says a push under
`services/**` deploys changed services to `dev`. The two statements disagree, so ask which holds.

## What has changed since the 28 October workshop

- **ADRs run to ADR-0058** (59 entries), not 0045. The new ones are mostly the case-data model.
  - **ADR-0053**: a case's values, picks and figures live in one shared library,
    `oc-case-data`, over shared tables, with no gatekeeper service. Values are never deleted
    (Postgres grants enforce it), every value carries source and basis, and picks are versioned.
  - **ADR-0054**: *every KPI is ours.* Snowflake is one source beside documents and the web;
    every ratio is computed by the calculation engine from the case's picks, with the client's
    own KPI SQL kept only as a parity test.
  - **ADR-0055**: pulling and computing company data is one inline library call, not a
    background job, after a target pull on dev took about 12.5 s.
  - **ADR-0057**: the default pick is the user's own, then uploaded documents, then web, then
    Snowflake; no run stops on a conflict, and only *actions* are audited.
  - **ADR-0058**: data is stored by kind, with three containers by lifecycle (`case-data`
    deletable, `case-records` write-once, `reference` shared). Postgres is truth; Blob counts
    only once its row commits.
- **The audit trail is now per case and sealed into write-once Blob segments** (ADR-0021 amended,
  ADR-0035). It still detects tampering rather than preventing it, and write-once on Azure is a
  container retention setting that is **not yet proven** (gate `G-RETENTION`).
- **Documents have a full design**: bounded upload URLs, Office files converted before malware
  scan, content decides which company a document belongs to, a routed outline to
  document-analyst (ADRs 0033, 0046, 0049–0051, 0056).
- **Ownership stopped being unresolved.** `owners.json` now says ownership is *by convention*,
  with one team id, `opportunity_catalyst_team`, and no GitHub team slug, because the
  organisation treats a real team name as personal data. The checker no longer asks for
  resolution. The README still lists `G-OWNERS` as open, which no longer fits. `CODEOWNERS` is
  headed *NOT ENFORCING*: it routes questions and protects nothing. **The only review control is
  branch protection requiring the standards check, which is a repository setting, gate
  `G-REPO-RULES`, still listed open and not visible from a zip.** Ask whether it is on.
- **GLS is on `main`.** `services/experience-bff/src/gls/` (calc, core, load, routes, stages,
  store) and `docs/gls/` are in this snapshot. At the workshop, GLS lived on `stage`, 536 commits
  ahead. Without history this cannot say whether `stage` merged or the work was redone.

## GLS mode on `main`

- **Admitted in `local` and `development` tiers only; refused at startup elsewhere** (verified in
  `src/gls/core/config.ts`, `ADMITTED_TIERS`, and stated in `deploy/runtime.json`). That narrows
  the standing-agenda question about the partner rollout: **on this code, GLS mode cannot be
  what a production tier runs.** Whether the rollout is a dev-tier deployment, or the real
  services, is still unwritten.
- **EX-0001 to EX-0011 are unchanged and still expire 2026-12-31.** They live in
  `docs/gls/overview.md` and the BFF's `service.json` (`exception_refs`) and are deliberately not
  under `governance/service-standards/exceptions/`, because a waiver there must name a control
  the checker implements and none of these rules is one. Still not machine-checked.
- Overview §6: **"Open owner items: None."** Every ruling in a local, uncommitted
  `.local/plans/gls-decisions.md` is applied in the docs. That file is the decision log and it
  is not in git.
- Golden data is never committed; examples in `docs/gls/` are synthetic by rule. Redis holds
  case copies with **no persistence** (a parked owner item): a restart loses every case copy and
  needs `npm run gls:load` again.
- Narrative: `gls-narrative` is a tool-less agent; numbers in its text are fact references the
  BFF checks, never numbers it computes.

## Honest gaps the repo records about itself

- **No Azure estate was reachable** when the adapter conformance matrix was written: every managed
  row reads `managed_evidence_level: not_run` (managed identity, enforced TLS, restore, Redis
  clustering, Service Bus lock semantics, write-once retention, Entra conditional access, Foundry
  enforcement). Local results never clear a corporate IAM, network or retention gate.
- **Security review: one scan, 27 September**, commit `9741a27`, 943 files in scope, **43 %
  read**, three candidates raised and **none registered** (all rejected as hardening without a
  reachable attacker path). It predates every ADR above from 0053 on and the whole of the
  document design. **It is eight weeks old and the code has changed; there is no later run.**
  Wiz and SonarQube gate PRs separately.
- `legacy-baseline.json` still lists `services/calculation-engine` as `legacy`, with a
  placeholder migration exception (`UNRESOLVED-…`, expiry 2027-03-09), while its own
  `service.json` says `lifecycle: active` and it has a service profile, coverage floor (90 %)
  and deploy settings. One of the two is stale.
- **ADR number reuse**: the index says numbers "are never reused", and **ADR-0046 appears twice**
  — *shared runtime code is packaged under `packages/`* (platform.md) and *document-service
  records an upload before it signs* (documents.md). Cite with the file.
- Calculation engine `IMPROVEMENT-PLAN.md`: phases P0–P4b done, P4c (22 behaviour-changing
  findings, including a High on the vendor's period-code grammar on the live path, F139) next.
  Most of its checks were run by the author, not an independent session, and the plan says so.

## What this does not tell us

No Confluence page records any of the above, and the mirror still has no Security Design, NFR,
Observability or Endpoints page. This repository is the only written account of the design.
The next step for the Tech Lead is the reading pass that moves the *Last full review* date — it
has not been done, and this snapshot does not substitute for it.
