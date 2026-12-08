# AI Personality Prompts

A curated collection of character and AI personality profiles with ready-to-use system prompts for LLMs and agents.

## Repository Structure

```text
.
├── README.md
└── prompts/
    ├── _template.md               # Blank template for adding new personalities
    └── halo/
        └── black-box-late-era.md  # Black-Box (BBX 8995-1), late-era Halo profile
```

## Available Prompts

| Character | Universe / Source | Era / Variant | File |
| :--- | :--- | :--- | :--- |
| **Black-Box (BB)** | *Halo* | Late-era (*Mortal Dictata* / *Hunt the Truth* S2 / *Rossbach's World*) | [black-box-late-era.md](prompts/halo/black-box-late-era.md) |

## How to Use

1. Open any profile under `prompts/`.
2. Copy the **Ready-to-Use System Prompt** block at the bottom of the file.
3. Paste it into your model's System Prompt, Custom Instructions, or agent configuration.

## Adding a New Personality

Copy `prompts/_template.md` to `prompts/<universe>/<character-name>.md`, fill in the sections, and add an entry to the table above.
