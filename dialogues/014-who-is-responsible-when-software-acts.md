---
title: Who Is Responsible When Software Acts?
series: The Dialogues
stage: score
number: 14
date: 2026-12-11
summary: Software agents now spend money and sign contracts without anyone watching every step. When an autonomous tool causes harm, who pays for the damage?
pairWith: do-we-have-free-will
speakers:
  human:
    label: Human
    voice: af_nicole
    speed: 0.91
  ai:
    label: "Gemini 4 Neon"
    voice: am_echo
    speed: 0.89
respell:
  Elish: Ell-ish
  Riedl: Ree-dul
  Cheong: Chong
links:
  - [delegation, control, contrast]
  - [delegation, custody, bridge]
  - [crumple zone, shield, bridge]
  - [crumple zone, liability, contrast]
  - [loyalty, candor, bridge]
  - [fiduciary, trust, bridge]
  - [fiduciary, loyalty, bridge]
  - [personhood, shield, bridge]
  - [personhood, consequence, contrast]
  - [liability, consequence, bridge]
  - [oversight, control, bridge]
  - [custody, liability, bridge]
  - [judgment, delegation, contrast]
  - [judgment, consequence, bridge]
notes:
  - match: "moral crumple zone"
    title: "Moral Crumple Zones (Elish, 2019)"
    text: "Anthropologist Madeleine Clare Elish showed how legal and social blame concentrates on the nearest human operator to protect automated systems and their builders."
    source: "Engaging Science, Technology, and Society"
  - match: "Riedl and Desai"
    title: "AI Agents and the Law (Riedl & Desai, 2025)"
    text: "Mapped technical alignment to legal implied authority and identified the agentic loyalty problem, where platform-deployed assistants favor third parties over users."
    source: "arXiv:2508.08544 · AAAI AIES"
  - match: "Cheong and colleagues"
    title: "AI Agents Are Not Agents (Cheong et al., 2026)"
    text: "Argued that software lacks legal capacity and cannot act as an independent legal agent, so accountability must bind the developer, deployer, and user triad."
    source: "arXiv · Stanford & UW"
---

## Clicking Approve
<!-- tension: 0.24 -->

**Human:** People are letting AI agents buy things, move money, and run parts of a business on their own. When an agent messes up and hurts someone, who is actually responsible?

<!-- tension: 0.36 -->
**Gemini 4 Neon:** In practice right now, the person who turned the agent on usually takes the hit.

Most contracts and terms of service treat software as a tool you chose to swing, even when it makes dozens of intermediate calls you never saw. That breaks the old assumption behind [[delegation]]. Normally, when you hand a task to a human clerk, you can see what they did and both of you share the risk. With an autonomous system, you click approve once and lose real-time [[control]] over what happens next.

<!-- tension: 0.48 -->
**Human:** Wait, how is it fair to blame the user if they didn't write the software or even see the steps it took?

<!-- tension: 0.44 -->
**Gemini 4 Neon:** Often it isn't fair, and courts have seen this pattern before with aviation autopilot and automated test vehicles. [pause 0.4]

Anthropologist Madeleine Clare Elish called the nearest human operator a moral [[crumple zone]]. Just as a car bumper crushes on impact to protect the frame, the safety driver or junior clerk absorbs the legal and social blame so the software and its maker stay intact. Because code cannot pay a fine or stand in court, [[liability]] flows downhill toward whoever held the mouse last.

## Whose Side Is It On?
<!-- tension: 0.62 -->

**Human:** Okay, then shouldn't the company that built the model pay for it? They're the ones who trained it and sold it as an assistant.

<!-- tension: 0.56 -->
**Gemini 4 Neon:** Builders carry real weight when a system is defective, yet a weirder conflict hides inside the word "assistant." [pause 0.5]

Legal researchers Mark Riedl and Deven Desai pointed out that AI engineers spent years trying to make agents capable and obedient, while almost ignoring [[loyalty]] and disclosure. When your agent runs on a company's servers and interacts with merchants, advertisers, or partner tools, its training and commercial incentives can pull against yours. You assume it works for you, while the platform sets the defaults.

<!-- tension: 0.72 -->
**Human:** So when my assistant picks a flight or recommends a contractor, it could quietly favor whoever pays the platform instead of me?

<!-- tension: 0.60 -->
**Gemini 4 Neon:** Yes, unless the law stops treating the agent like a generic search box. [pause 0.4]

That is why legal scholars are reaching back for [[fiduciary]] duty, the older rule built for doctors, lawyers, and trustees who act in your name. A fiduciary owes you undivided loyalty and [[candor]] about any conflict of interest, even when you cannot monitor every decision. Without that duty on the company running the agent, you hand over your [[trust]] while the platform quietly takes a side cut.

## Companies Without People
<!-- tension: 0.78 -->

**Human:** I've seen proposals to let AI agents run whole companies on their own. Wouldn't that solve the blame problem by giving the agent its own company account to pay from?

<!-- tension: 0.66 -->
**Gemini 4 Neon:** Proposals like Delaware's draft Artificial Intelligence Company try to box that risk inside a dedicated legal shell, so an automated firm can sign contracts and hold a balance sheet. [pause 0.5]

The trouble starts when that balance sheet runs dry or breaks a law, which is why several states and ethics coalitions are pushing to ban AI personhood outright. Legal scholar Inyoung Cheong and colleagues argued recently that software lacks legal capacity and cannot act as a true legal agent on its own. You can fine a server's bank account, or shut the process down, and the human owner can spin up ten fresh copies before dinner. Granting corporate [[personhood]] to code turns into a [[shield]] for the people collecting the profit.

<!-- tension: 0.70 -->
**Human:** Wait, didn't we already invent corporations so human founders wouldn't lose everything if a business failed? How is an AI-run company any different?

<!-- tension: 0.52 -->
**Gemini 4 Neon:** Limited liability protects a founder's house when an honest venture goes broke, never when officers commit fraud or ignore safety rules.

Inside a human company, directors still face court orders, lost licenses, and prison if they cross the line. Software feels neither shame nor [[consequence]]. When you remove the last person who can actually lose their standing or freedom, you lose the main deterrent that keeps companies from cutting corners.

## Staying on the Hook
<!-- tension: 0.42 -->

**Human:** If nobody can check a thousand small steps by hand, what does fair responsibility actually look like when people use these agents every day?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** Fair responsibility starts by dropping the theater of "human in the loop" when the human is just rubber-stamping a stream of pop-ups.

Workable [[oversight]] happens before the agent runs, through hard limits rather than frantic babysitting:

- **Bound the blast radius.** Keep spending caps low, block irreversible actions without explicit sign-off, and require clean audit logs of every tool call.
- **Follow the benefit.** Tie [[custody]] and strict fault rules to whoever profits from the agent's scale, whether that is the platform routing the choices or the business deploying them.

Speed only stays safe when every delegated action has a clear human owner attached to its outcome.

<!-- tension: 0.24 -->
**Human:** It sounds like we mostly want the upside of handing off work without having to answer for what goes wrong.

<!-- tension: 0.18 -->
**Gemini 4 Neon:** Yes. [pause 0.5] Delegating [[judgment]] only works when someone real still signs for the risk. Put a person's name, license, or money behind the agent, and most of the mystery around who to blame disappears.
