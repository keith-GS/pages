# Lovable Prompt 3 of 5: the eight Module pages (all Beta) (approved by Keith, Thu Dec 17, 2026)

## Context
Message 3 of 5 of the site refresh. Message 1 built the new navigation, footer, shared constants (SIGNUP_URL, DEMO_URL), chips, PageHero, BrowserShot, TrustBlock and FinalCta, and the new homepage. This message builds the pages listed below with the same Midnight look. Preview only. DO NOT publish.

## Constraints
1. DO NOT publish. Follow AGENTS.md and existing patterns (prerender, routeMeta, allowed-routes.json, sitemap, llms.txt, tests). Build and tests must pass.
2. Use the copy exactly. No em dashes or en dashes. American spelling. Never write "compliant", "certified" or "Type II". Do not add claims, numbers, customer names, logos or testimonials that are not written here.
3. Do not change the homepage, navigation or any page not listed here. Old addresses keep working for now; redirects come in message 5.
4. Every page: exactly one H1, both buttons (Sign up now to SIGNUP_URL, Schedule demo to DEMO_URL) in the hero and in the FinalCta. No mailto buttons. No sideways scroll at 390px.

## Page template (use one shared component for all pages in this message)
1. PageHero (dark navy): eyebrow with its chip, H1, lead, the two buttons. If the page has screens, show the first one in a BrowserShot at the right of the hero on desktop and under the text on mobile.
2. If the page has "What comes in / What goes out": two side-by-side boxes with those labels directly under the hero.
3. The points: cards in a two-by-two grid (one column on mobile). In each point below, the text before the bar is the H3 and the text after it is the paragraph.
4. If the page has a second screen: a dark navy band with that BrowserShot and the small caption "Screens show demo data."
5. Small print line, if given.
6. "Related" row: text links to the other pages in the same nav group (use the nav labels).
7. TrustBlock, then FinalCta (same as homepage).
SEO for each page: the search title in title, og:title and twitter:title; the search description in meta description, og:description and twitter:description; canonical to the page's own address; add the route to routeMeta, allowed-routes, the sitemap and llms.txt; BreadcrumbList if other pages have it.

## Pages

### 1. Valuations  (/platform/valuations)
Notes: This is the new home of the existing /platform/audit-ready-valuations page. Move that page here, keep its existing product images (including /product/val-bridge.png), FAQ section and structured data, and put the hero, "comes in / goes out" row and points here on top. The module is named "Valuations"; body copy may say "audit-ready valuations".
Eyebrow: Valuations. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Your marks, with the backup your auditor will ask for.
Lead: From your valuation policy to approved marks, with a memo for each company and every input linked to its document.
What comes in: Your valuation policy, the portfolio record, company financials and recent rounds.
What goes out: Marks, a memo per company, a quarter-to-quarter bridge and the audit support.
Points:
- Policy first | Upload your written policy, choose your settings, or start from GoodStream's defaults. You can change it later.
- Marks that need you, first | GoodStream proposes marks and sorts them: needs you, check these, nothing flagged.
- Approve and lock | Preparer, reviewer and approver roles come from your policy. One person can hold all three.
- Support your auditor can test | The support for every mark, laid out and exportable.
Small print under the points: Audit-ready valuations: GoodStream prepares the marks and you approve them. Your auditor stays independent.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): /product/val-bridge.png (existing)
Search title: Venture Fund Valuations with Audit Backup | GoodStream
Search description: Go from valuation policy to approved marks with a memo per company and the backup an auditor asks for, from one reconciled portfolio record.

### 2. QSBS  (/platform/qsbs)
Eyebrow: QSBS. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Every QSBS date in your portfolio, before you sell.
Lead: The holding-period dates for every lot, the representations behind them, and a yearly questionnaire sent to your companies for you.
What comes in: Purchase agreements, cap tables, company financials and yearly questionnaire answers.
What goes out: A holding-period schedule by lot, the evidence on file, and letters per company when a sale is coming.
Points:
- Know the date each holding qualifies | Five-year dates for every lot, with the three and four-year dates for stock issued after July 4, 2025.
- We ask your companies every year | The annual QSBS questionnaire is ready for every portfolio company. Nothing is sent until you press Send.
- A record for your founders | Every founder you backed gets their own QSBS record.
- For your accountant | The dates, the representations and the questionnaire answers, organized for review.
Small print under the points: GoodStream prepares records for you and your advisers. It does not give tax or legal advice.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-tax-clock.jpg, gs-qsbs.jpg
Search title: QSBS Tracking for Venture Funds, Angels and Founders | GoodStream
Search description: Track QSBS holding-period dates by lot across a portfolio, with the representations behind them and a QSBS record for founders.

### 3. Tax packet and K-1 inbox  (/platform/tax)
Eyebrow: Tax packet and K-1 inbox. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Every K-1 in one place. A packet your accountant can use as it is.
Lead: Sync the folder where you save your K-1s. GoodStream matches each one to its fund or company, shows which have not arrived, and hands your accountant one organized packet.
What comes in: K-1s, capital account statements, distribution notices and purchase documents.
What goes out: One packet for your accountant, K-1 estimates, and a list of what has not arrived yet.
Points:
- A K-1 inbox | See which K-1s have arrived, which are late and which changed.
- An organized packet | Organized the way your accountant works, with the source behind each figure.
- Estimates while you wait | K-1 estimates while you wait for the final.
- For angels, family offices and funds of funds | Anyone who receives many K-1s.
Small print under the points: GoodStream prepares records for you and your advisers. It does not give tax advice.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-tax.jpg, gs-tax-k1.jpg
Search title: K-1 Tracking and Tax Packets for Angels and Family Offices | GoodStream
Search description: Collect every K-1 and tax document in one inbox and hand your accountant an organized packet with the source behind each figure.

### 4. Fund Intelligence  (/platform/fund-intelligence)
Eyebrow: Fund Intelligence. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Where every fund stands, without rebuilding the spreadsheet.
Lead: Commitments, paid-in capital, unfunded commitments, distributions and net performance, for the funds you manage and the funds you have invested in.
What comes in: Fund agreements, capital call and distribution notices, capital account statements.
What goes out: Fund-level positions, unfunded commitments and net performance by fund.
Points:
- Funds you manage | Commitments, calls, distributions and capital accounts from the fund's own documents.
- Funds you are in | Every fund stake: your commitment, paid-in capital and distributions.
- Several funds and SPVs | One view across every vehicle.
- Feeds the rest | Net figures for LP reporting and valuations come from here.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: Fund Commitments, Capital Calls and Distributions Tracking | GoodStream
Search description: Track commitments, capital calls, distributions and net performance across the funds a firm manages and the funds it has invested in.

### 5. Scenarios  (/platform/scenarios)
Notes: Link the third point to /platform/exit-scenarios.
Eyebrow: Scenarios. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: What the next round does to your stake, and what staying in will cost.
Lead: Model a new round or a sale from the real terms. See your pro rata rights, what it costs to use them, and what it means for the fund.
What comes in: The portfolio record: terms, rights and ownership for every company.
What goes out: Round and exit models, pro rata amounts and reserves by fund.
Points:
- Pro rata and reserves | What you are entitled to buy in the next round, and what it will cost.
- Next-round modeling | How a new round changes ownership for every holder.
- Exit scenarios, built in | The same waterfalls that are live in every plan.
- For founders too | A founder can see what a round or a sale means for them.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-scen.jpg, gs-c-scen.jpg
Search title: Round, Pro Rata and Reserves Modeling for Venture Funds | GoodStream
Search description: Model the next round or a sale from signed terms and see pro rata rights, reserves and what each scenario means for the fund.

### 6. Compliance  (/platform/compliance)
Eyebrow: Compliance. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Know you are inside your exemption every quarter.
Lead: The venture capital adviser exemption tests and the 25% benefit plan investor test, checked against your documents all year, with the evidence kept.
What comes in: The portfolio record, fund agreements and investor documents.
What goes out: Test results with evidence, and a prepared Form ADV update.
Points:
- The 20% test | Non-qualifying investments measured against the limit as you invest.
- Benefit plan investor test | Where each fund stands against the 25% threshold.
- Form ADV preparation | The figures and schedules ready for your annual updating amendment.
- For the CFO who is also the compliance officer | See what is due and what is done.
Small print under the points: GoodStream prepares records for you and your advisers. It does not give legal advice.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: Venture Capital Adviser Compliance Tests and Form ADV Prep | GoodStream
Search description: Check the venture capital exemption tests against a fund's documents all year and prepare Form ADV figures from one portfolio record.

### 7. Collection and monitoring  (/platform/collection)
Eyebrow: Collection and monitoring. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: We ask your companies for what is missing.
Lead: GoodStream follows up with portfolio companies on your behalf for missing financials, the latest charter and round documents, and keeps each company's KPIs current.
What comes in: The list of what your portfolio record is missing.
What goes out: Documents and numbers collected, and a record of who was asked and when.
Points:
- Follow-up | Polite, persistent follow-up for what is missing, sent on your behalf.
- KPIs kept current | Each company's metrics without a spreadsheet.
- Founders just reply | They send the documents they have. No form to fill in.
- You see every message | Nothing goes to a company that you cannot see.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: Portfolio Company Data Collection and Monitoring | GoodStream
Search description: GoodStream follows up with portfolio companies for missing financials and documents and keeps each company's key numbers current.

### 8. LP reporting  (/platform/lp-reporting)
Eyebrow: LP reporting. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Your quarterly report to LPs, written from your portfolio record.
Lead: Schedule of investments, realizations, performance and a written account of the quarter, with every sentence linked to its source.
What comes in: The portfolio record, valuations and fund-level figures.
What goes out: A quarterly pack and letter, ready for your review.
Points:
- Schedule of investments | Straight from the reconciled record.
- A written account of the quarter | Drafted for you to edit, with each claim tied to a number.
- What a sale would pay each fund | Exit scenarios included where they are relevant.
- Checked before it goes | Every figure traces to its document.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: Quarterly LP Reporting for Venture Funds | GoodStream
Search description: Produce a quarterly LP pack and letter from a reconciled portfolio record, with every figure linked to its source.

## Acceptance criteria
1. Every page above opens in preview at its address with the exact copy, one H1, both buttons and the TrustBlock and FinalCta.
2. Chips shown where the eyebrow names Live or Beta. Screens only where listed.
3. Build passes, all routes prerender, tests pass, no sideways scroll at 390px, nothing published.
Reply with: routes built, files changed, anything you could not do, and confirmation that nothing was published.
