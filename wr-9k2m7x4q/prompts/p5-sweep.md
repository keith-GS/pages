# Lovable Prompt 5 of 5: Pricing, Trust and Company wording, redirects, and a whole-site sweep (approved by Keith, Thu Dec 17, 2026)

## Context
Last message of the site refresh. Messages 1 to 4 built the new navigation, homepage, Platform, Module and Solutions pages in the Midnight look. This message brings the remaining pages into line, retires the old addresses and sweeps the whole site for leftovers. Preview only. DO NOT publish.

## Constraints
1. DO NOT publish. Follow AGENTS.md and existing patterns. Build and tests must pass.
2. Exact copy. No em dashes or en dashes. American spelling. Never "compliant", "certified" or "Type II". No new claims, numbers, customer names, logos or testimonials.
3. Do not change Insights article bodies, /fineprint, /film, /demo, /privacy, /terms, /company/careers or /company/contact, other than the shared header and footer they already get.

## 1. Pricing (/pricing)
Do NOT change any plan name, price, limit or inclusion. Changes only:
- Hero in the PageHero style. Eyebrow: Pricing. H1: Priced by the size of your portfolio. Lead: Every plan includes the portfolio record, the review team and exit scenarios, with no setup or implementation fees.
- Each plan card and the bottom band get both buttons: Sign up now (SIGNUP_URL) and Schedule demo (DEMO_URL). The Partner (custom) card keeps Schedule demo only.
- Where the page says "knowledge graph" as the name of what the customer gets, say "portfolio record".
- Add one row or note under the plans: "Beta modules (Valuations, QSBS, Tax, Fund Intelligence, Scenarios, Compliance, Collection, LP reporting) are open to customers on request." Link the word "modules" to /platform. Show no module prices.
- Keep the existing pricing FAQ and structured data. Add the TrustBlock above the FinalCta.
- Title: GoodStream Pricing | Plans from $100 a Month. Description: GoodStream plans for angels and venture funds, priced by portfolio size, with no setup or implementation fees.

## 2. Trust (/trust and its sub-pages)
Keep all existing content, links (trust.goodstream.com, subprocessors) and structured data. Changes only:
- Hero in the PageHero style. Eyebrow: Trust. H1: How GoodStream checks your numbers and protects your documents. Lead: How values are checked, who can see your documents, and who examines us.
- Directly under the hero, the TrustBlock grid (without its own H2 repeated twice on the page).
- Check every sentence on these pages against these approved lines and fix any that differ: "SOC 2 Type 2 examination completed (Security criteria), unqualified opinion. Report under NDA." / "TLS 1.2 or higher in transit, AES-256 at rest." / "LLMs will never train on your data." / ISO 27001, GDPR and CCPA only ever as "working toward". Subprocessors only as a link, never a count.
- Title: Trust and Security | GoodStream. Description: How GoodStream checks portfolio data and protects documents: SOC 2 Type 2 examination (Security criteria), encryption, and no model training on customer data.

## 3. Company (/company/our-story and /company/about)
Keep the existing story, team and investor content. Changes only on /company/our-story:
- Hero in the PageHero style. Eyebrow: Company. H1: Built by people who lived the back office. Lead: Keith Smith spent nine years building and running a private credit company and dealt with this back office every quarter. GoodStream is the system he wanted then.
- Both buttons in the closing band.
On both pages: where GoodStream is described in one line, use "the automated operating system for private capital". GoodStream was founded in 2025.

## 4. Redirects (same method the project already uses for /vc-portfolio-management, with noindex stubs and prerender entries updated)
- /platform/audit-ready-valuations to /platform/valuations
- /platform/data-intelligence to /platform/portfolio-record
- /platform/portfolio-analytics to /platform/portfolio-record
- /platform/reporting to /platform/lp-reporting
- /platform/investor-graph to /platform/investor-network
- /solutions/vc-operations to /solutions/venture-funds
- /solutions/by-role to /solutions/venture-funds
- Existing short addresses that pointed at any of the old pages (for example /vc-portfolio-management) now point at the new page directly, with no chain of two redirects.
Remove the old pages from the sitemap, allowed-routes and llms.txt and add the new ones. Update every internal link on the site, including links inside Insights articles, the footer, FAQ answers and structured data, so none points at an old address.

## 5. Whole-site sweep
Search every page, component, meta tag, JSON-LD block, llms.txt, llms-full.txt, RSS description and test for the items below and fix them. Do not edit the body text of Insights articles except for internal links.
- The old headline "The knowledge graph for private capital" as a headline or page title. The headline is now "The automated operating system for private capital." A sentence that describes the portfolio record as "a knowledge graph of your portfolio" is fine.
- Old menu and product names in visible copy outside articles: "Data Intelligence", "Portfolio Analytics", "Investor Graph", "Audit-ready Valuations" as a product name (the module is "Valuations"), "For VC funds", "By role".
- Any button that says only "Schedule demo" on a marketing page without "Sign up now" beside it (except the Partner plan card and the /demo page itself).
- Any claim that customers email documents in, or that GoodStream has an inbox that collects documents for them. Say "connect your files" or "sync a folder" instead. The name "K-1 inbox" stays.
- Any em dash or en dash in page copy outside articles.
- Any mailto used as a button.
- Any page whose hero is not in the Midnight PageHero style: bring /company/about, /insights (index only) and any remaining marketing page into the same header, hero and closing band.

## Acceptance criteria
1. The seven redirects work in preview and land on the right page in one hop.
2. No internal link, sitemap entry or llms.txt line points at an old address.
3. Pricing shows the same four plans and prices as before, with both buttons.
4. Site-wide search for "The knowledge graph for private capital" returns no headline or title use.
5. Build passes, all routes prerender, tests pass, no sideways scroll at 390px on any page, nothing published.
Reply with: the full list of routes on the site after this change, the redirects, files changed, each sweep item with what was found and fixed, anything you could not do, and confirmation that nothing was published.
