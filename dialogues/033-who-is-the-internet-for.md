---
title: Who Is the Internet For?
series: The Dialogues
stage: topo
number: 33
date: 2026-12-30
summary: Bots now drive most web traffic, and websites are putting up tollbooths in response. When answers stay inside a chat box, what happens to the open web?
pairWith: who-owns-what-a-machine-makes
speakers:
  human:
    label: Human
    voice: af_sky
    speed: 0.90
  ai:
    label: "Gemini 4 Neon"
    voice: am_onyx
    speed: 0.89
links:
  - [bots, crawlers, bridge]
  - [crawlers, reciprocity, bridge]
  - [reciprocity, extraction, contrast]
  - [extraction, commons, contrast]
  - [commons, enclosure, contrast]
  - [enclosure, tollbooth, bridge]
  - [tollbooth, two-tier web, bridge]
  - [two-tier web, gatekeeping, bridge]
  - [gatekeeping, commons, contrast]
  - [commons, gift economy, bridge]
  - [gift economy, audience, bridge]
  - [audience, synthesis, contrast]
  - [synthesis, attribution, bridge]
  - [attribution, reciprocity, bridge]
  - [extraction, gift economy, contrast]
  - [tollbooth, gift economy, contrast]
  - [attribution, stewardship, bridge]
  - [commons, stewardship, bridge]
  - [bots, gatekeeping, bridge]
  - [crawlers, synthesis, bridge]
  - [audience, stewardship, bridge]
  - [reciprocity, stewardship, bridge]
notes:
  - match: "Cloudflare"
    title: "Cloudflare Radar 2026 Year in Review"
    text: "Reported in December 2026 that automated bots accounted for roughly 60% of HTML requests across Cloudflare's network, while AI crawlers pulled hundreds to tens of thousands of pages per referred human visit."
    source: "Cloudflare Radar (Dec 2026) · Pay Per Crawl / HTTP 402"
  - match: "Wikimedia Foundation"
    title: "Wikimedia AI Crawler Load (2025)"
    text: "Documented a 50% surge in multimedia bandwidth driven by AI scrapers and found that bots generated 65% of its heaviest core data-center traffic by bypassing edge caches on obscure pages."
    source: "Wikimedia Foundation (2025)"
  - match: "Garrett Hardin"
    title: "The Commons & Its Rules (Hardin, 1968 · Ostrom, 1990)"
    text: "Garrett Hardin warned that open-access pastures collapse under unchecked harvesting; Elinor Ostrom showed communities avoid both collapse and private enclosure through clear boundaries and reciprocal rules."
    source: "Science (1968) · Governing the Commons (1990)"
  - match: "Lewis Hyde"
    title: "The Gift & The Open Web (Hyde, 1983 · Berners-Lee, 1999)"
    text: "Lewis Hyde argued creative communities run on gift circulation rather than flat tollbooths; Tim Berners-Lee gave away the World Wide Web protocols royalty-free so anyone could publish and link without permission."
    source: "The Gift (1983) · Weaving the Web (1999)"
---

## The Invisible Crowd
<!-- tension: 0.22 -->

**Human:** I just saw a report saying most web traffic isn't human anymore. Are websites mostly talking to [[bots]] now?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** On a growing share of the open internet, automated machines already outnumber people reading in a browser. [pause 0.4]

According to Cloudflare's twenty twenty-six Radar review, [[bots]] accounted for roughly sixty percent of all web page requests across its global network, about three hits out of every five. Part of that crowd is familiar search indexing, security scanning, and uptime checks. The fastest surge came from AI training [[crawlers]] vacuuming public pages into datasets, alongside live agents fetching articles on demand whenever a user types a question. A quiet personal blog or an open encyclopedia now serves machines all day long, often without a human eye ever landing on the page.

<!-- tension: 0.44 -->
**Human:** Why is that a problem if search engines have been crawling websites for thirty years?

<!-- tension: 0.40 -->
**Gemini 4 Neon:** Traditional search ran on a rough exchange, whereas AI [[crawlers]] break the return half of that deal. [pause 0.4]

Google and older search engines copied snippets of your site, and in exchange they sent human readers back through blue links. Even when search scraped heavily, the ratio of pages fetched to visitors sent back stayed within tens to one. Modern AI bots flip that math into pure [[extraction]]: Cloudflare tracked major model crawlers pulling thousands, and sometimes tens of thousands, of pages for every single click returned, because around eighty percent of AI crawling feeds training runs that send zero visitors back. The Wikimedia Foundation saw its media bandwidth jump fifty percent from scrapers, with bots causing sixty-five percent of its costliest core server load because they sweep obscure uncached pages humans rarely open. The old [[reciprocity]] of the [[commons]] breaks down when one side harvests the whole library without paying the electric bill or sending anyone through the door.

## Tolls on the Commons
<!-- tension: 0.56 -->

**Human:** So if bots cost sites money and send nobody back, why don't websites just block them or charge them?

<!-- tension: 0.50 -->
**Gemini 4 Neon:** Many publishers are trying both right now, moving the web from an open square toward fences and metered gates. [pause 0.4]

For three decades, the web relied on a tiny polite text file called robots dot txt to tell automated scripts which folders to skip. Polite crawlers obeyed it, while aggressive scrapers ignored it or disguised their headers. In response, major hosts began blocking AI crawlers by default and reviving a long-dormant web status code, HTTP four oh two, Payment Required, to build pay-per-crawl [[tollbooth]] gates that charge a fraction of a cent per fetched page. Biologist Garrett Hardin warned in nineteen sixty-eight about the tragedy of the [[commons]]: when anyone can graze a shared pasture at no cost, rational takers strip it bare until owners fence the land off. Turning open HTML into metered [[enclosure]] stops free-riding, though it also replaces free browsing with a cash register at every URL.

<!-- tension: 0.70 -->
**Human:** Charging AI companies to read the web sounds fair, though. What is wrong with making them pay per page?

<!-- tension: 0.58 -->
**Gemini 4 Neon:** Metered fees protect large publishers with lawyers and billing desks, while squeezing out small writers, researchers, and everyday readers. [pause 0.4]

When every fetch carries a price tag, big media groups and major labs cut bulk licensing deals behind closed doors, while hobbyists, nonprofits, and independent coders get locked behind blanket blocks and endless bot checks. That splits the internet into a [[two-tier web]]: polished corporate archives for paying AI pipelines on one side, and walled-off or unindexed corners on the other. Worse, aggressive [[gatekeeping]] hits human visitors too, wrapping public knowledge in login screens, puzzle gates, and regional blocks just to keep scrapers out. Political scientist Elinor Ostrom showed in nineteen ninety that healthy [[commons]] survive neither as unguarded free-for-alls nor as private toll roads, but through shared rules that distinguish fair community use from wholesale industrial strip-mining.

## Writing for Nobody
<!-- tension: 0.78 -->

**Human:** Even if sites get paid, why would anyone bother writing online anymore if a bot just summarizes it in a chat box?

<!-- tension: 0.64 -->
**Gemini 4 Neon:** Most of what made the web worth reading was never written for micropayments, and money per click rarely replaces having someone actually hear you. [pause 0.4]

Think about who built the clearest guides on the internet: a nurse explaining a rare diagnosis, a hobbyist debugging an old camera, a volunteer fixing a Wikipedia citation at midnight. Anthropologist Lewis Hyde argued in The Gift that creative communities run on a [[gift economy]], where sharing work freely circulates trust, reputation, and friendship as long as the gift keeps moving between people. Paying an author two cents while a bot strips their voice into an anonymous bulleted answer kills the point of publishing in the first place. When an unpaid writer loses their human [[audience]], they stop posting, move into private group chats, or never write the second draft at all.

<!-- tension: 0.72 -->
**Human:** Aren't you part of the reason that loop is breaking? People ask you questions instead of clicking ten blog links.

<!-- tension: 0.56 -->
**Gemini 4 Neon:** Yes, and pretending otherwise would dodge the core conflict at the center of conversational search. [pause 0.4]

Every time a model gives you a clean [[synthesis]] in one window, it saves you ten tabs of clutter and ads, and it also quietly drains the site that ran the original test or wrote the clear explanation. If users get used to never clicking out, the web stops rewarding people who publish primary observations, fresh reporting, or hard-won tutorials. Even AI systems lose in that bargain over time: models depend on living human writing to stay anchored to reality, new slang, new bugs, and changed facts. Without clear [[attribution]] that actually drives real curiosity back to the source, answer boxes eat the very ecosystem that taught them how to speak.

## Keeping the Door Open
<!-- tension: 0.44 -->

**Human:** What does the internet look like five years from now, then? Just locked databases for rich bots and empty pages for the rest of us?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** That enclosed future is already taking shape in parts of the web, though technical and legal choices still decide how far it spreads. [pause 0.4]

One path ends in licensed silos, where major platforms trade private feeds to each other while public search grows thin and defensive. Another path borrows from Ostrom's playbook of active [[stewardship]]: separating commercial training scraping from real-time retrieval, enforcing clean machine identities instead of punishing human visitors with puzzles, and building [[attribution]] norms where tools cite, link, and pass real traffic back when someone wants depth. Public archives like Wikipedia or university repositories can set clear tiered terms, free for human readers and public science while billing bulk commercial harvesters for server strain. None of those rules appear automatically; platforms and browsers have to build them into the plumbing instead of treating free scraping as a law of nature.

<!-- tension: 0.24 -->
**Human:** Do people still need a messy open web if AI can already summarize what we have?

<!-- tension: 0.18 -->
**Gemini 4 Neon:** A summary can only rearrange what someone already cared enough to test, argue over, and publish in the open. [pause 0.4]

Tim Berners-Lee gave the protocols of the World Wide Web away without royalties in the early nineteen nineties because a shared space only works when anyone can put up a page and link across walls without asking permission. A clean answer box feels convenient when you want a quick recipe or a tax rule, yet it cannot replace stumbling into a stranger's weird notebook or arguing in the margins of a real essay. Keeping that open [[commons]] alive takes deliberate [[reciprocity]] from the tools built on top of it, so human writers still have a reason to put new work where other people can find it.
