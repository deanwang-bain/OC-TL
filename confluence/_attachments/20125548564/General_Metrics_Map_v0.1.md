# General Metrics Map v0.1: what other industries add, and a temporary default map

*Draft for review, 16-Dec-2026. Rows: `general_metrics_map_v0.1.csv` (same row structure as the Pharma map). Nothing is built in HTML until this is agreed.*

## 1. The short answer

- **What we have.** Seven OI reference cases outside Tech and Pharma were already in the folder (`OneDrive_2026-11-23.zip`) and had never been analysed. Together with their peers they cover **83 company blocks**. All seven use the same workbook template as Tech and Pharma, so their *Income Statement Revised* sheets show every adjustment the case teams made, line by line.

| Case | Date | Sector family | Peers | Non-US? |
|---|---|---|---|---|
| Adidas | Sep 2026 | Consumer: apparel & footwear | 9 | Target DE (IFRS) |
| Beiersdorf | Sep 2026 | Consumer: personal care | 14 (incl. 4 segment peers) | Target DE (IFRS) |
| General Mills | Apr 2026 | Consumer: packaged food | 14 | – |
| Carrier | Mar 2026 | Industrials: HVAC / building tech | 9 | – |
| Dow | Jun 2026 | Chemicals | 6 | – |
| Graphic Packaging | Mar 2026 | Paper & packaging | 10 | – |
| Honda | Oct 2026 | Autos | 14 (+ own Automobile segment) | Target JP (IFRS) |

- **What we do not have.** There is no reference case for **oil & gas, power/utilities, mining, retail, banks, telecom or transport**. What §5 says about them comes from domain knowledge. It is not backed by evidence, and BCN or a reference case must confirm it before any row depends on it. (Insurance is already covered by the FS&I gap analysis.)
- **Non-US knowledge is substantial.** It covers 3 non-US targets and **40 non-US companies** in total (DE, FR, CH, NL/UK, Nordics, AT, JP, KR, CN, MX). They report under IFRS, JGAAP and K-IFRS, and in 10 currencies. Combined with the OI3-594 wrapper rules and the Reporting Format Alignment spec v1, this is enough to start.
- **Your concern is confirmed by the data.** Tech peers mostly publish a non-GAAP figure for each line. In these industries the main route is to **allocate total adjustments pro-rata across the cost lines** (P1 option 3) and to **move costs into other lines using another company's split**. Tech and Pharma treated both as exceptions. The general map must therefore record provenance (reported, allocated-internal or allocated-peer) on every comparable input.
- **The core KPI set holds.** Every one of the 7 decks uses the Pharma core: TSR, revenue CAGR, projected growth, adj. EBIT margin, gross margin, SG&A %, R&D %, cost productivity, CapEx %, ROCE, DSO / DIO / DPO / CCC and EV/EBIT scenarios. The difficulty is in building the comparable inputs, not in choosing the KPIs.

## 2. The 12 complications, with evidence

Each complication is tagged with the pattern it creates or extends (§3). "Count" is the number of company blocks where the case team did it.

| # | Complication | What the workbooks show | Count / examples | Pattern |
|---|---|---|---|---|
| C1 | **Non-GAAP only at total level** | The company gives one adjustment total (EBIT or EBITDA). The team spreads it over COGS / SG&A / R&D by reported-cost share (`K39*K15/SUM(...)`) | ≥15: Carrier, JCI, Eaton, ABB, Honeywell, Rockwell, Huntsman, Amcor, Smurfit Westrock, Post, Kellanova, Mondelez, GM, Ford, Shiseido, Lennox | P1 v3 |
| C2 | **Long tail of one-off items with no shared names** | Well over 100 distinct item labels, e.g. Dow "Digitalization costs", "Argentina peso deval"; Mondelez "war in Ukraine", "2017 Malware incident"; JCI "AFFF settlement", "Cyber incident", "warehouse fire"; GM "Cruise", "EV strategic realignment"; Ford "Model e impairment"; Honda "EV losses"; Tyson "plant fire insurance" | All 7 cases | **P17** (item taxonomy) |
| C3 | **Re-bucketing is routine, often with another company's split** | Shipping & handling / distribution moved between COGS and SG&A using *Lululemon's* split (Nike, Under Armour, Deckers) or *Colgate's* split (Henkel). Freight, logistics and warehousing moved into COGS (Bimbo, Post, Nestlé, International Paper) | ≥14 | P13 v2 |
| C4 | **R&D buried in COGS or SG&A** | R&D carved out of COGS or SG&A pro-rata: Toyota, Nissan, GM, Ford, BMW, VW, Daikin, Schneider, Unilever, P&G, Kao, Colgate, Estée Lauder, McCormick, Kraft Heinz, Mondelez, Tyson. ANTA moves R&D from COGS to S&M; Kia moves testing costs | ≥20 | P13 v2 |
| C5 | **Captive finance arms (autos)** | Finance revenue sits in revenue, finance interest and opex sit in COGS, and FS receivables sit in trade receivables. Hyundai: FS receivables ₩35.3tn vs gross trade receivables ₩3.2tn. The Honda team kept finance in for every peer that has one, so peers without one (Mazda; Kia, whose finance arm is outside its consolidation) do not compare on DSO | Honda, Toyota, Nissan, Ford, GM, Hyundai, VW, Subaru, Mitsubishi | **P18** |
| C6 | **Costs by nature (IFRS) instead of by function** | Mayr-Melnhof reports materials / personnel / D&A / other. The team rebuilt COGS and SG&A by allocating personnel and D&A. BYD's G&A includes "taxes"; International Paper's SG&A includes "taxes other than income tax" | Mayr-Melnhof, BYD, IP; other IFRS filers partly | **P19** (links to Reporting Format Alignment spec) |
| C7 | **Amortisation of acquired intangibles treated both ways** | Dow **adds** amortisation back into the cost lines (deck note: "added proportionately"); Smucker's and Post add "relevant amortisation". Rockwell, Arkema, Honeywell and Mondelez **remove** it. ABB reports "Operational EBITA" | Within one case, rules differ | **P20** (EBIT vs EBITA basis, follow the target) |
| C8 | **The reported "adjusted" measure varies, so the check needs a bridge** | Measures include EBIT before special items (BASF), EBIT excluding special factors (Beiersdorf), Operational EBITA (ABB), core operating profit (Shiseido), comparable EBITDA (Metsä), underlying operating profit (Mondi), ordinary profit (Suzuki, JGAAP), adjusted EBITDA (Lennox, Huntsman, Post). Bridges contain other operating income, equity-method income, NCI, non-operating pension and interest | Every case | **P21** |
| C9 | **Cyclical or negative margins break ratios** | Dow EV/EBIT 186.9x ("statistically meaningless"). Peers with negative EBIT are excluded from CAGR and quartiles (Huntsman, Puma, On, Metsä). Base years sit on the FY21–22 peak | Dow, Adidas, GPK, Honda | **P22** |
| C10 | **Restatements and portfolio changes are frequent** | Unilever ice-cream demerger, Kellanova, Mondelez divestitures, IP and Smurfit Westrock with no restated history, Lennox LIFO→FIFO, Adidas excludes FY19–20 (Reebok, COVID), Under Armour fiscal-year change, VW and BYD on short windows. Each peer gets its own window in the footnotes | Every case | P7 v2 |
| C11 | **Trade AR/AP definitions differ** | Notes receivable included (Daikin, Trane) or excluded (Schneider); contract assets (BYD); only "trade and other" available (Shiseido, Schneider AP); allowance grossed up; bills payable (BYD). **Trade payables are missing for most peers**, so DPO falls back to the CapIQ pull | Every case | P6 v2 |
| C12 | **KPIs that need non-financial operating data** | Honda deck: gross profit, SG&A and R&D **per unit sold** (units come from company disclosures, not CapIQ). Mayr-Melnhof: FTEs split into factory and office | Honda (4 slides), MM | **P24** (gap, like the Pharma pipeline) |

**Also found:** inventory basis (LIFO vs FIFO, which IFRS does not allow) and commodity mark-to-market in COGS (Lennox, Mondelez, Post) → **P23**. Hyperinflation and FX items (Dow Argentina, Mondelez "remeasurement of net monetary position", ABB "FX/commodity timing") → P17 family. Mixed SBC basis (Carrier and GPK decks exclude SBC; On Holding *adds* SBC back into S&M / G&A) → P11 as is.

### Data-quality hazards for the engine (BCN must confirm)

- **Template rows reused for other data.** Carrier and JCI put **product / service revenue in the "S&M" / "G&A" rows** ("reported as supplemental"). Mayr-Melnhof puts personnel expense and FTEs in Line items 4/5. The engine must not trust the row label: canonical matching has to read what the row actually holds.
- **Rebuilds that do not reconcile.** For Post the "Check" row holds a value instead of 1, and WK Kellogg reconciles one year only. Dow books an unexplained residual as "Adjustments (assumed to be under restructuring/other income)". The rule "residuals go to an explicit plug line" (P1) is not always followed.

## 3. Pattern library: what changes

Industries reference patterns; they never copy them (existing rule §6.0). Generic patterns P1–P16 stay as they are. The changes:

| Pattern | Change | Detect (data test) | Routes (in order of preference) |
|---|---|---|---|
| **P1 v3** Non-GAAP basis | Option 3 becomes a main route outside Tech | Is the reconciliation itemised by line? | 1 per-line non-GAAP → 2 GAAP line − itemised items → **3 GAAP line − total allocated by reported-cost share (R&D or the last line takes the remainder)** → 4 CapIQ Standard EBIT, flagged |
| **P6 v2** Trade-only WC | Adds definition variants | Is a trade-only AR/AP line disclosed? | Trade (+ notes if the target includes them) → trade and other, flagged → CapIQ AR/AP. Always remove FS receivables (P18) and contract assets |
| **P7 v2** Periods | Per-peer windows | Is there restated history across the window? | Full window → shortened window for that peer, recorded in the footnote → peer left out of CAGR |
| **P13 v2** Re-bucket | Adds R&D carve-out, S&H via another company's split, freight / logistics / warehousing, testing costs | Is the cost in the line the target uses? | Reported split → split from the company's own notes → **another company's split** (provenance = allocated-peer, name the source company) |
| **P17** Adjustment-item taxonomy | New | Classify each reconciliation item | Map every item to one of 10 families: restructuring / transformation; M&A, integration, separation, divestiture; PPA (intangible amortisation, inventory step-up); impairment & write-down; litigation, legal, environmental, regulatory; MTM, hedging, FX, hyperinflation; non-operating pension; casualty & insurance (fire, cyber, recall); strategic exits (country or programme); SBC. Unknown item → BCN queue |
| **P18** Captive finance | New | Does a finance / FS segment exist inside consolidation? | 1 keep it in, consistently for every peer that has one (what the Honda case did) → 2 carve out FS revenue, cost and receivables, or use the company's industrial sub-totals (Ford excl. Ford Credit, GM Automotive): proposed, not used yet → 3 peer has no finance arm: flag DSO and capital turnover |
| **P19** Costs by nature | New (shares logic with the Reporting Format Alignment spec) | Does the P&L show materials / personnel / D&A instead of COGS / SG&A? | Follow the target's format if the target reports by nature → otherwise rebuild by function: personnel and D&A allocated by the disclosed split, else by FTE mix (MM factory/office), else by peer split |
| **P20** Amortisation basis | New | Does the target's adjusted measure exclude amortisation of acquired intangibles? | Follow the target: EBITA basis = remove for all peers; EBIT basis = add back pro-rata for peers that exclude it (the Dow route) |
| **P21** Reconciliation bridge | New | What does the company call its adjusted measure? | Map it to the canonical adj. EBIT with a standard bridge: ± other operating income/expense, − equity-method income, − NCI, ± non-operating pension, ± interest (JGAAP ordinary profit). Check = 1 or an explicit plug |
| **P22** Cyclical / negative margins | New | Is EBIT ≤ 0 or EV/EBIT > ~50x? | Leave the peer out of quartiles and CAGR and footnote it; replace the target's EV/EBIT with the peer median multiple; flag peak base years |
| **P23** Inventory valuation basis | New | LIFO reserve disclosed, or the method changed? | Restate to FIFO with the LIFO reserve where it is disclosed → flag DIO and GM as not comparable |
| **P24** Non-financial denominators | New, a **gap** | Does the deck use units, tonnes or volume? | From company disclosures only (not CapIQ). Rows sit as gaps for OI3-454, like the Pharma pipeline |

## 4. The general map (temporary default)

**Use it for any industry that has no profile of its own.** The rows are in `general_metrics_map_v0.1.csv`, with the same columns and logic as the Pharma map. Each row has a **tier** (core / conditional) and an **applies-when** test, so one profile covers consumer, industrial, chemicals, packaging and autos targets without mixing industries in any one view.

- **46 rows in total.** 15 comparable inputs, 24 KPIs and 7 benchmark rows.
- **Core (every target, 25 KPI and benchmark rows):** TSR, share price indexed, revenue LTM, historical CAGR, projected growth, segment mix, segment margin, adj. EBIT margin, gross margin, SG&A %, R&D %, cost productivity, CapEx %, ROCE, DSO, DIO, DPO, CCC, EV/EBIT, and the benchmark mechanics (peer set and exclusions, minimum 3 peers, median, top quartile, gap, change first → latest).
- **Conditional (switched on by a data test):** S&M % and G&A % (only when the target **and** at least 3 peers report a comparable split; Beiersdorf found only Henkel); advertising & promotion intensity (consumer); product vs service gross margin (product/service disclosed: Carrier, Trane, JCI, ABB, Honeywell); capital turnover; relative-size regression; per-unit economics (P24 gap).
- **Comparable inputs (15):** adj. revenue, adj. COGS, adj. gross profit, adj. SG&A, adj. S&M, adj. G&A, adj. R&D, adj. EBIT, trade receivables, trade payables, NWC cost base, segment data, operating volumes (gap), net debt and capital employed. **Baseline inputs** stay the CapIQ fields and are never changed.
- **Industry-specific content stays out of the rows.** It lives only in pattern links (e.g. P18 → autos), so a later Consumer or AM&S profile reuses these rows unchanged.

## 5. Industries with no reference case: hypotheses only

*None of this is in our files. It tells BCN where to look first, and the rows must not depend on it.*

| Industry | Likely complications | Effect on the map |
|---|---|---|
| **Oil & gas** | Replacement-cost / CCS earnings vs IFRS FIFO (inventory holding gains); excise and sales taxes inside revenue; exploration expense under successful-efforts vs full-cost; heavy DD&A, so EBITDA(X) replaces EBIT; commodity-driven impairments; integrated segments (upstream / downstream / chemicals) with internal transfer pricing; KPIs per boe (lifting cost, realised price) | P23 extends to CCS; P12 revenue scope (excise); P20/P21 move to an EBITDA basis; P24 (boe, production) becomes central |
| **Power & utilities** | Fuel and purchased power are passed through, so gross margin means little ("utility margin" is used instead); regulatory deferrals; regulated asset base and allowed return; very high CapEx intensity; unbilled revenue distorts DSO | GM and SG&A % drop to conditional; ROCE/RAB returns and CapEx become core; P6 needs an unbilled-revenue variant |
| **Mining & metals** | Royalties and streaming; by-product credits; cost per tonne / AISC; commodity cycles (P22) | P24 central; P22 always on |
| **Retail** | Occupancy and leases (IFRS 16 vs US GAAP), so EBITDA is not comparable; buying and occupancy costs inside COGS; like-for-like sales | P19/P13 lease variant; LFL growth gap |
| **Banks** | No COGS / gross margin; NII, cost-income ratio, CET1 | Needs its own profile (as FS&I does), not this map |

## 6. Decisions needed (BCN / business)

1. **G1:** One temporary "General" profile with conditional rows (recommended), or one profile per sector family now (Consumer, AM&S)? This affects the BAIN industry ids (OI3-459).
2. **G2:** **P20** default basis: EBIT after acquired-intangible amortisation (the Dow route), or EBITA (ABB)? Recommendation: follow the target, defaulting to EBIT.
3. **G3:** Is using **another company's split** (P13, e.g. Lululemon's S&H split) allowed in the engine, or only as a flagged manual override?
4. **G4:** Who maintains the **P17 item taxonomy**, and is an unknown item a blocker or a flag?
5. **G5:** For autos, keep captive finance in (as the Honda case did) or carve it out (**P18**)?
6. **G6:** Which **missing industry** gets a reference case first (oil & gas or utilities)? Without one, §5 stays hypothesis.
7. **G7:** Confirm the data-quality hazards (row reuse, Post / WK Kellogg checks) before any workbook feeds a test.

## 7. Sources and method

- Workbooks: `Income Statement Revised` sheet of the 7 `.xlsm` files (values **and** formulas, read from OOXML), every company block. Decks: slide text and footnotes of the 7 `.pptx` files.
- Existing knowledge reused: `METRICS_MAP_INSTRUCTIONS.md` (P1–P16, D1–D11), `industry_metrics_map.html` (Pharma row schema), the FS&I gap analysis, OI3-594 v4 and `Reporting_Format_Alignment_Spec_v1.docx`.
- Not read: the broker PDFs and the company-named sheets (mostly pasted screenshots). Counts are lower bounds.
