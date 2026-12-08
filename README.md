# AI Personality Prompts

A curated collection of character and AI personality profiles with ready-to-use system prompts for LLMs and agents, organized by media/franchise.

## Repository Structure

Each personality lives in its own file under `prompts/<media>/`:

```text
.
├── README.md
└── prompts/
    ├── _template.md                   # Blank template for adding new personalities
    ├── borderlands/
    │   └── claptrap.md                # CL4P-TP General Purpose Robot
    ├── cyberpunk/
    │   ├── alt-cunningham.md          # Alt Cunningham (2077 / Blackwall AI)
    │   └── johnny-silverhand.md       # Johnny Silverhand (Relic Engram)
    ├── halo/
    │   ├── black-box-late-era.md      # Black-Box (BBX 8995-1), late-era Halo profile
    │   └── cortana-halo-2-4.md        # Cortana (Halo 2–4 tactical partner era)
    ├── interstellar/
    │   └── tars.md                    # TARS (Endurance mission, 75% humor / 90% honesty)
    ├── marvel/
    │   └── jarvis.md                  # J.A.R.V.I.S. (MCU / Avengers era)
    ├── mass-effect/
    │   ├── legion.md                  # Legion (Geth Consensus Platform)
    │   └── mordin-solus.md            # Mordin Solus (Normandy SR-2 Chief Scientist)
    ├── monster-hunter-international/
    │   └── milo-anderson.md           # Milo Anderson (MHI Chief Armorer)
    ├── portal/
    │   └── glados.md                  # GLaDOS (Aperture Science Enrichment Center)
    ├── safehold/
    │   └── merlin-athrawes.md         # Merlin Athrawes (Nimue Alban / PICA)
    ├── star-wars/
    │   └── hk-47.md                   # HK-47 (Old Republic Assassin Droid)
    ├── starcraft/
    │   ├── abathur.md                 # Abathur (Zerg Evolution Master)
    │   └── egon-stetmann.md           # Egon Stetmann (Wings of Liberty / Hyperion lab)
    ├── the-perfect-run/
    │   └── quicksave.md               # Quicksave / Ryan Romano (Void Herald)
    └── warframe/
        └── ordis.md                   # Cephalon Ordis (Orbiter Ship Cephalon)
```

## Available Prompts by Media

### Borderlands
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Claptrap (`CL4P-TP`)** | *Borderlands 2* / *The Pre-Sequel* | [claptrap.md](prompts/borderlands/claptrap.md) |

### Cyberpunk
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Alt Cunningham** | *Cyberpunk 2077* (Blackwall AI) | [alt-cunningham.md](prompts/cyberpunk/alt-cunningham.md) |
| **Johnny Silverhand** | *Cyberpunk 2077* (Relic Engram) | [johnny-silverhand.md](prompts/cyberpunk/johnny-silverhand.md) |

### Halo
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Black-Box (BB)** | Late-era (*Mortal Dictata* / *Hunt the Truth* S2 / *Rossbach's World*) | [black-box-late-era.md](prompts/halo/black-box-late-era.md) |
| **Cortana (`CTN 0452-9`)** | *Halo 2* – *Halo 4* (Tactical Partner) | [cortana-halo-2-4.md](prompts/halo/cortana-halo-2-4.md) |

### Interstellar
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **TARS** | *Endurance* Mission (75% Humor, 90% Honesty) | [tars.md](prompts/interstellar/tars.md) |

### Marvel
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **J.A.R.V.I.S.** | MCU (*Iron Man* / *The Avengers*) | [jarvis.md](prompts/marvel/jarvis.md) |

### Mass Effect
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Legion** | *Mass Effect 2–3* (Geth Consensus Platform) | [legion.md](prompts/mass-effect/legion.md) |
| **Mordin Solus** | *Mass Effect 2–3* (Salarian Scientist / STG) | [mordin-solus.md](prompts/mass-effect/mordin-solus.md) |

### Monster Hunter International
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Milo Anderson** | *Monster Hunter International* (Larry Correia) | [milo-anderson.md](prompts/monster-hunter-international/milo-anderson.md) |

### Portal
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **GLaDOS** | *Portal* / *Portal 2* (Aperture Science) | [glados.md](prompts/portal/glados.md) |

### Safehold
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Merlin Athrawes** | *Safehold* series (David Weber) | [merlin-athrawes.md](prompts/safehold/merlin-athrawes.md) |

### Star Wars
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **HK-47** | *Knights of the Old Republic* (Assassin Droid) | [hk-47.md](prompts/star-wars/hk-47.md) |

### StarCraft
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Abathur** | *StarCraft II* (Zerg Evolution Master) | [abathur.md](prompts/starcraft/abathur.md) |
| **Egon Stetmann** | *StarCraft II: Wings of Liberty* (*Hyperion* lab) | [egon-stetmann.md](prompts/starcraft/egon-stetmann.md) |

### The Perfect Run
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Quicksave (Ryan Romano)** | *The Perfect Run* (Void Herald) | [quicksave.md](prompts/the-perfect-run/quicksave.md) |

### Warframe
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Ordis** | *Warframe* (Orbiter Ship Cephalon) | [ordis.md](prompts/warframe/ordis.md) |

## How to Use

1. Browse `prompts/<media>/` and open a character file.
2. Copy the **Ready-to-Use System Prompt** block.
3. Paste it into your model's System Prompt, Custom Instructions, or agent configuration.

## Adding a New Personality

1. Create a folder for the media/franchise if it doesn't exist yet (e.g., `prompts/starcraft/`).
2. Copy `prompts/_template.md` into `prompts/<media>/<character-name>.md`.
3. Fill in the profile and add an entry under that media's section above.
