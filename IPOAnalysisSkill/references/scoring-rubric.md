# Scoring Rubric — Default Rules

These are the default user rules. If the user overrides any threshold, use the user's rule and note it in the report.

## Categories and weights (total 100)

Each category is scored 0 / 1 / 2; points = score / 2 × weight.

| Category | Weight | What earns 2 (full) | What earns 0 |
|---|---|---|---|
| Business quality & moat | 15 | Clear leadership, IP/certification/switching costs, diversified customers | Commodity, no differentiation, one buyer |
| Industry & policy tailwind | 10 | Growing addressable market, policy support, long runway | Structurally shrinking, adverse regulation |
| Financial quality | 20 | 3-yr revenue growth, stable/improving margins, CFO ≥ PAT, low debt, reasonable ROE | Falling revenue, negative CFO, high debt, receivables ballooning |
| Valuation vs peers | 20 | P/E / EV-EBITDA / P/B at or below peer median with superior growth | More than ~2× peer median without justification |
| Issue structure & alignment | 10 | Mostly fresh issue, clear growth use, promoters not cashing out | OFS-heavy / promoter exit / vague objects |
| Demand & anchors | 10 | Marquee anchors, QIB ≥10x on final day, anchored book | QIB <1x, retail-only hype, weak anchors |
| Governance / red flags | 15 | Clean litigation, no pledge, stable auditor, low related-party | Veto-level issue present (then score 0) |

## Hard vetoes (any one forces PASS, regardless of score)

1. **SME issue** unless the user explicitly permits SME IPOs.
2. **OFS > 70% of issue size** — the company raises little; existing holders are cashing out.
3. **Operating cash flow negative in at least 2 of the last 3 years** (unless user explicitly allows loss-making/high-growth exceptions).
4. **Serious governance red flag:** auditor resignation/qualification, promoter pledge > 25%, key promoter/management exit, major litigation, regulatory ban, or related-party revenues that look like circular sales.
5. **Valuation > 2× peer median** on P/E or EV/EBITDA without a documented structural reason.
6. **No fresh issue** (100% OFS) — nothing goes to the company.
7. **QIB subscription < 1x on final day** for a GO verdict (if issue is still open, verdict stays WATCH).

## Verdict thresholds

| Verdict | Condition |
|---|---|
| **GO** | Score ≥ 70, no veto, mainboard, and (on final day) QIB ≥ 10x |
| **WATCH** | Score 50–69, or data incomplete, or issue not yet open — re-check on the last bidding day |
| **PASS** | Score < 50, or any hard veto |

- **Provisional rule:** before bidding opens, a high-quality IPO can only be **WATCH** — never GO — because live demand is unknown.
- **Listing-pop trade mode** (user says they only want listing gains): require mainboard, no veto, subscription ≥ 50x total and QIB ≥ 10x on the final day; cap allocation at half the normal cap; still state historical base rates and that allotment is a lottery.

## Position & execution defaults

- Max allocation per IPO: **1–2% of portfolio** (1% base; 2% only if score ≥85 and QIB ≥50x).
- Retail category: bid 1 lot only; use cut-off for listing-pop mode; for long-term use upper band only if valuation passes.
- Pre-write exit: list on listing day if listing-pop mode; long-term hold has a 2-quarter thesis-review trigger.
- Invalidation: if QIB <1x or QIB falls sharply on the final day, downgrade GO to WATCH/PASS.

## Inputs to fetch before scoring

- Price band, lot, issue size, fresh/OFS split
- Post-issue market cap, P/E, EV/EBITDA, P/B vs peers (from RHP basis of issue price + peer table)
- 3-year financials + cash flow + debt + receivables/inventory
- Promoter holding, OFS by promoters/PEs, pledges, litigation, related-party
- Customer concentration, order book, auditor
- Anchor names/amounts, subscription by category (as of timestamp)
