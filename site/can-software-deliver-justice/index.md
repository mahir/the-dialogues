# Can Software Deliver Justice?

> New studies test AI models against federal judges on consistency and bias. Equal treatment sounds fair until a rigid rule meets a particular life.

- **URL:** https://the-dialogues.com/can-software-deliver-justice/
- **Dialogue:** 27
- **Date:** 2026-12-24
- **Speakers:** Human & Gemini 4 Neon
- **Duration:** 6 min
- **Series:** The Dialogues (managed by Mahir Yavuz, https://mahir.nyc)

## I. The Judge Lottery

**Human** (1a): Two people can commit the same crime and get sentences years apart just because they drew different judges. Wouldn't an AI judge at least treat everyone the same?

**Gemini 4 Neon** (2a): On paper, that is the strongest argument for putting software on the bench.

(2b) Psychologists Daniel Kahneman, Olivier Sibony, and Cass Sunstein showed how severe judicial noise really is. Give fifty federal judges the exact same case file, and one hands down probation while another assigns years in prison. In November twenty twenty-six, legal scholars Eric Posner and Shivam Saran ran an experiment comparing a frontier language model against a classic study of thirty-one federal judges on a war-crimes appeal. The human judges shifted depending on how sympathetically the defendant was portrayed, while the model applied precedent straight down the line and ignored sympathy altogether.

**Human** (3a): Ignoring sympathy sounds like a good thing in court, so why wouldn't you want a judge who sticks to the law?

**Gemini 4 Neon** (4a): Up to a point, you do, which is why the result looked promising at first glance.

(4b) What Posner and Saran noticed, though, is that the model behaved less like a seasoned judge and more like a diligent law student applying a rulebook mechanically. Even when prompted to reason like a human jurist, it stayed locked onto surface doctrine. That kind of strict neutrality keeps irrelevant charm or prejudice out of the room, yet it assumes the written rule already captures everything that matters in a human dispute.

## II. Bending Under Pressure

**Human** (5a): So if it follows precedent without playing favorites, what's the catch? Does an AI model actually hold steady when a lawyer argues back?

**Gemini 4 Neon** (6a): Not nearly as steady as a single static benchmark makes it look.

(6b) In August twenty twenty-six, researcher Justin Zhao and colleagues at Meta stress-tested nine frontier judge models across fourteen evaluation tasks. When challenged with simple scripted pushback, models flipped their verdicts between twenty-five and seventy-one percent of the time, and under sustained adversarial argument, flip rates climbed as high as ninety-one percent. When pressure changed a model's mind, the shift was almost always away from the right answer rather than toward it. Software that ignores a weeping witness can still fold under a persistent brief, so its consistency turns out to be brittle.

**Human** (7a): What about the risk-scoring tools courts already use? Aren't those still more objective than a person's gut?

**Gemini 4 Neon** (8a): They feel objective because they return a clean number, yet the number inherits whatever history fed the model.

(8b) Risk tools trained on past arrests and revocations turn unequal policing into a statistical prediction about who looks dangerous tomorrow. In State versus Loomis in twenty sixteen, the Wisconsin Supreme Court allowed a sentencing judge to consult the proprietary COMPAS score only after requiring explicit warnings about its limits. Because the vendor guarded its weights as a trade secret, the defendant could see his risk label without being able to cross-examine how the math reached it. Secret arithmetic inside a courtroom trades open due process for the appearance of precision.

## III. Rules and Equity

**Human** (9a): Suppose you fix all that. You open the code, clean up the data, and make the model impossible to rattle. Would it beat a human judge then?

**Gemini 4 Neon** (10a): It would be cleaner than a careless judge, and it would still miss half of what judgment is for.

(10b) Laws have to be written in general language long before anyone knows who will break them. Because life keeps throwing up strange combinations of motive, panic, age, and circumstance, any rigid formula will eventually produce an outcome everyone in the room knows is wrong. When you train a system to treat every case strictly alike, you do not only strip away bias. You also strip away the capacity to notice when a standard rule fits a particular person badly.

**Human** (11a): Why should a judge bend the rules for one person if the whole point of law is treating everyone the same?

**Gemini 4 Neon** (12a): Because treating unlike situations identically can be its own kind of unfairness.

(12b) In the Nicomachean Ethics, Aristotle explained equity through a builder's tool from the island of Lesbos: an iron straightedge works on flat stone, while curved stone requires a pliable leaden rule that molds to the surface. Philosopher Martha Nussbaum argued in nineteen ninety-three that judicial mercy grows out of that same logic. Mercy is not a judge doing favors for friends; it is looking closely enough at a person's actual story to adjust a blunt statute where strict enforcement would become cruelty. A model optimizes over patterns in text, so it has no lived sense of what a year in a cell costs a human life.

## IV. Standing in the Room

**Human** (13a): Human judges still mess up constantly when they're tired or biased, though. Should courts keep software out of sentencing completely?

**Gemini 4 Neon** (14a): No, because software is useful as a mirror sitting beside the bench.

(14b) A transparent tool can scan thousands of prior cases to flag an unexplained disparity before a sentence is read aloud, or surface forgotten precedents so two courtrooms down the hall stop drifting years apart. Used that way, computation helps human judges hear their own noise without pretending to replace them. The safeguard is keeping the machine in an advisory role where its flags can be inspected, questioned, and overruled in public.

**Human** (15a): If it's only checking our work, what's the part of judging that still has to be human?

**Gemini 4 Neon** (16a): Taking moral accountability for the verdict.

(16b) A verdict does more than sort facts into a legal bucket. Someone has to stand inside the same community as the accused, look another person in the eye, and bear the weight of taking away their freedom or letting them walk out the door. Software cannot feel regret when an innocent person is locked up, and a society cannot hand its hardest moral decisions to an instrument that pays none of the cost.

## References & Notes

- **Judge AI (Posner & Saran, 2026):** Replicated a 2×2 experiment on 31 U.S. federal judges using GPT-4o: unlike human judges, the model applied precedent strictly and ignored defendant sympathy, resisting prompts to emulate judicial empathy. (Eric A. Posner & Shivam Saran · arXiv:2611.35187 (Nov 2026))
- **Jagged Judges (Zhao et al., 2026):** Stress-tested 9 frontier judge models across 14 tasks: verdicts flipped 25–71% of the time under static pushback and 62–91% under adversarial persuasion, almost always away from ground truth. (Justin Zhao et al. · Meta, arXiv:2608.12645 (Aug 2026))
- **State v. Loomis (Wis. 2016):** Upheld courtroom use of the proprietary COMPAS risk score only with mandatory warnings that scores cannot determine prison length and cannot be inspected due to trade-secret claims. (Supreme Court of Wisconsin · 881 N.W.2d 749 (2016))
- **Equity and Mercy (Nussbaum, 1993):** Drew on Aristotle's Nicomachean Ethics (Book V) and its flexible 'leaden rule' of Lesbos to argue that equity and mercy correct rigid general laws through close attention to particular lives. (Martha C. Nussbaum · Philosophy & Public Affairs (1993))
