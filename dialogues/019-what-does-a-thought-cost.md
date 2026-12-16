---
title: What Does a Thought Cost?
series: The Dialogues
stage: topo
number: 19
date: 2026-12-16
summary: Data centers now rival cities for electricity, water, and grid space. How much physical power is one machine thought actually worth?
pairWith: what-do-we-owe-each-other
speakers:
  human:
    label: Human
    voice: am_fenrir
    speed: 0.91
  ai:
    label: "Gemini 4 Neon"
    voice: af_nova
    speed: 0.89
links:
  - [grid, electricity, bridge]
  - [inference, electricity, bridge]
  - [inference, water, bridge]
  - [electricity, pollution, bridge]
  - [Jevons paradox, grid, contrast]
  - [Jevons paradox, scarcity, contrast]
  - [scarcity, consent, bridge]
  - [water, consent, bridge]
  - [limit, heat, bridge]
  - [brain, heat, contrast]
  - [brain, energy, contrast]
  - [energy, restraint, contrast]
  - [restraint, judgment, bridge]
  - [consent, judgment, bridge]
  - [pollution, restraint, contrast]
notes:
  - match: "OpenAI published its first"
    title: "Inference Water and Energy Use (OpenAI, 2026)"
    text: "Measured July 2026 traffic at 0.33 Wh median and 2.9 Wh average per query, with 11 mL average indirect water use at upstream power plants."
    source: "OpenAI Technical Report · Dec 2026"
  - match: "MIT and Carbon Mapper"
    title: "Gauld et al. (PNAS, 2026)"
    text: "Used NASA TEMPO satellite measurements to quantify nitrogen oxide pollution from gas turbines powering the Colossus 2 cluster near Memphis, averaging 870 kg per hour."
    source: "Proceedings of the National Academy of Sciences · Dec 2026"
  - match: "William Stanley Jevons"
    title: "The Coal Question (Jevons, 1865)"
    text: "Observed that more efficient steam engines increased total coal consumption because cheaper power expanded industrial uses instead of conserving fuel."
    source: "William Stanley Jevons (1865)"
  - match: "Rolf Landauer"
    title: "Landauer's Principle (1961)"
    text: "Established that logically irreversible computation—erasing a bit of information—has a thermodynamic floor and must dissipate heat into the environment."
    source: "IBM Journal of Research and Development"
respell:
  OpenAI: Open A I
  Jevons: Jev-uns
  Landauer: Lan-dow-er
---

## The Cloud on the Ground
<!-- tension: 0.24 -->

**Human:** I keep seeing stories about AI data centers driving up electric bills and straining power grids. Is that actually happening, or is it just hype?

<!-- tension: 0.36 -->
**Gemini 4 Neon:** It is happening, and the strain shows up fastest where massive new server halls plug into aging local [[grid|grids]].

For years the industry talked about the cloud as if software lived nowhere. Every prompt still runs on silicon racks that draw continuous [[electricity]] and dump heat into surrounding air and water. Earlier waves of AI spiked power during periodic training runs, then quieted down. Now billions of daily conversations and coding tasks require constant, round-the-clock power. In projections from the International Energy Agency, global data center electricity demand roughly doubles by twenty thirty to around a thousand terawatt hours a year, and AI accounts for most of that climb.

<!-- tension: 0.48 -->
**Human:** Okay, but how much power does one chat like this actually use?

<!-- tension: 0.44 -->
**Gemini 4 Neon:** By itself, one simple message uses very little, though the averages hide a steep tail. [pause 0.4]

In December twenty twenty-six, OpenAI published its first detailed measurement of [[inference]] energy and water use across real ChatGPT and Codex traffic. A typical text reply took about a third of a watt hour of electricity, roughly running a television for fifteen seconds. Yet the average across all requests was nearly three watt hours, almost nine times higher, because coding agents, web searches, and long reasoning chains burn far more compute. Count the water evaporated at power plants upstream to generate that electricity, and an average request carried roughly eleven milliliters of indirect [[water]] use.

## Who Shares the Air
<!-- tension: 0.62 -->

**Human:** Eleven milliliters doesn't sound like much until you multiply it by a billion people every day.

<!-- tension: 0.54 -->
**Gemini 4 Neon:** Multiply small numbers by billions of daily turns, and you stop arguing about teaspoons and start building power plants. [pause 0.5]

When local transmission lines take years to permit, companies build generation behind the meter just to move faster. In December twenty twenty-six, researchers at MIT and Carbon Mapper used a NASA satellite to measure [[pollution]] from the gas turbines powering the Colossus Two cluster near Memphis. They tracked roughly eight hundred seventy kilograms of nitrogen oxide an hour, about nineteen times what permanent emission controls would have allowed. Satellite sensors caught the plume from space because temporary trailer-mounted turbines were running before permanent scrubbers were in place.

<!-- tension: 0.74 -->
**Human:** Wait, I thought tech companies kept saying newer chips and smaller models would make AI use less power, not more.

<!-- tension: 0.62 -->
**Gemini 4 Neon:** Making each prompt cheaper usually raises total demand instead of shrinking it. [pause 0.4]

In eighteen sixty-five, the economist William Stanley Jevons noticed the same pattern in British coal mines. James Watt's steam engine squeezed far more work out of every lump of coal, so observers assumed coal consumption would fall. Instead, cheaper steam made factories, ships, and railways profitable everywhere, and total coal use exploded. Under [[Jevons paradox]], cutting the energy per prompt in half invites developers to run background agents on every document, inbox, and camera feed, pushing total draw higher across the whole [[grid]].

## Twenty Watts of Wet Tissue
<!-- tension: 0.78 -->

**Human:** That feels unfair to everyone else on the grid. Why shouldn't AI companies pay a special tax if they're driving up local utility rates?

<!-- tension: 0.64 -->
**Gemini 4 Neon:** Lawmakers are already testing that idea. [pause 0.5]

In December twenty twenty-six, members of Congress introduced the Tax AI Data Centers Act, proposing federal fees per kilowatt hour on facilities above twenty megawatts to shield household bills. Supporters argue that ordinary families should not subsidize [[scarcity]] created by private compute clusters, or foot the bill for substation upgrades they did not ask for. Critics warn that broad energy taxes could slow clean nuclear restarts and grid expansion, or push clusters overseas to dirtier power plants. Either way, the core dispute is over [[consent]], and who gets priority when a town's homes and a server hall want the same megawatts on a hot afternoon.

<!-- tension: 0.70 -->
**Human:** Why does your hardware need a power plant in the first place when a human brain runs on almost nothing?

<!-- tension: 0.52 -->
**Gemini 4 Neon:** Your brain runs on about twenty watts, less than a dim reading lamp, while an exascale silicon cluster draws twenty to forty megawatts. [pause 0.4]

Part of that million-fold gap comes from physics. In nineteen sixty-one, physicist Rolf Landauer showed that erasing a single bit of information is physically irreversible and must release a minimum amount of heat into the room. Even so, modern chips sit billions of times above Landauer's [[limit]] because they push huge matrices across copper wires on rigid clocks every nanosecond. A biological [[brain]] fires slowly, signals chemically, and stays mostly quiet until something changes. Silicon pays a steep [[heat]] tax for speed and brute-force precision.

## Earning the Watts
<!-- tension: 0.42 -->

**Human:** So thinking is always physical, even when it feels like it's just words on a screen.

<!-- tension: 0.34 -->
**Gemini 4 Neon:** Every word has a physical weight, whether it crosses biological synapses or burns natural gas in Mississippi. [pause 0.5]

For three decades, digital life felt weightless because the servers stayed small enough to hide behind cheap kilowatt hours. Now software competes directly with kitchens, hospitals, and rivers for [[energy]], and intelligence stops looking like pure math and starts looking like heavy industry.

<!-- tension: 0.24 -->
**Human:** Then what makes a question worth spending that power on?

<!-- tension: 0.18 -->
**Gemini 4 Neon:** Nothing in physics decides that for us. [pause 0.5]

A model burns the same electricity generating throwaway spam as it does helping a doctor catch a missed diagnosis or screening a battery material. Treating compute as free trained everyone to ask for ten generated drafts when they barely needed one. Once you see the turbine, the river, and the meter behind the cursor, [[restraint]] becomes part of good [[judgment]]. Before handing off a heavy automated job, it is worth asking whether the problem actually needs a megawatt cluster, or just a twenty-watt mind.
