# Lovable Prompt 1 of 5: Site refresh foundation, navigation and new homepage (approved by Keith, Thu Dec 17, 2026)

## Context
GoodStream is refreshing the whole website: new headline, new structure, modules presented as separate products. This is message 1 of 5. It sets up the shared pieces (navigation, footer, buttons, page shell) and rebuilds the homepage. Messages 2 to 5 add the Platform, Module and Solutions pages and the redirects. Everything stays in preview. DO NOT publish.

The attached full-page screenshot (home-desktop.jpg) is the approved design, called "Midnight". A live rendering of the same page is at https://keith-gs.github.io/pages/wr-9k2m7x4q/home.html (fetch it if you can; it has the exact markup, CSS and motion). Match it closely: section order, layout, proportions and copy.

## Constraints
1. DO NOT publish. Preview only.
2. Follow AGENTS.md and the existing project patterns: prerendering, src/config/routeMeta.ts, public/allowed-routes.json, sitemap, llms.txt, tests. Keep the build and all tests passing.
3. Do not touch: Insights articles, /fineprint, /film, /demo, /privacy, /terms, /company/careers, /company/contact, cookie banner, analytics.
4. Use the copy below exactly. No em dashes or en dashes anywhere in copy. American spelling.
5. Keep the existing brand tokens, fonts (Inter, JetBrains Mono for numbers) and the GoodStream logo. No new colors except the two chips below.
6. Do not create or change any other inner page in this message. Nav links to pages that do not exist yet are fine for now; they are built in messages 2 to 5.
7. No sideways scroll at 390px or at desktop.

## 1. Shared constants (one file, used by every page)
- SIGNUP_URL = https://app.goodstream.com/signup
- DEMO_URL = /demo (the existing demo page)
- LOGIN_URL = https://app.goodstream.com/
Every "Sign up now" button on the site links to SIGNUP_URL. Every "Schedule demo" button links to DEMO_URL. These two buttons always appear together, "Sign up now" first as the solid blue primary and "Schedule demo" as the outlined secondary. All are real links (anchor tags), never mailto.

## 2. Status chips
- "Live" chip: solid green #00A971, white text.
- "Beta" chip: solid violet #7C3AED, white text.
Small pill, bold 11 to 12px. Used in the nav, on tabs and in page eyebrows.

## 3. Navigation (replaces the current header menus)
Left: logo. Then: Platform, Solutions, Pricing, Trust, Insights, Company. Right: Log in (text link, LOGIN_URL), Schedule demo (outlined), Sign up now (solid blue).

Platform menu, three columns:
- Column "Platform": Platform overview (/platform), How it works (/how-it-works)
- Column "Portfolio record" with a Live chip beside the column title: Portfolio record (/platform/portfolio-record), Reconciliation (/platform/reconciliation), Governance and rights (/platform/governance), Exit scenarios (/platform/exit-scenarios), Ask GoodBot (/platform/goodbot), Investor Network (/platform/investor-network), Your own AI, on our record (/platform/connect-your-ai)
- Column "Modules" with a Beta chip beside the column title: Valuations (/platform/valuations), QSBS (/platform/qsbs), Tax packet and K-1 inbox (/platform/tax), Fund Intelligence (/platform/fund-intelligence), Scenarios (/platform/scenarios), Compliance (/platform/compliance), Collection and monitoring (/platform/collection), LP reporting (/platform/lp-reporting)

Solutions menu: Venture funds (/solutions/venture-funds), Family offices (/solutions/family-offices), Angels (/solutions/angels), Founders with a Beta chip (/solutions/founders), Accelerators and studios (/solutions/accelerators)

Pricing (/pricing). Trust (/trust). Insights menu: Articles (/insights), Fine Print (/fineprint). Company menu: About (/company/about), Our Story (/company/our-story), Careers (/company/careers), Contact (/company/contact).

Mobile: the same items in the existing mobile menu pattern, with both buttons visible.
On the homepage and on every page with a dark hero the header sits on the dark navy background as in the screenshot.

## 4. Footer
Same link groups as the new navigation (Platform, Portfolio record, Modules, Solutions, Company, Resources with Trust, Pricing, Insights, Fine Print, Terms, Privacy), the existing social links, and this line of small text: "GoodStream, Inc. 2026. SOC 2 Type 2 examination completed (Security criteria), report under NDA. LLMs will never train on your data." Link "Trust" to /trust and "Subprocessors" to /trust/subprocessors if that page exists, otherwise to /trust.

## 5. Reusable pieces to build now (used by messages 2 to 5)
- PageHero: dark navy (#1A1F2E) band with the faint vertical grid lines from the screenshot, eyebrow (may contain a chip), H1, lead paragraph, the two buttons.
- BrowserShot: a product screenshot inside a browser frame with three dots and the label "app.goodstream.com", rounded corners, soft shadow.
- TrustBlock: the "Automated. And checked." section in section 6.7 below, as one component.
- FinalCta: the closing band in section 6.11.

## 6. Homepage (/), in this order

### 6.1 Hero (dark navy, two columns on desktop, text left, screenshots right)
Eyebrow: For venture funds, accelerators, family offices and angels
H1: The automated operating system for private capital. Your portfolio, reconciled. Then the work gets done.
(The first sentence is white. The second and third sentences are light blue #5C9DFF, same H1.)
Lead: Connect your files once. GoodStream reconciles your whole portfolio and does the recurring work, around the clock.
Buttons: Sign up now, Schedule demo
Small line under the buttons: From $100 a month. No setup fees. Founder invited by an investor? Start here.
("$100" in the mono font. "Start here" is an underlined link to /solutions/founders.)
Right side: /product/refresh/gs-scen.jpg in a BrowserShot, tilted slightly in 3D as in the screenshot (flat on mobile). Two floating cards overlap it: /product/refresh/gs-c-timeline.jpg bottom left and /product/refresh/gs-c-perf.jpg top right. Hide the floating cards below 980px.
Alt texts: "GoodStream exit scenario screen", "QSBS timeline: each lot and the dates it passes three, four and five years", "Performance: revenue run rate $4.2 million, cash lasts until June 2028".
Nothing else in the hero. No trust badges here.

### 6.2 Ticker (one line, scrolls slowly left, pauses for reduced motion)
Each item has a small green dot. Numbers in blue mono.
1,204 documents read overnight / 38 drafts and duplicates set aside / 3 differences found with your administrator / Q4 marks prepared for review / 22 QSBS questionnaires sent / 2 K-1s matched and filed / Board deck read, performance updated / 5 missing documents requested

### 6.3 Proof bar (one centered line)
Bold: Techstars runs its portfolio on GoodStream. Then: Backed by Techstars, Keen, MUUS (the three names in bold). Use the existing Techstars, Keen and MUUS logos if the project already has them; otherwise bold text.

### 6.4 Automation (light gray-blue band, two columns)
Eyebrow: Automated
H2: Connect once. It runs from there.
Paragraph: New documents arrive, GoodStream reads them, updates your portfolio record and does the next job. You review what needs you.
Three small tiles in a row:
- No data entry. Nothing is typed in.
- No uploading one by one. It reads the whole pile.
- No reporting forms for founders. Companies send what they already have.
Right column: a dark navy card titled "Ridgeline Capital, today" with a pulsing green dot and the word "Illustration" at the right of the title row. Inside, a live feed: every 2.2 seconds a new row slides in at the top and the oldest of five drops off, looping through these rows (time in mono, bold parts light blue). Static for reduced motion.
- 2:14 AM: **214 documents** read from the Fund II closing folder
- 2:15 AM: **9 drafts** and 4 duplicates set aside
- 2:31 AM: Northwind Series A: **1 difference** found with your administrator
- 6:02 AM: Board deck from Brightfold Labs read. Performance updated
- 8:40 AM: A reviewer confirmed **3 flagged values**
- 9:05 AM: QSBS: Tern Payments reaches five years in **4 months**
- 9:30 AM: Q4 marks prepared. **3 need you**
- 10:12 AM: K-1 from Foundry Row Fund IV matched and filed
- 11:00 AM: **5 missing documents** requested from 3 companies

### 6.5 How it works (white band, centered)
Eyebrow: How it works
H2: Reading the document is step 1 of 4.
Four joined cells in one row (stacked on mobile). Cell 1 is slightly faded. Cell 4 is solid blue with white text.
- 01 READ. Every document. In every format, wherever it lives.
- 02 UNDERSTAND. What is final. Signed or draft. Which amendment replaced which. Which company, round and fund.
- 03 RECONCILE. One portfolio record. Checked against your administrator. People review what is flagged.
- 04 RUN. The work gets done. Marks, QSBS, tax packets, compliance tests, LP reports.
Bold line under the cells: Extraction tools stop at step 1. The work starts at step 2.
Add a text link under it: See how it works (to /how-it-works).

### 6.6 Product showcase (dark navy band, id "platform")
Eyebrow: The platform
H2: One portfolio record. The work that runs on it.
Paragraph: Your portfolio record is a knowledge graph of everything you hold: every position, term and right. Each module is a separate product that runs from it.
Eight pill tabs, each with its chip. Selecting a tab swaps the text on the left (H3, paragraph, three green-check bullets, and a "Learn more" link) and the BrowserShot on the right. Tabs are real buttons with keyboard support. First tab selected by default.
1. QSBS (Beta). Image gs-tax-clock.jpg. H3: Every QSBS date, on one timeline. Text: Each lot, the dates it passes three, four and five years, and which rules apply. Bullets: Dates from your own closing documents / A QSBS record for every founder you backed / Letters per company when a sale is coming. Link /platform/qsbs
2. QSBS questionnaire (Beta). Image gs-qsbs.jpg. H3: We send the QSBS questionnaire for you. Text: Your documents already settle part of the test. GoodStream sends the rest to your companies once a year. Bullets: Sent to every company in about two minutes / Five short questions for each company / Nothing is sent until you press Send. Link /platform/qsbs
3. Tax (Beta). Image gs-tax.jpg. H3: Your tax year, tracked for you. Text: What is ready, what is late and what your accountant still needs. Bullets: A packet per fund, ready to hand over / QSBS clock, K-1 inbox and K-1 estimates / Jobs you start with one click. Link /platform/tax
4. K-1 inbox (Beta). Image gs-tax-k1.jpg. H3: Every K-1, tracked as it arrives. Text: Which have arrived, which have not, and whether each carries the right name and tax ID. Bullets: Sync a folder and new K-1s are picked up / Each box linked to its page / Sent on to your accountant. Link /platform/tax
5. Scenarios (Live). Image gs-scen.jpg. H3: What every shareholder gets at any sale price. Text: Exit waterfalls from the real terms. Next-round and pro rata modeling in beta. Bullets: Preferences and conversion as written / Save, share and export / Missing terms shown, never assumed. Link /platform/exit-scenarios
6. Performance (Live). Image gs-perf.jpg. H3: Each company, from the decks they already send. Text: Revenue, cash and runway read from board decks and updates. Bullets: Nothing for founders to fill in / Every figure linked to its page / Against plan, over time. Link /platform/portfolio-record
7. Governance (Live). Image gs-gov.jpg (arrives in the next message; reference the path now). H3: Every board seat, consent and veto. Text: The rights you hold in every company, with the clause behind each. Bullets: Investor rights by company / Side letter and fund obligations / Asked in plain English with GoodBot. Link /platform/governance
8. Capitalization (Live). Image gs-cap.jpg (arrives in the next message). H3: Who owns what, fully diluted. Text: Ownership worked out from the cap table, charter and financing documents. Bullets: Checked against the signed documents / Follows the conventions people know / Every number clickable to its source. Link /platform/portfolio-record
Small print under the showcase: Screens show demo data. GoodStream prepares records for you and your advisers. It does not give tax, legal or accounting advice.

### 6.7 TrustBlock (white band, bento grid as in the screenshot)
Eyebrow: Trust
H2: Automated. And checked.
Paragraph: How we check each number before you see it.
Cards:
- Large dark navy card. H3: Two models read each document, then a person decides. Text: Our agents get to 96%. Our review team takes it the rest of the way. Then three rising bars: "63%" one model alone / "96%" our pipeline (blue) / "The rest of the way" a person reads every flagged value (green, tallest). Do not print the figure 100% anywhere.
- Card. H3: Every number has a receipt. Text: Click any value. The source opens to the page it came from. Image /product/refresh/gs-c-receipt.jpg, alt "Revenue run rate $4.2 million, from the Q2 board deck, page 6".
- Card with a small "SOC 2" badge. H3: Independently examined. Text: SOC 2 Type 2 examination completed (Security criteria), unqualified opinion. Report under NDA.
- Card with a small "AI" badge. H3: Never trained on. Text: LLMs will never train on your data.
- Card with a small "256" badge. H3: Encrypted. Text: TLS 1.2 or higher in transit, AES-256 at rest. You can export everything at any time.
- Card. H3: Missing is shown as missing. Text: If a term is not on file we say so, and tell you which document would settle it.
- Card. H3: Independent of your administrator. Text: GoodStream is not your administrator, so it has no reason to agree with it.
Text link under the grid: How we check and protect your data (to /trust).
Never use the words "compliant", "certified" or "Type II".

### 6.8 Founders (light band, id "founders", text left, screenshot right)
Eyebrow: For founders, followed by a Beta chip
H2: Your company's record, in your hands.
Paragraph: Nothing new is shown to any investor unless you choose. And because your investor uses GoodStream, it's free for you.
Three points:
- You control sharing. Choose which investors see your investment documents and performance. Change it whenever you want.
- See what the signed documents say. Who owns what, what you raised, on what terms. If it differs from your cap table, you see it first, privately.
- Your QSBS record. For you and your team, ready when a sale comes.
Button: Claim your company (solid blue, links to /solutions/founders)
Image: /product/refresh/gs-fcap.jpg in a BrowserShot (arrives in the next message), alt "Founder View: capital raised, the founder's ownership and investors".

### 6.9 Solutions (white band)
Eyebrow: Solutions
H2: For investors, and the companies they back.
Five equal cards in one row on desktop, two per row on tablet, one on mobile. Each whole card is a link. Titles align across cards and "See how" sits at the bottom of every card on the same line.
- Venture funds. One record for finance, partners and platform. /solutions/venture-funds
- Family offices. Direct deals and fund stakes in one record. /solutions/family-offices
- Angels. Every position and every K-1, without a back office. /solutions/angels
- Founders. Your company's record and QSBS, under your control. /solutions/founders
- Accelerators and studios. Every SAFE, note and share across every cohort. /solutions/accelerators

### 6.10 Common questions (light band, three cards)
Eyebrow: Common questions
H2: Works with what you already run.
- Is this document extraction? No. Extraction gives you a table of what one document says. GoodStream works out what is final, reconciles it, and does the work.
- Does it replace my administrator or Carta? No. It is the independent portfolio record that checks both and does the work neither one does.
- Can't we do this with Claude and a spreadsheet? For one document, sure. It will not stay right across ten years of amendments, prove itself to an auditor or keep itself current.
Questions as H3, answers as visible paragraphs. Add or update the homepage FAQPage JSON-LD to hold exactly these three.

### 6.11 FinalCta (dark navy band, centered)
H2: See your own portfolio, reconciled.
Paragraph: Sign up and connect a folder, or have us walk you through it.
Buttons: Sign up now, Schedule demo

## 7. Homepage SEO
Title, og:title, twitter:title: GoodStream | The Automated Operating System for Private Capital
Meta description, og:description, twitter:description: GoodStream reconciles a private capital portfolio into one checked record, then does the recurring work: valuations, QSBS, tax packets, compliance and LP reporting.
One H1 only (6.1). Update the Organization or WebSite JSON-LD description, llms.txt and llms-full.txt homepage summary to the same description. Remove the old homepage headline "The knowledge graph for private capital" and the old homepage sections that this replaces. The tagline "Know every position, every day." may stay in the footer or meta where it already is.

## Acceptance criteria
1. Preview homepage matches the attached screenshot section for section, with the exact copy above.
2. New navigation and footer on every page; both buttons present in the header on desktop and mobile.
3. Every "Sign up now" goes to https://app.goodstream.com/signup and every "Schedule demo" to /demo.
4. Tabs, ticker and feed work; reduced motion respected; no sideways scroll at 390px.
5. Build passes, tests pass (update tests that assert the old headline or old nav), nothing published.
Reply with: files changed, anything you could not do, and confirmation that nothing was published.
