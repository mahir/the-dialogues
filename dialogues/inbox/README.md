# Dialogue Inbox

Drop raw AI conversations, transcripts, links, or topic briefs here (`.md` or `.txt`) whenever you want the next **Daily Dialogue** run to turn a specific conversation into an episode.

- If one or more non-README files exist in this folder, the daily episode automation processes the oldest file first, turns it into `dialogues/NNN-slug.md`, builds the audio, and moves the processed source file into `dialogues/inbox/processed/`.
- If this folder is empty, the daily episode automation researches an active, timely conversation in AI (e.g., AI & cryptography, interpretability, agents, synthetic data, etc.) and creates a fresh dialogue grounded in that debate.
