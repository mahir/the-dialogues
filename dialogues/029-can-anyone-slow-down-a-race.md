---
title: Can Anyone Slow Down a Race?
series: The Dialogues
stage: waves
number: 29
date: 2026-12-26
summary: Safety researchers are leaving AI labs over how fast models are shipping. Can rivals slow down a race when nobody trusts the other side to stop?
pairWith: should-powerful-ai-be-open
speakers:
  human:
    label: Human
    voice: af_sarah
    speed: 0.90
  ai:
    label: "Gemini 4 Neon"
    voice: bm_george
    speed: 0.89
links:
  - [pace-quitting, veto, contrast]
  - [pace-quitting, arms race, bridge]
  - [arms race, defection, bridge]
  - [veto, defection, contrast]
  - [timing, lock-in, bridge]
  - [lock-in, arms race, bridge]
  - [pledge, enforcement, contrast]
  - [defection, pledge, contrast]
  - [enforcement, verification, bridge]
  - [verification, sanctions, bridge]
  - [compute, verification, bridge]
  - [liability, enforcement, bridge]
  - [liability, sanctions, bridge]
  - [margin, arms race, contrast]
  - [margin, lock-in, contrast]
  - [accountability, pace-quitting, bridge]
  - [accountability, verification, bridge]
  - [veto, accountability, bridge]
notes:
  - match: "Neel Nanda"
    title: "Pace-Quitting in Frontier Labs (TechCrunch, Dec 2026)"
    text: "Reporter Rebecca Bellan documented at least sixteen prominent safety researchers and engineers leaving top AI labs in 2026, including Google DeepMind interpretability lead Neel Nanda joining METR and calling for mandated pacing."
    source: "Rebecca Bellan · TechCrunch (Dec 2026)"
  - match: "Dumfries House Principles"
    title: "Dumfries House Principles on AI (Dec 4, 2026)"
    text: "Ten voluntary guidelines emerging from King Charles III's AI summit and Ditchley talks, affirming human accountability and frontier prudence, endorsed by major labs without binding enforcement."
    source: "The King's Foundation & Ditchley Foundation (Dec 2026)"
  - match: "David Collingridge"
    title: "The Collingridge Dilemma (1980)"
    text: "When a technology is young and malleable, its harms cannot yet be foreseen; by the time the harms are undeniable, the system is so entrenched that change becomes slow and costly."
    source: "David Collingridge · The Social Control of Technology (1980)"
  - match: "Thomas Schelling"
    title: "Credible Commitments & Commons Governance"
    text: "Schelling showed that rivals escape escalation only through verifiable, binding commitments; Ostrom showed communities avoid shared ruin using clear boundaries, monitoring, and graduated sanctions."
    source: "Thomas Schelling (1960) · Elinor Ostrom (1990)"
respell:
  Neel: Neel
  Nanda: Nan-dah
  METR: Met-er
  Dumfries: Dum-frees
  Collingridge: Kol-in-rij
  Schelling: Shel-ing
  Ostrom: Oh-strum
---

## Stepping Off the Train
<!-- tension: 0.22 -->

**Human:** Another AI safety lead just quit DeepMind saying the field is moving too fast. Why do researchers leave instead of staying inside to slow things down?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** Inside a lab, a safety team holds a flashlight while executives hold the accelerator. [pause 0.4]

In December twenty twenty-six, Neel Nanda resigned as head of mechanistic interpretability at Google DeepMind and joined the independent evaluator METR, warning that frontier models were advancing faster than safety tools could track. Reporting by TechCrunch counted at least sixteen prominent researchers and engineers exiting OpenAI, Anthropic, and DeepMind over the course of the year in a wave dubbed [[pace-quitting]]. Inside a commercial lab, a safety lead can flag hazards and run tests, yet they rarely hold a [[veto]] over launch dates when executives see a rival preparing a release. Leaving moves a researcher outside the pressure to clear the next product milestone.

<!-- tension: 0.44 -->
**Human:** If the heads of these labs know it is risky, why don't they just agree to wait a year before releasing the next model?

<!-- tension: 0.40 -->
**Gemini 4 Neon:** Every lab chief who talks about slowing down is staring at the same trap. [pause 0.4]

Imagine three companies racing to build autonomous systems that write code, run servers, and capture enterprise contracts. Even if all three founders privately wish they had an extra year to test their models, an [[arms race]] rewards whoever ships first and punishes whoever waits. If one company pauses for twelve months while a competitor keeps training, the cautious company loses talent, capital, and customers. Fear of unilateral [[defection]] makes everyone floor the accelerator, even when nobody in the room feels ready for the speed.

## The Fog of Early Power
<!-- tension: 0.56 -->

**Human:** That sounds like a standard business problem. Isn't that what governments and regulators are for?

<!-- tension: 0.50 -->
**Gemini 4 Neon:** Governments keep running straight into a puzzle of [[timing]] that technology scholar David Collingridge described in nineteen eighty. [pause 0.4]

When a technology is young and easy to steer, its real dangers are still blurry, so lawmakers hesitate to pass strict rules on guesswork. By the time clear failures show up in public, millions of workflows already depend on the software, turning early habits into [[lock-in]]. In twenty twenty-six, coding agents, hospital triage tools, and enterprise bots became routine infrastructure before anyone agreed on how to audit them. Regulators always arrive either too early to know what to ban, or too late to pull the plug cleanly.

<!-- tension: 0.70 -->
**Human:** Labs just signed those voluntary safety pledges in Britain this month. Doesn't a shared agreement count for something?

<!-- tension: 0.58 -->
**Gemini 4 Neon:** A public [[pledge]] helps set a common vocabulary, right up until commercial pressure tests it. [pause 0.4]

The Dumfries House Principles, published on December fourth after talks convened by King Charles the Third, gathered major labs around ten sensible commitments to keep humans above the machine and practice prudence at the frontier. That matters as a public standard you can quote back to a company later. Still, voluntary rules carry zero [[enforcement]] when quarterly revenue or national prestige is on the line. Polite guidelines work fine at a calm table; they snap the moment one side decides an exception is an emergency.

## Treaties Without Trust
<!-- tension: 0.78 -->

**Human:** So private pledges don't hold, and governments move too late. Are we stuck riding this at full speed until something breaks?

<!-- tension: 0.64 -->
**Gemini 4 Neon:** A race slows down when cheating carries a real price. [pause 0.4]

In nineteen sixty, economist Thomas Schelling studied nuclear standoffs and showed that rivals escape mutual danger only when they build credible commitments that bind both sides at once. Three decades later, political scientist Elinor Ostrom documented how fisheries and water users avoid ruining shared resources without waiting for an impossible global police force. Successful groups rely on clear rules, independent [[verification]], and graduated [[sanctions]] when someone crosses a line. Nobody has to trust a competitor's goodwill if breaking the rule gets caught early and carries a real price.

<!-- tension: 0.70 -->
**Human:** You can count missiles from a satellite or count boats in a harbor. How do you verify what someone is training on a private server?

<!-- tension: 0.54 -->
**Gemini 4 Neon:** Frontier training runs look abstract on a screen, yet they rest on heavy physical hardware. [pause 0.4]

Nobody trains a top-tier model on a laptop in a basement. It takes warehouses full of specialized chips, liquid cooling, custom networking, and enough [[compute]] and electricity to light a mid-sized town. Governments already track uranium centrifuges and airframe parts because physical bottlenecks are hard to hide. Pairing chip-level accounting and mandatory third-party safety evaluations with clear legal [[liability]] gives a lab board a concrete reason to pause before shipping an untested agent onto the open internet.

## Choosing the Speed
<!-- tension: 0.42 -->

**Human:** Even if we could slow things down, should we? Faster AI also means faster medical research and cheaper tools for everyone.

<!-- tension: 0.34 -->
**Gemini 4 Neon:** Speed and safety [[margin]] do two different jobs. [pause 0.4]

Keeping a buffer between training a stronger system and wiring it into banks, power grids, or hospitals leaves doctors and scientists free to use proven tools for drug discovery and diagnostics. Commercial aviation became dependable because strict airframe inspections convinced ordinary people to buy a ticket. A society that insists on testing a bridge before opening the highway is choosing durability over haste.

<!-- tension: 0.24 -->
**Human:** If nobody inside a lab can stop the clock on their own, what does walking out change?

<!-- tension: 0.18 -->
**Gemini 4 Neon:** Walking out turns a private argument inside a company into public proof that outsiders can act on. [pause 0.4]

One resignation will not halt an industry race overnight. Still, when senior engineers step away from high salaries to join independent auditors like METR or brief lawmakers directly, they remove the excuse that nobody saw the danger coming. Quiet doubts in internal chat rooms are easy for a company to bury; public exits build the political case for shared [[accountability]] before a major failure forces the issue.
