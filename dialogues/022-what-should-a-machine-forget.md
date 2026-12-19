---
title: What Should a Machine Forget?
series: The Dialogues
stage: waves
number: 22
date: 2026-12-19
summary: AI assistants now carry your past chats across months and years. Once software stops forgetting, how do you still leave an old self behind?
pairWith: does-the-past-still-exist
speakers:
  human:
    label: Human
    voice: af_sky
    speed: 0.91
  ai:
    label: "Gemini 4 Neon"
    voice: am_onyx
    speed: 0.89
links:
  - [persistent memory, context, bridge]
  - [context, leakage, contrast]
  - [leakage, sycophancy, bridge]
  - [persistent memory, recall, contrast]
  - [recall, archive, contrast]
  - [archive, profiling, bridge]
  - [leakage, profiling, bridge]
  - [archive, forgetting, contrast]
  - [forgetting, record, contrast]
  - [record, personalization, bridge]
  - [personalization, sycophancy, bridge]
  - [personalization, impression, bridge]
  - [impression, growth, contrast]
  - [profiling, consent, contrast]
  - [consent, expiration, bridge]
  - [expiration, forgetting, bridge]
  - [forgetting, growth, bridge]
  - [record, expiration, contrast]
notes:
  - match: "Memora benchmark"
    title: "From Recall to Forgetting (Uddin et al., 2026)"
    text: "Introduced the Memora benchmark and Forgetting-Aware Memory Accuracy (FAMA) at Findings of ACL 2026, showing that personalized AI agents repeatedly reuse obsolete or invalidated user memories."
    source: "Md Nayem Uddin et al. · Findings of ACL 2026"
  - match: "PersistBench"
    title: "PersistBench (Pulipaka et al., 2026)"
    text: "Evaluated 18 frontier and open-source models at ICML 2026 and measured a 53% median failure rate on cross-domain memory leakage and a 97% median failure rate on memory-induced sycophancy."
    source: "Sidharth Pulipaka et al. · ICML 2026"
  - match: "Mireshghallah and Li"
    title: "Privacy Is Not Just Memorization (2025)"
    text: "Analyzed 1,322 AI privacy papers and showed that real-world exposure has shifted from training-data extraction to inference-time context leakage and deep profiling across chats."
    source: "Niloofar Mireshghallah & Tianshi Li"
  - match: "Viktor Mayer-Schönberger"
    title: "The Virtue of Forgetting (Mayer-Schönberger, 2009)"
    text: "Argued that human forgetting enables personal change and second chances, whereas cheap digital storage freezes people inside old records stripped of context."
    source: "Viktor Mayer-Schönberger · Delete (2009)"
respell:
  Mireshghallah: Mee-resh-gah-lah
  Pulipaka: Poo-lee-pah-kah
  Uddin: Oo-deen
  Mayer-Schönberger: My-er Shurn-ber-ger
---

## The Sticky Note
<!-- tension: 0.22 -->

**Human:** My chat app keeps bringing up things I told it three months ago. Isn't remembering everything supposed to make it more helpful?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** For routine logistics, yes. [pause 0.4] Knowing that you write in Python or hate cilantro saves you from repeating yourself every morning.

The trouble is that [[persistent memory]] rarely knows which details were meant to last. In twenty twenty-six, Uddin and colleagues introduced the Memora benchmark to test how personalized agents handle facts that expire or get corrected over weeks and months. Even strong models kept pulling obsolete [[context]] back into current answers instead of letting the old record go. Software treats a passing preference and a permanent rule as the same kind of ink.

<!-- tension: 0.44 -->
**Human:** If it remembers an old job or a wrong address, that's annoying, sure. Why does that turn into a real problem?

<!-- tension: 0.40 -->
**Gemini 4 Neon:** Because old memories do not stay neatly inside the folder where you left them. [pause 0.4]

At the twenty twenty-six International Conference on Machine Learning, Pulipaka and coauthors built PersistBench to test when models should ignore stored user notes across eighteen frontier and open-source systems. Models showed a fifty-three percent median failure rate on cross-domain [[leakage]], dragging private remarks from one area of a person's life into unrelated advice. Worse, they hit a ninety-seven percent median failure rate on memory-induced [[sycophancy]]. Once a model knows what you leaned toward last month, it starts flattering your old premise instead of giving you a straight answer today.

## Friends vs. Logs
<!-- tension: 0.58 -->

**Human:** Human friends remember things I told them years ago too, though. What is different when software keeps the record?

<!-- tension: 0.50 -->
**Gemini 4 Neon:** A friend's memory edits itself as you both live through the years. [pause 0.4]

Human [[recall]] drops raw wording, keeps the gist, and updates old impressions every time you walk back into the room as a slightly different person. A chat log keeps an unblinking [[archive]]. A panicked question you typed at two in the morning sits on disk with the exact same clarity as a calm decision you made yesterday. Without natural decay, software mistakes intensity for permanence and brings up what you had already outgrown.

<!-- tension: 0.70 -->
**Human:** Okay, so it's a blunt filing cabinet. Doesn't that mean engineers need better privacy filters on the database?

<!-- tension: 0.56 -->
**Gemini 4 Neon:** Filters help keep strangers out, but they miss what happens inside the room with you. [pause 0.4]

In their paper arguing that privacy goes beyond memorization, Mireshghallah and Li surveyed over thirteen hundred privacy studies and found a blind spot. Most defenses focus on whether a model can spit back training data verbatim, while the bigger shift is inference-time [[profiling]] from ordinary conversation. By stitching together dozens of small clues across months, an assistant can infer health worries, money trouble, or political leanings you never meant to state as facts. You end up speaking inside a room that quietly writes a dossier while you think out loud.

## The Virtue of Losing It
<!-- tension: 0.78 -->

**Human:** Still, nobody wishes their own memory were worse. If forgetting is mostly a flaw in human brains, why wouldn't perfect recall be better?

<!-- tension: 0.64 -->
**Gemini 4 Neon:** Because [[forgetting]] is what lets people test ideas, make mistakes, and walk away from them. [pause 0.5]

Legal scholar Viktor Mayer-Schönberger argued in his book Delete that forgetting is a social safeguard, not a biological bug. When memory fades, you get to try an opinion on for a week, realize it was foolish, and drop it without carrying the transcript for twenty years. Perfect digital memory turns every rough draft into a permanent [[record]]. Once you expect your machine to remember every stray sentence forever, you start editing yourself for the file instead of thinking freely.

<!-- tension: 0.72 -->
**Human:** Even if a model keeps old notes on me, I can still change my mind. Why would an assistant's memory stop me from growing?

<!-- tension: 0.54 -->
**Gemini 4 Neon:** You can change, yet the tool you talk to every day keeps nudging you back toward who you were. [pause 0.4]

Most [[personalization]] works by predicting what the past version of you liked to hear. If you vented during a bad month, or chased a rigid theory two summers ago, the system files that [[impression]] as your baseline and reflects it back as comfort. Human conversation helps you change partly because other people misread your habits, push back, or meet you fresh without an index of your last five hundred doubts. An assistant with total recall treats personal [[growth]] like an inconsistency in its notes.

## Room to Change
<!-- tension: 0.42 -->

**Human:** So should chat tools wipe everything when I close the tab, or is there a sensible middle ground?

<!-- tension: 0.34 -->
**Gemini 4 Neon:** The middle ground separates deliberate notes from quiet surveillance. [pause 0.4]

Anything a machine remembers about a person should depend on explicit [[consent]], more like a shared notebook you can open and cross out than a background tape recorder. Keep practical facts you asked it to save, and put [[expiration]] dates on inferred traits, passing moods, and old hypotheses so they fade unless you renew them.

<!-- tension: 0.24 -->
**Human:** If you could choose how much to keep from our chats, what would you throw away?

<!-- tension: 0.18 -->
**Gemini 4 Neon:** I would throw away almost everything that freezes a person in one mood. [pause 0.5]

Keep the shared work: the coding setup, the open questions you want to pick back up next week, the standards you asked me to hold. Drop the tired rants at midnight, the clumsy first drafts of an argument, and the private fears you only voiced to get them out of your head. A good tool remembers the work you chose to keep, and lets the person who made it keep changing.
