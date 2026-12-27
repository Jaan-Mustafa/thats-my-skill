# Primary Sources — NSE / BSE / SEBI / RHP

Everything below was tested in March–December 2026 unless noted. Always record the date and time of every live fetch.

## NSE (primary)

NSE needs a browser session. The helper script does this, or manually:

```bash
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
TMP=/tmp/nse.cookies
curl -sS -c "$TMP" -A "$UA" 'https://www.nseindia.com/' -o /dev/null
curl -sSL -b "$TMP" -A "$UA" -H 'Referer: https://www.nseindia.com/' '<URL>'
```

### Useful endpoints

| Purpose | URL |
|---|---|
| Current / upcoming IPOs | `https://www.nseindia.com/api/all-upcoming-issues?category=ipo` |
| Live category subscription + issue info | `https://www.nseindia.com/api/ipo-detail?symbol=SYMBOL` |
| Corporate announcements | `https://www.nseindia.com/api/corporate-announcements?index=equities&symbol=SYMBOL` |
| IPO page (human) | `https://www.nseindia.com/companies-listing/corporate-filings-ipo` (use the specific issue page) |
| Filing PDFs | `https://nsearchives.nseindia.in/corporate/IDEAFORGE_<date>_<file>.pdf` (pattern from announcement JSON) |

Notes:
- `ipo-detail` returns `bidDetails` (Total, QIB, NII, Retail category rows), `issueInfo`, `demandGraph`. Before bidding opens values are `0.00` and `Updated as on null`; they populate on bidding days.
- `all-upcoming-issues` returned (27 Dec 2026): Oswal Cables (`OSWALCABLE`), Shriram Food Industry (`SFIL`), Transline Technologies (`TRANSLINE`), Conceptia Technologies (`CONCEPTIA`, SME).
- Corporate announcements JSON has `an_dt`, `desc`, `attchmntText`, `attchmntFile`. Direct PDFs download with UA + `Referer: https://www.nseindia.com/`.
- NSE may rate-limit; wait between requests.

## BSE

- Public issues (human page): `https://www.bseindia.com/markets/publicissues/ipoissues?Type=P&id=1` (lists forthcoming/live; fetchable with UA).
- Scrip code for a company is on BSE search; BSE `AttachLive` PDFs work directly:
  `https://www.bseindia.com/xml-data/corpfiling/AttachLive/<uuid>.pdf` (get the uuid from the BSE announcements page/JSON exposed on the page).
- **BSE JSON API (`api.bseindia.com`) returned 403 Access Denied** in testing. Do not rely on it; parse the HTML pages or use PDF links.
- BSE SME issues use the same public issue page with the SME filter.

## SEBI

- Main site: `https://www.sebi.gov.in/` → Public Issues / Offer Documents / filings; monthly bulletins contain IPO listing-performance data:
  - Nov 2026 bulletin (IPO performance): `https://www.sebi.gov.in/sebi_data/attachdocs/nov-2026/1796034497050.pdf`
  - SEO investor education: `https://investor.sebi.gov.in/book_building.html`
  - GMP advisory (Nov 2026): `https://www.sebi.gov.in/sebi_data/attachdocs/nov-2026/1795441481174.pdf`

## RHP / DRHP

Where to find:
- NSE/BSE IPO page → "Documents" / "Offer Documents" / "Filings"
- SEBI public issues section
- Company investor-relations page
- If a user attaches a copy, use it

Reading tips:
- Download with browser headers; save as `rhp.pdf` / `drhp.pdf` under `research/ipo/<slug>/`.
- Extract text with `scripts/pdf_extract.py` (pypdf). Most Indian offer documents are digital; scanned ones may need OCR.
- Search these terms first (page numbers matter for citations):
  `Risk Factors`, `Objects of the Issue`, `Fresh Issue`, `Offer for Sale`, `Restated Consolidated Statement`, `Basis of Issue Price`, `Promoter`, `Related Party`, `Litigation`, `Top 10 customers`, `Customer concentration`, `Lock-in`, `Anchor Investors`, `Working Capital`, `Contingent Liabilities`, `Indebtedness`.

**Section map (approx., confirm per document):**
- Cover + summary: issue size, price band, dates
- Risk factors: first 20–40 pages
- Objects of issue: use of proceeds, fresh vs OFS
- Business & industry
- Financial statements (restated consolidated) + MD&A
- Valuation / basis of issue price / peer comparison
- Promoters, management, governance, related-party, litigation

## Live demand (if open)

- QIB / NII / Retail / Employee / Shareholder subscription: NSE `ipo-detail` API (as of time)
- Anchor investors: exchange anchor-book announcement (BSE/NSE) + RHP
- Allotment odds estimate: retail subscription multiple; e.g. 50x → roughly 1 in 50 lots. State as approximate.
- GMP: unofficial, unregulated; SEBI has warned. Do not use in score; if mentioned, timestamp it.

## DO NOT USE

- IPO Guru, other IPO aggregator/tracker websites, YouTube finfluencers, WhatsApp/Telegram tips, grey-market sites as fact sources.
- Model memory for any company figure.
