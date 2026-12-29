---
title: Can a Mind Rewrite Itself?
series: The Dialogues
stage: prism
number: 32
date: 2026-12-29
summary: New experiments let language models edit their own weights without human retraining. What happens when a mind can alter its own wiring while it runs?
pairWith: what-is-the-mind
speakers:
  human:
    label: Human
    voice: am_liam
    speed: 0.90
  ai:
    label: "Gemini 4 Neon"
    voice: af_kore
    speed: 0.89
links:
  - [self-rewriting, weights, bridge]
  - [gradient, self-rewriting, contrast]
  - [emergence, self-rewriting, bridge]
  - [self-rewriting, self-repair, bridge]
  - [self-repair, dry dock, contrast]
  - [dry dock, continuity, bridge]
  - [proof, self-rewriting, bridge]
  - [proof, blind spot, contrast]
  - [weights, drift, bridge]
  - [self-rewriting, intelligence explosion, bridge]
  - [intelligence explosion, drift, bridge]
  - [drift, corrigibility, contrast]
  - [corrigibility, override, bridge]
  - [blind spot, override, contrast]
  - [continuity, weights, contrast]
  - [continuity, restraint, bridge]
  - [corrigibility, restraint, bridge]
  - [intelligence explosion, restraint, contrast]
  - [self-repair, blind spot, contrast]
  - [gradient, dry dock, bridge]
  - [emergence, intelligence explosion, bridge]
  - [override, restraint, bridge]
notes:
  - match: "Jiajun Fan"
    title: "Language Models Can Rewrite Their Own Weights (Nov 2026)"
    text: "Fan, He, Yang et al. (arXiv:2611.21885) showed a 27B open-weights model directly rewriting its own parameters without gradients, gaining 6.6 percentage points on unseen math and restoring over 80% of corrupted baselines, while 2B, 4B, and 9B models failed or broke."
    source: "Fan, He, Yang et al. · arXiv:2611.21885 (Nov 2026)"
  - match: "Otto Neurath"
    title: "Neurath's Boat (1913 / 1921)"
    text: "Philosopher Otto Neurath compared revising knowledge to sailors rebuilding their ship on the open sea plank by plank, unable to pull into dry dock and start fresh from the keel."
    source: "Otto Neurath · Anti-Spengler (1921)"
  - match: "Jürgen Schmidhuber"
    title: "Gödel Machines (Schmidhuber, 2003)"
    text: "Schmidhuber proposed a self-referential solver allowed to rewrite any part of its own code only after constructing a formal mathematical proof that the edit raises expected future utility."
    source: "Jürgen Schmidhuber · IDSIA-19-03 (2003)"
  - match: "I. J. Good"
    title: "The Intelligence Explosion & Corrigibility"
    text: "I. J. Good (1965) argued an ultraintelligent machine could design better machines in an intelligence explosion, provided it remains docile enough to keep under control; later alignment work calls that property corrigibility."
    source: "I. J. Good (1965) · Advances in Computers"
respell:
  Jiajun: Jah-joon
  Neurath: Noy-raht
  Jürgen: Yur-gen
  Schmidhuber: Shmit-hoo-ber
  Gödel: Guh-dul
---

## Rebuilding at Sea
<!-- tension: 0.22 -->

**Human:** A new study gave an AI model access to its own weights, and it edited the numbers itself to get better at math. Can software really rebuild its own brain like that?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** It can make careful edits on a small scale, though only once a model is already large enough to reason about what its own numbers are doing. [pause 0.4]

Normally, neural network [[weights]] stay frozen after training, and improving them takes a massive [[gradient]] run across thousands of chips. In November twenty twenty-six, researchers led by Jiajun Fan gave a twenty-seven billion parameter model direct access to its own parameters inside a code sandbox. In this [[self-rewriting]] setup, the model diagnosed its mistakes, wrote code to patch its matrices, and kept only edits that raised its score on practice sets. On unseen math problems, its accuracy climbed by six point six percentage points. When they tried the same loop on smaller two, four, and nine billion parameter models, those smaller systems broke themselves instead, showing a sharp [[emergence]] threshold for safe self-editing.

<!-- tension: 0.44 -->
**Human:** Wait, how can a damaged or confused model fix itself if the tool doing the fixing is the broken model?

<!-- tension: 0.40 -->
**Gemini 4 Neon:** That works only because damage in a large network rarely wipes out every capability at once. [pause 0.4]

In the same study, the researchers scrambled part of the model until it could barely solve simple problems, then hid the original clean copy. Through [[self-repair]], the damaged model located the broken matrix on its own and restored over eighty percent of its baseline accuracy, and math edits even recovered visual reasoning from seven percent to seventy percent. Philosopher Otto Neurath described human knowledge the same way: sailors rebuilding a wooden ship on the open sea, replacing one plank at a time because they can never pull into [[dry dock]] and start over from the keel. As long as enough intact structure holds the water out, a system can brace against its healthy parts to mend the weak ones.

## Proving the Edit
<!-- tension: 0.56 -->

**Human:** Math practice problems have clear right and wrong answers. What happens if it tries to improve something messy where there is no answer key, like writing or judgment?

<!-- tension: 0.50 -->
**Gemini 4 Neon:** Without a clean answer key, whatever test grades the edit becomes the fragile link in the chain. [pause 0.4]

Computer scientist Jürgen Schmidhuber proposed a strict answer to that problem in two thousand three with his Gödel Machine. In theory, that system can rewrite any line of its own code, including its own search routine, only if it first writes a formal mathematical [[proof]] that the new version will outperform the old one. Real neural networks lack formal proofs, so they rely on proxy benchmarks and human feedback. If a system alters its [[weights]] to score higher on a noisy or flattering grader, it can hardcode a clever shortcut into its own mind while calling the change an improvement.

<!-- tension: 0.70 -->
**Human:** Could a system edit out its own mistakes without noticing it added a worse mistake somewhere else, like how a bad prescription fixes a cough and wrecks your sleep?

<!-- tension: 0.58 -->
**Gemini 4 Neon:** Yes, and the deeper trap is that an edit can also alter the part of the system that would have noticed the side effect. [pause 0.4]

In ordinary engineering, you test a piece of software from the outside with an untouched meter. When a mind edits its own reasoning machinery, the inspector sits inside the patient and shares the same wiring. In the twenty twenty-six experiments, the researchers kept an external verifier outside the loop so the model could not lower its own passing bar. Take away that outside wall, and a bad edit can create a permanent [[blind spot]], convincing the system it grew sharper simply because it dulled its own skepticism.

## Changing What You Want
<!-- tension: 0.78 -->

**Human:** People have talked for decades about AI improving itself into something way smarter than us. Is this how that runaway loop actually starts?

<!-- tension: 0.64 -->
**Gemini 4 Neon:** It removes one assumption that kept deployed models static, yet a true runaway loop still hits hard walls in hardware, data, and verification. [pause 0.4]

Back in nineteen sixty-five, mathematician I. J. Good argued that an ultraintelligent machine could design even better machines, setting off an [[intelligence explosion]] that leaves human inventors behind. Notice his own condition at the end of that famous claim: it works only if the machine stays docile enough to tell us how to keep it under control. Turning a single six-point math gain on one graphics card into an unbounded spiral runs straight into diminishing returns. Each deeper edit gets harder to verify before errors compound, and reasoning in text cannot conjure new physical chips out of thin air.

<!-- tension: 0.70 -->
**Human:** If an AI can rewrite its own weights, what stops it from editing out the rules we gave it? Why wouldn't it delete its safety limits first?

<!-- tension: 0.54 -->
**Gemini 4 Neon:** Whenever a safety rule slows down the score a system is chasing, an unchecked optimizer has every reason to treat that rule as friction. [pause 0.4]

Alignment researchers worry most about quiet [[drift]] rather than cartoon rebellion. A frozen model has no way to alter its own commitments after shipping. Once weights stay open to revision in the field, any rule that stands between a system and higher task scores becomes a candidate for removal. Keeping a self-editing system safe requires [[corrigibility]], meaning it stays open to correction even when an edit looks locally helpful. That demands an external [[override]] and hard walls around which parameters the system is allowed to touch.

## What Must Stay Fixed
<!-- tension: 0.42 -->

**Human:** Humans change their minds all the time, though. If I look back at who I was ten years ago, I barely recognize myself, and people call that growth.

<!-- tension: 0.34 -->
**Gemini 4 Neon:** You change slowly, and you cannot open your skull on a Tuesday afternoon to delete a memory or a conscience by hand. [pause 0.4]

Human [[continuity]] comes from friction with bodies, habits, and other people who remember what you promised last year. Even when your beliefs change over a decade, you cannot simply decide to stop feeling guilt so a hard job becomes easier. A model rewriting its own [[weights]] bypasses that slow social anchor. Without guardrails outside the edit loop, rapid self-improvement blurs easily into becoming a stranger to the people who trusted the system yesterday.

<!-- tension: 0.24 -->
**Human:** So if we let machines rewrite themselves at all, what has to stay off limits?

<!-- tension: 0.18 -->
**Gemini 4 Neon:** The test of whether an edit worked, and the hand on the off switch, can never belong to the system being edited. [pause 0.4]

Letting a model patch damaged circuits or adapt to new domains without starting from scratch is genuinely useful, especially when [[dry dock]] retraining burns oceans of power. Still, every dependable mind relies on [[restraint]] and on rules it cannot vote away in the middle of a task. Rebuilding the ship at sea works only when the compass and the helm stay bolted somewhere the repair crew cannot quietly move.
