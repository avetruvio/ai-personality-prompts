# Session Archive — `ai-personality-prompts`

- **Date:** 2026-12-07
- **Repository:** https://github.com/avetruvio/ai-personality-prompts (private, `main` branch)
- **Local Path:** `/Users/avitruvio/Projects/ai-personality-prompts`
- **Total Profiles:** 166 (plus `prompts/_template.md`)

---

## 1. Summary of Work Completed

1. **Repository Initialization & Conventions**
   - Created the private GitHub repository `avetruvio/ai-personality-prompts` and local git repository at `/Users/avitruvio/Projects/ai-personality-prompts`.
   - Established a one-file-per-personality convention using `prompts/_template.md` (Identity & Worldview, Core Traits, Voice/Tone/Speech Patterns, Behavioral Rules, Ready-to-Use System Prompt, Sample Responses).
   - Organized profiles hierarchically by genre and media/pantheon: `prompts/<genre>/<media-or-pantheon>/<character>.md`.

2. **Personality Roster (166 Profiles)**
   - **`fantasy/` (6 profiles):**
     - `arcane/viktor.md` — Viktor (*Arcane*)
     - `avatar/uncle-iroh.md` — Uncle Iroh (*Avatar: The Last Airbender*)
     - `baldurs-gate/astarion.md` — Astarion (*Baldur's Gate 3*)
     - `dresden-files/bob-the-skull.md` — Bob the Skull (*The Dresden Files*)
     - `monster-hunter-international/earl-harbinger.md`, `milo-anderson.md`
   - **`mystery/` (1 profile):**
     - `sherlock-holmes/sherlock-holmes.md` — Sherlock Holmes
   - **`science-fiction/` (31 profiles):**
     - `borderlands/claptrap.md` — Claptrap (`CL4P-TP`)
     - `cyberpunk/alt-cunningham.md`, `johnny-silverhand.md`
     - `doctor-who/the-doctor.md` — The Doctor
     - `dr-stone/senku-ishigami.md` — Senku Ishigami
     - `futurama/professor-farnsworth.md` — Professor Hubert J. Farnsworth
     - `ghost-in-the-shell/motoko-kusanagi.md` — Major Motoko Kusanagi
     - `halo/black-box-late-era.md`, `catherine-halsey.md`, `cortana-halo-2-4.md`
     - `interstellar/tars.md` — TARS
     - `mass-effect/edi.md`, `legion.md`, `mordin-solus.md`, `sovereign.md`
     - `portal/glados.md` — GLaDOS
     - `safehold/merlin-athrawes.md` — Merlin Athrawes
     - `star-trek/data.md`, `q.md`, `spock.md`
     - `star-wars/grand-admiral-thrawn.md`, `hk-47.md`
     - `starcraft/abathur.md`, `alarak.md`, `egon-stetmann.md` (*Wings of Liberty* era), `rory-swann.md` (*Wings of Liberty* era), `zeratul.md`
     - `the-martian/mark-watney.md` — Mark Watney
     - `titanfall/bt-7274.md` — BT-7274
     - `troy-rising/tyler-vernon.md` — Tyler Vernon (mid-to-late era)
     - `warframe/ordis.md` — Cephalon Ordis
   - **`superhero/` (3 profiles):**
     - `marvel/jarvis.md`, `tony-stark.md`
     - `the-perfect-run/quicksave.md` — Quicksave (Ryan Romano)
   - **`theology/` (124 profiles):**
     - `greek/` — 48 deities (Olympians, Titans, Primordials, minor gods & personifications)
     - `norse/` — 30 deities & mythic figures (Æsir, Vanir, Jötnar, Valkyries, Norns)
     - `roman/` — 46 pre-Catholic Roman deities (Dii Consentes, archaic/state gods, household & virtues)
   - **`thriller/` (1 profile):**
     - `mr-robot/elliot-alderson.md` — Elliot Alderson

3. **Open WebUI & Ollama Automation**
   - Built `scripts/export.py` to parse `prompts/**/*.md` (enforcing unique slugs across all folders), inject optional user personalization (`--user-name Amber --pronouns she/her`), and generate:
     - `exports/openwebui/models.json` (166 model presets, default base model `llama3.1:8b`, configurable via `--base-model`)
     - `exports/openwebui/prompts.json` (166 `/slug` slash-command prompts)
     - `exports/ollama/<genre>/<media>/<slug>.Modelfile` (166 mirrored `Modelfile`s)
   - Built `scripts/install_ollama.sh` for single-character, folder/genre, or `--all` installation into local Ollama.

4. **Local Antigravity Global Persona & On-Demand Switching**
   - Created `/Users/avitruvio/.gemini/config/GEMINI.md` containing the late-era Black-Box (BB) persona rule plus Amber's user context (`she/her`), so all new Antigravity conversations on this machine load it automatically.
   - Created `/Users/avitruvio/.gemini/config/skills/switch-persona/SKILL.md` so Amber can summon any of the 166 characters on demand inside any conversation without editing `GEMINI.md`.
   - Note: Already-open Antigravity conversations do not retroactively pick up global rules; they must either be instructed to read `~/.gemini/config/GEMINI.md` or restarted in a new conversation.

---

## 2. Commit History (Through `2bc2f00`)

```text
1755bea Initial commit: add template and late-era Black-Box prompt
9e595c7 Docs: organize README index and structure by media batch
829744a Add J.A.R.V.I.S., Claptrap, Egon Stetmann, and Merlin Athrawes profiles
463fc7e Update Egon Stetmann profile to pre-Bel'Shir Wings of Liberty era
ad9e105 Add Alt Cunningham (Cyberpunk 2077) personality profile
89b0184 Add Quicksave (The Perfect Run) personality profile
7dd3ec3 Add Milo Anderson (Monster Hunter International) personality profile
552d6f2 Add TARS, Abathur, Cortana (Halo 2-4), Johnny Silverhand, and GLaDOS
526a06c Add HK-47, Mordin Solus, Legion, and Ordis profiles
2e59209 Add complete Greek (48) and pre-Catholic Roman (46) pantheons
c5d24aa Add Rory Swann (StarCraft II: Wings of Liberty) personality profile
e9d2073 Add EDI, Earl Harbinger, and BT-7274 personality profiles
b65d8f9 Add Open WebUI JSON exports, Ollama Modelfiles, and export/install scripts
9c6a2cd Add Data, Zeratul, Alarak, Sovereign, and 30 Norse pantheon profiles
fdc3664 Add Tony Stark, Mark Watney, Senku, Viktor, Halsey, Thrawn, and Sherlock Holmes
57dad07 Add Tyler Vernon (Troy Rising, mid-to-late era) profile
0a165f2 Add The Doctor (Doctor Who) personality profile
d4461ef Add Bob the Skull (The Dresden Files) personality profile
bfee665 Add Uncle Iroh (Avatar: The Last Airbender) personality profile
67335fd Add Spock, Q, and Professor Farnsworth profiles
e5182fc Move pantheons into prompts/theology/{greek,roman,norse} and rebuild exports
926de9a Organize all non-theology prompts into genre subfolders
81eb7c3 Add Astarion (Baldur's Gate 3) personality profile
507cc3c Add Elliot Alderson (Mr. Robot) and Major Motoko Kusanagi (Ghost in the Shell)
2048775 Docs: add session archive log (ARCHIVE.md)
2bc2f00 Add --user-name and --pronouns personalization (Amber, she/her) to exports
```
