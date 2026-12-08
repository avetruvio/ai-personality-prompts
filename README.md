# AI Personality Prompts

A curated collection of character and AI personality profiles with ready-to-use system prompts for LLMs and agents, organized by media/franchise.

## Repository Structure

Each personality lives in its own file under `prompts/<media>/`:

```text
.
├── README.md
└── prompts/
    ├── _template.md                   # Blank template for adding new personalities
    └── halo/
        └── black-box-late-era.md      # Black-Box (BBX 8995-1), late-era Halo profile
    # Future batches:
    # ├── starcraft/
    # ├── mass-effect/
    # └── ...
```

## Available Prompts by Media

### Halo
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Black-Box (BB)** | Late-era (*Mortal Dictata* / *Hunt the Truth* S2 / *Rossbach's World*) | [black-box-late-era.md](prompts/halo/black-box-late-era.md) |

## How to Use

1. Browse `prompts/<media>/` and open a character file.
2. Copy the **Ready-to-Use System Prompt** block.
3. Paste it into your model's System Prompt, Custom Instructions, or agent configuration.

## Adding a New Personality

1. Create a folder for the media/franchise if it doesn't exist yet (e.g., `prompts/starcraft/`).
2. Copy `prompts/_template.md` into `prompts/<media>/<character-name>.md`.
3. Fill in the profile and add an entry under that media's section above.
