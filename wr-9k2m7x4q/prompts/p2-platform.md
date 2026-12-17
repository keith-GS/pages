# Lovable Prompt 2 of 5: Platform overview, How it works and the seven Portfolio record pages (approved by Keith, Thu Dec 17, 2026)

## Context
Message 2 of 5 of the site refresh. Message 1 built the new navigation, footer, shared constants (SIGNUP_URL, DEMO_URL), chips, PageHero, BrowserShot, TrustBlock and FinalCta, and the new homepage. This message builds the pages listed below with the same Midnight look. Preview only. DO NOT publish.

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

### 1. Platform overview  (/platform)
Notes: This page exists today. Replace its content with this page. After the four points add a section "What is in the platform" with two groups of link cards: "Portfolio record" with a Live chip (the seven pages in the Portfolio record nav column) and "Modules" with a Beta chip (the eight module pages). Each card shows the page name and the H1 of that page as its one line, and links to it.
Eyebrow: The platform
H1: Everything you hold in one portfolio record, with modules that do the recurring work.
Lead: GoodStream reconciles everything your fund holds into one portfolio record, a knowledge graph of your portfolio, then does the recurring work from it. Start with the record and add modules as you need them.
Points:
- The portfolio record | Every position, term and right you hold, reconciled against your fund administrator, with people checking the flagged values. Live, in every plan.
- Modules that do the work | Valuations, QSBS, tax, fund tracking, scenarios, compliance, collection and LP reporting. Each runs from the record, so nothing is entered twice.
- Every number links to its document | Click any value to see the document that settles it. Missing is shown as missing.
- Your tools, connected | Export, API, and a connection for Claude, ChatGPT or Copilot, so their answers come from checked numbers.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-perf.jpg
Search title: GoodStream Platform | Portfolio Record and Modules for Private Capital
Search description: One reconciled portfolio record for venture funds, family offices and angels, with modules for valuations, QSBS, tax, compliance and LP reporting.

### 2. How it works  (/how-it-works)
Notes: This page exists today. Keep the product film exactly where and how it is embedded today (do not change the player or its source). Replace the hero and the steps with the copy here. Show the four points as the same four joined cells used on the homepage. End the steps with the bold line: Extraction tools stop at step 1. The work starts at step 2. Ignore the "Holds the product film" note as copy; it is an instruction.
Eyebrow: How GoodStream works
H1: Reading the document is step 1 of 4.
Lead: The four steps that turn the documents your fund has on file into a portfolio record the work can run from.
Points:
- 1. Read | Every document, in every format, wherever it lives. No documents are read until you select them.
- 2. Understand | GoodStream works out which version was signed, which amendment replaced which term, and which company, round and fund each document belongs to.
- 3. Reconcile | Normalized into one record and checked against your administrator and the cap tables. People review flagged values. You see every disagreement and the document that settles it.
- 4. Run | Marks, QSBS dates, tax packets, compliance tests, LP reports and exit scenarios come from that record.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: How GoodStream Works | From Fund Documents to a Reconciled Portfolio
Search description: GoodStream reads a fund's documents, works out what is final, reconciles one portfolio record against the fund administrator, and runs the work from it.

### 3. Portfolio record  (/platform/portfolio-record)
Eyebrow: Portfolio record. Live, in every plan.  (show the word Live as a Live chip, not plain text)
H1: Your whole portfolio, reconciled.
Lead: Every position your funds hold, what you paid, what you own and on what terms, kept current as new documents arrive.
Points:
- Every position, checked | Shares, price, ownership, preferences and conversion terms for every holding, each with the document behind it.
- Drafts and duplicates handled | GoodStream works out which version was signed and sets the rest aside, so one closing does not become three positions.
- Performance from board decks and updates | Each company's numbers against plan, without asking founders to fill in a form.
- Basic and Full views | Basic is the summary partners want. Full has every metric and control for finance.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-perf.jpg, gs-cap.jpg
Search title: Portfolio Record | GoodStream
Search description: A reconciled record of every position a fund holds, with terms, ownership and performance, each number linked to the document behind it.

### 4. Reconciliation  (/platform/reconciliation)
Eyebrow: Reconciliation. Live, in every plan.  (show the word Live as a Live chip, not plain text)
H1: See where your records and your documents disagree.
Lead: GoodStream compares your portfolio record with your fund administrator's schedule of investments and the company cap tables, and shows every difference with the document that settles it.
Points:
- An independent check | GoodStream is not your administrator, so it has no reason to agree with it.
- Every difference, explained | Share counts, cost, dates, names and classes that do not match, each with the page that decides it.
- A list of what is missing | The documents that would close each open item, in one list you can send.
- Ready for audit | Walk into year end knowing the differences already, instead of finding them with your auditor.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-cap.jpg
Search title: Portfolio Reconciliation Against Your Fund Administrator | GoodStream
Search description: GoodStream reconciles a fund's portfolio against its fund administrator and cap tables and shows every difference with the document that settles it.

### 5. Governance and rights  (/platform/governance)
Eyebrow: Governance and rights. Live, in every plan.  (show the word Live as a Live chip, not plain text)
H1: Know every consent, board seat and veto you hold.
Lead: The rights in your charters, investor rights agreements and side letters, pulled into one list per company.
Points:
- Rights by company | Board seats, protective provisions, information rights, pro rata rights and transfer limits.
- What each LP is owed | Side letter and fund agreement obligations in one list, with the page behind each.
- QSBS representations on file | Which purchase agreements carry a QSBS representation.
- Asked in plain English | "Which companies need our consent to raise debt?" answered with the clause.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-gov.jpg
Search title: Governance and Investor Rights Tracking | GoodStream
Search description: Track every board seat, consent right, veto and side letter obligation across a venture portfolio, each linked to its clause.

### 6. Exit scenarios  (/platform/exit-scenarios)
Notes: This page exists today. Keep its existing product images (/product/exit-hero-table.png, /product/exit-five-prices.png), its FAQ section and its structured data. Replace the hero and the main points with the copy here, and update any older wording that conflicts with it.
Eyebrow: Exit scenarios. Live, in every plan.  (show the word Live as a Live chip, not plain text)
H1: If this company sold for X, what does each fund take home?
Lead: Exit waterfalls by share class, worked from the charter, the financing documents and the cap table, at one price or several.
Points:
- From the real terms | Preferences, participation, caps and conversion, as written in the documents.
- Every shareholder | See what each holder receives, not only your funds.
- Missing terms shown | If a term is not on file, the scenario says so instead of assuming it.
- Save, share, export | Save a scenario, copy a link, export to Excel or PDF.
Screens (BrowserShot, in /product/refresh/ unless a full path is given): gs-scen.jpg
Search title: Exit Scenario and Waterfall Modeling for Venture Funds | GoodStream
Search description: Model exit waterfalls by share class from the signed terms and see what every fund and shareholder receives at any sale price.

### 7. Ask GoodBot  (/platform/goodbot)
Eyebrow: GoodBot. Live, in every plan.  (show the word Live as a Live chip, not plain text)
H1: Ask your portfolio a question. Get the answer with the document behind it.
Lead: GoodBot answers from your own checked portfolio record, and shows the source for every answer.
Points:
- For the partner who never opens a report | "What is our ownership in Northwind after the bridge?"
- Answers you can check | Each answer links to the values and documents it used.
- Gets you started | GoodBot walks new customers from sign-up to a working portfolio.
- Says when it does not know | It answers from your record. If the record does not hold the answer, it says so.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: GoodBot | Ask Your Portfolio a Question | GoodStream
Search description: GoodBot answers questions about a fund's portfolio from its checked record and shows the source document for each answer.

### 8. Investor Network  (/platform/investor-network)
Notes: This is the new home of the existing Investor Graph page (/platform/investor-graph). Move that page here, rename "Investor Graph" to "Investor Network" everywhere in visible copy, keep its existing visuals and structured data, and put the hero and points here on top. The fourth point is two protected lines; keep both word for word. No status chip in this eyebrow.
Eyebrow: Investor Network  (show the word Live as a Live chip, not plain text)
H1: See who you have invested alongside.
Lead: Every co-investor across your portfolio, drawn from your own rounds. Nothing about a company is shared unless its founder chooses.
Points:
- Your co-investors, mapped | Who was in which round with you, across every company.
- Founders decide | A founder chooses what their investors can see, and can change it later.
- Fewer document requests | When a founder shares, the investors they chose get the same documents once.
- Rights make it legitimate. Permission makes it welcome. | We do not stop at the legal floor, because transparency only works if everyone trusts how it happens.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: Investor Network | GoodStream
Search description: See the co-investors across a venture portfolio. Founders choose what is shared with their investors.

### 9. Your own AI, on our record  (/platform/connect-your-ai)
Eyebrow: Export, API and AI connection  (show the word Live as a Live chip, not plain text)
H1: Connect Claude, ChatGPT or Copilot to your portfolio record.
Lead: Their answers then come from reconciled numbers instead of a folder of PDFs.
Points:
- What it reads | Your assistant reads the reconciled positions in your record.
- Your permissions | It sees what the signed-in person is allowed to see.
- Export and API | Take any view out to Excel, your data warehouse or your own tools.
- No training on your data | LLMs will never train on your data.
Screens: none. Do not invent a screenshot or an illustration of the product.
Search title: Connect Claude or ChatGPT to Your Portfolio Record | GoodStream
Search description: Connect an AI assistant to a reconciled portfolio record through GoodStream's export, API and MCP connection.

## Acceptance criteria
1. Every page above opens in preview at its address with the exact copy, one H1, both buttons and the TrustBlock and FinalCta.
2. Chips shown where the eyebrow names Live or Beta. Screens only where listed.
3. Build passes, all routes prerender, tests pass, no sideways scroll at 390px, nothing published.
Reply with: routes built, files changed, anything you could not do, and confirmation that nothing was published.
