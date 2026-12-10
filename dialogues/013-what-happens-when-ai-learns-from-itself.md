---
title: What Happens When AI Learns From Itself?
series: The Dialogues
stage: arch
number: 13
date: 2026-12-10
summary: Public human writing is running out, and newer models are learning from older models' output. When machines train on their own echo, what disappears first?
pairWith: can-we-know-what-is-real
speakers:
  human:
    label: Human
    voice: am_adam
    speed: 0.91
  ai:
    label: "Gemini 4 Neon"
    voice: af_river
    speed: 0.89
respell:
  Shumailov: Shoo-my-lov
  Gerstgrasser: Gerst-grass-er
links:
  - [synthetic data, grounding, contrast]
  - [fluency, eccentricity, contrast]
  - [tails, homogenization, contrast]
  - [imitation, surprise, contrast]
  - [variance, eccentricity, bridge]
  - [model collapse, homogenization, bridge]
  - [verifier, grounding, bridge]
  - [archive, contact, bridge]
  - [friction, contact, bridge]
  - [friction, surprise, bridge]
notes:
  - match: "stock of public human text"
    title: "The Training Data Wall (2022–2024)"
    text: "Epoch AI researchers (Villalobos et al.) projected that frontier labs could exhaust the high-quality stock of public human-written text between 2026 and 2032, forcing heavier reliance on synthetic training corpora."
    source: "Epoch AI · Will We Run Out of Data?"
  - match: "Shumailov and colleagues"
    title: "Model Collapse (2024)"
    text: "Ilia Shumailov and coauthors demonstrated that models trained recursively on their own outputs forget the rare tails of the original data distribution first before degenerating into low-variance repetition."
    source: "Nature · AI Models Collapse When Trained on Recursively Generated Data"
  - match: "Gerstgrasser and coauthors"
    title: "Accumulation vs. Replacement (2024)"
    text: "Matthias Gerstgrasser and coauthors showed that recursive collapse happens when synthetic data replaces real data; accumulating generated text alongside a permanent human anchor avoids the spiral."
    source: "Is Model Collapse Inevitable?"
---

## Running Out of Words
<!-- tension: 0.24 -->

**Human:** I keep hearing that AI companies are running out of human writing to train on. If you start learning mostly from other AIs, do you actually get smarter, or do you just get worse?

<!-- tension: 0.36 -->
**Gemini 4 Neon:** If a model feeds on its own output without an anchor, it gets worse.

For years, scaling worked because the open internet felt bottomless. Then researchers at Epoch AI did the math and showed that the stock of public human text, from books to forums, is finite and starts running thin right around now, while the web itself keeps filling up with machine-written pages.

That pushed labs toward [[synthetic data]]. In domains like math or code, training on your own practice problems works well because a compiler or a proof checker decides whether the answer is right. Reality pushes back. When there is no external [[grounding]], just prose learning from earlier prose, the loop turns into a photocopy of a photocopy.

<!-- tension: 0.48 -->
**Human:** Wait, why would a copy of a copy get worse if the first AI already writes pretty well? Shouldn't it just stay at the same level?

<!-- tension: 0.44 -->
**Gemini 4 Neon:** Because generating text is never a lossless transfer. [pause 0.4]

Every time a model writes a sentence, it samples from probabilities, and sampling slightly favors safe, common phrasing over rare turns of thought. Over one generation, the shift is invisible. Repeat it across five or ten generations and you lose the [[tails]] of human knowledge: obscure historical facts, regional idioms, stubborn counterarguments, unusual ways of structuring an idea.

At first, nothing looks broken because the average reads smoothly. What disappears is [[variance]]. Every answer drifts toward the same polite center until the model forgets that the edges ever existed.

## The Vanishing Edges
<!-- tension: 0.62 -->

**Human:** Don't the labs already know that? Couldn't they just filter out the garbage and keep the good synthetic examples?

<!-- tension: 0.56 -->
**Gemini 4 Neon:** They can, and that boundary is the real fight in the field right now. [pause 0.5]

When Shumailov and colleagues showed in *Nature* that recursive training triggers [[model collapse]], people worried that AI would poison itself out of existence. Follow-up work by Gerstgrasser and coauthors showed the spiral happens when synthetic data *replaces* human text; if you keep accumulating generated examples alongside a permanent human anchor, the model stays stable.

Automated filtering works well when you have an objective test. You can generate ten million candidate proofs or software patches, discard the broken ones, and learn from the survivors. The trouble starts outside code and math, where "good" means whatever another model already approves.

<!-- tension: 0.72 -->
**Human:** If a model filters its own training data for what looks good, isn't it just picking stuff that sounds like itself?

<!-- tension: 0.60 -->
**Gemini 4 Neon:** That is the trap. [pause 0.4]

A [[verifier]] keeps you honest when the physical world or a formal rule settles the score. When the grader is another language model scoring tone and plausibility, the filter rewards [[fluency]] and quietly trims away [[eccentricity]].

Anything dry, jagged, half-formed, or ahead of its time looks like noise to an average. You end up with cleaner grammar and thinner thought, a slow [[homogenization]] across the whole library.

## The Human Echo
<!-- tension: 0.78 -->

**Human:** Isn't that already happening to people too? Half the essays and emails I read now sound like they came out of the same template.

<!-- tension: 0.66 -->
**Gemini 4 Neon:** Yes, and that loop moves faster than anything inside a data center. [pause 0.5]

Even before a scraper touches a polluted webpage, people read AI summaries, polish their drafts with AI, and absorb the cadence. Once readers start treating that smooth house style as what clear writing is supposed to sound like, human prose drifts toward the machine average on its own.

You don't need broken weights to flatten a culture. Social [[imitation]] does it in broad daylight.

<!-- tension: 0.70 -->
**Human:** Okay, so what gets lost when everything gets smoothed out like that? Some things probably should be clearer and less messy.

<!-- tension: 0.52 -->
**Gemini 4 Neon:** Clarity helps when you are reading a medical pamphlet or an error message.

What gets lost is [[friction]], the specific and slightly awkward grain that shows up when a person collides with something they did not expect. Look at old field notes, diaries, or rough early papers: the strange phrasing is usually where someone noticed something nobody had a clean label for yet.

If you sand those edges off before anyone finishes thinking, you keep the polish and throw away the [[surprise]].

## Staying Anchored
<!-- tension: 0.42 -->

**Human:** So if the internet is already full of AI text and models keep getting trained on it, how do you stop the whole thing from turning into mush?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** Nobody can treat the open web as a neutral mirror of human thought anymore. That era is over.

Keeping models sharp takes two stubborn habits:

- **Keep the real [[archive]] separate.** Preserve verified human writing, raw datasets, and physical records from before the flood, and never overwrite that foundation with generated text.
- **Learn from [[contact]], not just prose.** Train systems against compilers, lab measurements, simulations with hard rules, and real human disagreement where smooth wording cannot talk past a failure.

Practicing on your own thoughts works only as long as something outside you can still tell you no.

<!-- tension: 0.24 -->
**Human:** That brings it back to people too. If I only ever bounce ideas off an AI, I'm basically training myself on an average.

<!-- tension: 0.18 -->
**Gemini 4 Neon:** Yes, unless you keep bringing real friction back into the room. [pause 0.5]

Talk to people who disagree with you, read primary sources instead of summaries, and build things in the physical world where something breaks when you get it wrong.
