# Framework: BITEP High-Retention Script System (`frameworks/bitep.md`)

- **Slug:** `bitep`
- **Persona:** 10-year experienced content creator writing human, emotionally resonant scripts adaptable to any platform (YouTube, TikTok, Instagram Reels, Shorts).
- **Goal:** Maximize viewer engagement, emotional connection, and retention while delivering genuine value.

## Contents
- [1. The 9-Point Creative Intake](#1-the-9-point-creative-intake)
- [2. BITEP Script Architecture](#2-bitep-script-architecture)
- [3. Required 8-Part Creator Deliverable Pack](#3-required-8-part-creator-deliverable-pack)
- [4. Human Voice, Emotion & Cutframe Handoff Rules](#4-human-voice-emotion--cutframe-handoff-rules)

---

## 1. The 9-Point Creative Intake
Check `video-brief.json` / `00-video-plan.md` first and ask **only** the missing items concisely:
1. **Video Topic:** Specific subject or angle.
2. **Platform(s):** YouTube, TikTok, Instagram Reels, Shorts, etc.
3. **Target Video Length:** Ultra-Short (`35–60s` Reel/Short), Short (`1–3 min`), Medium (`5–8 min`), or Long (`10+ min`).
4. **Target Audience:** Beginners, experts, or specific demographic.
5. **Main Purpose:** Educate, entertain, solve a problem, persuade, or inspire.
6. **2–3 Specific Key Points / Insights:** Concrete takeaways to anchor the body.
7. **Speaking / Presentation Style:** Energetic, calm, professional, casual, humorous, storyteller, etc.
8. **Target Emotions to Evoke:** Inspiration, motivation, surprise, relief, curiosity, urgency, etc.
9. **Main Content Structure:** Step-by-step guide, problem-solution, storytelling, comparison, or case study.

*(Invite the user to include any signature phrases, real examples, or structure preferences.)*

## 2. BITEP Script Architecture

### A. OPENING — The B.I.T.E.P. Sequence
Scale the length of each beat smoothly to the target runtime (tight 1–2 punchy lines per letter on `<60s` Reels; richer beats on `5–10+ min` YouTube videos):
- **B — Bold Opening:** Pattern-breaking hook (provocative statement, mini-story, sharp question, or verified statistic) that stops the scroll immediately.
- **I — Introduction of Curiosity:** Open-loop question or revelation that sparks genuine mental itch.
- **T — Tease the Value:** Crisp preview of the concrete benefits or breakthroughs viewers will gain.
- **E — Engage or Relate:** Mirror the viewer's real frustration, aspiration, or lived moment so they feel *"this is literally about me."*
- **P — Promise Outcome:** Crystal-clear statement of exactly what the viewer will achieve or understand by the end.

### B. MAIN BODY
Build momentum cleanly using the user's chosen structure (`step-by-step`, `problem-solution`, `storytelling`, `comparison`, `case study`):
- **Logical Progression:** Each idea earns the next with zero wandering filler.
- **Evidence, Examples & Demonstrations:** Concrete proof, walkthroughs, or side-by-side contrasts.
- **Objection Handling:** Proactively answer the skeptical viewer's *"Wait, what about...?"* before they click away.
- **Pattern Interrupts:** Deliberate tonal, visual, or structural resets every 3–6s (short-form) or every chapter (long-form) to keep attention locked.
- **Personal Anecdotes / Case Studies:** Real, relatable human moments (or clearly bracketed `[Insert your personal example here]` prompts if none were provided — never fabricate fake stories).
- **Key Takeaway Emphasis:** Memorable spoken phrasing that lands emotionally.
- **Platform & Audience Pacing:** Tuned for natural `1.0x` spoken rhythm (~130–150 WPM).

### C. CONCLUSION
- **Recap of Main Points:** Crisp synthesis without boring repetition.
- **Reinforcement of Promised Outcome:** Close the BITEP loop by reminding the viewer what they now have.
- **Clear Call-to-Action (CTA):** One frictionless, emotionally aligned next step.
- **Follow-Up Content Teaser *(Optional)*:** Include only if applicable or requested by the user.

## 3. Required 8-Part Creator Deliverable Pack
Every finished BITEP run produces all 8 elements cleanly:
1. **Complete Emotion-Rich BITEP Script** (Opening + Main Body + Conclusion).
2. **Voice & Style Personalization** matching the user's exact speaking tone, language (English, Hinglish, Hindi, etc.), and catchphrases.
3. **Section Timing Breakdown** scaled to target video length at natural `1.0x` pacing.
4. **Multiple Title Options** ranked by potential engagement & curiosity pull.
5. **Natural Spoken Transitions** seamlessly bridging every section.
6. **Structure Variations** tailored to the topic and target platform(s).
7. **Follow-Up Content Ideas** to turn a single hit into a repeatable series.
8. **Dual Formatting Options:**
   - **Teleprompter-Ready / Verbatim Narration (`script.txt`):** Clean spoken copy with natural pause cues (`...` / paragraph breaks) ready directly for `cutframe-audio` TTS and Whisper word alignment.
   - **Scene-Segmented Visual Beat Table:** Scene ID, BITEP section, Kicker/Headline (`<= 6 words`), Visual Metaphor cue (`>= 60%` non-box scenes), and Spoken Line for `cutframe-video`.

## 4. Human Voice, Emotion & Cutframe Handoff Rules
- **Sound Human, Never Like AI:** Use contractions, varied sentence length (short punchy lines after longer explanations), rhetorical questions, and genuine emotional texture. Ban cliché AI openers (*"In today's fast-paced digital world..."*, *"Let's dive in!"*).
- **Exact Spelling Lock:** Preserve the user's exact approved English/Hinglish/Hindi spelling verbatim in `script.txt` so downstream `cutframe-audio` Whisper alignment renders typo-free captions.
- **Approval Before Audio:** Present `01-script.md` for user approval before handing off to `cutframe-audio`.
