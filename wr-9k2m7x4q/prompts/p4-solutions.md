# Lovable Prompt 4 of 5: the five Solutions pages (approved by Keith, Thu Dec 17, 2026)

## Context
Message 4 of 5 of the site refresh. Message 1 built the new navigation, footer, shared constants (SIGNUP_URL, DEMO_URL), chips, PageHero, BrowserShot, TrustBlock and FinalCta, and the new homepage. This message builds the pages listed below with the same Midnight look. Preview only. DO NOT publish.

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

### 1. Venture funds  (/solutions/venture-funds)
Notes: This is the new home of the existing /solutions/vc-operations and /solutions/by-role pages. Carry over the "Questions funds ask." FAQ section and its FAQPage JSON-LD from /solutions/vc-operations unchanged, placed above the TrustBlock. Link words in the points to the matching pages (reconciliation, valuations, LP reporting, compliance, exit scenarios, scenarios, collection).
Eyebrow: For venture funds
H1: One portfolio record for finance, partners and platform.
Lead: Audit, LP reporting, marks and partner meetings all run from the same checked numbers.
Points:
- Finance and the CFO | Reconciliation against your administrator, valuations with audit backup, LP reporting, compliance tests.
- Partners | Ownership, rights and exit scenarios for any company in seconds. Pro rata and reserves before the next round.
- Platform and operations | Stop chasing companies for documents and numbers.
- Solo GPs | A back office without hiring one. Works alongside your fund administrator.
Small print under the points: Live today: portfolio record, reconciliation, governance, exit scenarios. Beta, on request: valuations, QSBS, compliance, LP reporting, Fund Intelligence.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-gov.jpg
Search title: Portfolio Management Software for Venture Funds | GoodStream
Search description: GoodStream gives venture funds one reconciled portfolio record for finance, partners and platform, with valuations, QSBS, compliance and LP reporting.

### 2. Family offices  (/solutions/family-offices)
Eyebrow: For family offices
H1: Direct deals and fund stakes in one record.
Lead: Every direct investment and every fund commitment, checked against the signed documents and the statements you receive, then exported to the reporting platform your family already sees.
Points:
- Direct investments | Terms, ownership and rights for every company you hold.
- Fund stakes | Commitment, paid-in capital, distributions and unfunded commitment, for every fund you are in. Beta.
- Tax season | Every K-1 in one inbox, each checked for the right name and tax ID, and one packet for your accountant. Beta.
- Works with your reporting platform | Export the reconciled record into the platform you report from.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-tax-k1.jpg
Search title: Private Investment Tracking for Family Offices | GoodStream
Search description: GoodStream reconciles a family office's direct deals and fund stakes into one portfolio record, with K-1 tracking and QSBS dates.

### 3. Angels  (/solutions/angels)
Notes: This page exists today at the same address. Keep its "Questions angels ask." FAQ section and FAQPage JSON-LD unchanged, placed above the TrustBlock. Replace the hero and points with the copy here. Keep the existing search title and description if they differ from the ones here (they were set on Dec 2 for search); otherwise use these.
Eyebrow: For angels
H1: Every position and every K-1, without a back office.
Lead: Connect the folder where your deal documents live. GoodStream works out what you own, on what terms, and what is coming at tax time.
Points:
- What you own | SAFEs, convertible notes and shares across every company, with conversions tracked.
- QSBS dates | The five-year date for each holding, from your own closing documents. Beta.
- K-1s and tax packet | One inbox, one packet for your accountant. Beta.
- From $100 a month | For up to 100 positions.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-tax-clock.jpg
Search title: Angel Investor Portfolio Tracker with K-1 and QSBS Tracking | GoodStream
Search description: GoodStream tracks an angel investor's positions, SAFEs, K-1s and QSBS dates from the documents they already have.

### 4. Founders  (/solutions/founders)
Notes: Primary button on this page is "Claim your company" (links to SIGNUP_URL) with "Schedule demo" second, in the hero and in the final band. After the four points add two short sections. Section A, H2 "What a round or a sale means for you": one paragraph "See what a new round or a sale would mean for you, worked from your own terms." with a link "Scenarios" to /platform/scenarios and a Beta chip. Section B, H2 "Who can see what": three short lines: "Claiming your company shows nothing new to anyone." / "You choose which investors see your investment documents and performance, and you can change it whenever you want." / "Questions about how your company's documents are handled? Write to security@goodstream.com" where the address itself is a plain mailto text link. The word "free" appears only in the fourth point.
Eyebrow: For founders. Beta.  (show the word Beta as a Beta chip, not plain text)
H1: Your company's record, in your hands.
Lead: Your investor keeps its copy of your signed deal documents on GoodStream. You can claim a private view of your company built from them. Claiming shows nothing new to anyone. You choose what other investors see.
Points:
- You control sharing | Choose which investors see your investment documents and performance. Change it whenever you want.
- See what the signed documents say | Who owns what, what you raised and on what terms. If it differs from your cap table, you see it first, privately.
- Your QSBS record | For you and your team, with the dates and the representations behind them.
- What it costs | Because your investor uses GoodStream, it's free for you.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-fcap.jpg
Search title: Cap Table Check and QSBS Record for Founders | GoodStream
Search description: Founders whose investors use GoodStream get a private view of their company's capital, a QSBS record, and control over what investors see.

### 5. Accelerators and studios  (/solutions/accelerators)
Eyebrow: For accelerators and studios
H1: One portfolio record for hundreds of companies.
Lead: Every SAFE, convertible note and share across every cohort, in one record. Techstars runs its portfolio on GoodStream.
Points:
- Built for volume | Hundreds of small positions, many on SAFEs and convertible notes, each tracked through conversion.
- Many funds and cohorts | Every fund and cohort in one view.
- QSBS for every company | Dates for every lot, and a QSBS record for every founder.
- A small team can run it | Collection and monitoring take the chasing off your desk.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-cap.jpg
Search title: Portfolio Management for Accelerators and Venture Studios | GoodStream
Search description: GoodStream gives accelerators and venture studios one reconciled record across hundreds of portfolio companies. Techstars runs its portfolio on GoodStream.

## Acceptance criteria
1. Every page above opens in preview at its address with the exact copy, one H1, both buttons and the TrustBlock and FinalCta.
2. Chips shown where the eyebrow names Live or Beta. Screens only where listed.
3. Build passes, all routes prerender, tests pass, no sideways scroll at 390px, nothing published.
Reply with: routes built, files changed, anything you could not do, and confirmation that nothing was published.
