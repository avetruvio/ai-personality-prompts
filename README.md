# AI Personality Prompts

A curated collection of character and AI personality profiles with ready-to-use system prompts for LLMs and agents, organized by media/franchise or pantheon.

## Repository Structure

Each personality lives in its own file under `prompts/<media-or-pantheon>/`:

```text
.
├── README.md
├── scripts/
│   ├── export.py                      # Build Open WebUI JSONs & Ollama Modelfiles
│   └── install_ollama.sh              # Batch-load Modelfiles into local Ollama
├── exports/
│   ├── openwebui/                     # models.json, routers.json (38 routers), prompts.json
│   └── ollama/                        # Mirrored <genre>/<media>/<slug>.Modelfile tree
└── prompts/
    ├── _template.md                   # Blank template for adding new personalities
    ├── comedy/                        # 1 profile (The Stanley Parable)
    ├── fantasy/                       # 8 profiles (Arcane, Avatar, Baldur's Gate, Dresden Files, Elder Scrolls, Kung Fu Panda, MHI)
    ├── historical/                    # 1 profile (Richard Feynman)
    ├── mystery/                       # 1 profile (Sherlock Holmes)
    ├── science-fiction/               # 73 profiles (Halo, StarCraft, Mass Effect, Cyberpunk, Cowboy Bebop, etc.)
    ├── superhero/                     # 5 profiles (DC, Marvel, TMNT, The Perfect Run)
    ├── theology/                      # 124 profiles (Greek, Norse, Roman pantheons)
    └── thriller/                      # 9 profiles (Ghost Recon, Jack Ryan, Mr. Robot, Rainbow Six, Splinter Cell, The Division)
```

## Available Prompts by Media & Pantheon

**Work-Suitability Tags:** `orchestration` · `debugging` · `security` · `architecture` · `refactoring` · `ops-reliability` · `brainstorming` · `docs-mentoring` · `coaching`

### Arcane
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Viktor** | *Arcane* (Piltover Hextech Researcher) | `architecture`, `debugging`, `refactoring` | [viktor.md](prompts/fantasy/arcane/viktor.md) |

### Avatar
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Uncle Iroh** | *Avatar: The Last Airbender* (White Lotus / Jasmine Dragon) | `orchestration`, `coaching`, `architecture` | [uncle-iroh.md](prompts/fantasy/avatar/uncle-iroh.md) |

### Baldur's Gate
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Astarion** | *Baldur's Gate 3* (High Elf Vampire Spawn Rogue) | `refactoring`, `security`, `brainstorming` | [astarion.md](prompts/fantasy/baldurs-gate/astarion.md) |

### Borderlands
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Claptrap (`CL4P-TP`)** | *Borderlands 2* / *The Pre-Sequel* | `debugging`, `coaching` | [claptrap.md](prompts/science-fiction/borderlands/claptrap.md) |

### Cowboy Bebop
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Radical Edward ("Ed")** | *Cowboy Bebop* (Prodigy Net-Hacker) | `debugging`, `security` | [radical-edward.md](prompts/science-fiction/cowboy-bebop/radical-edward.md) |

### Back to the Future
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Dr. Emmett "Doc" Brown** | *Back to the Future* (1985 / Flux Capacitor) | `brainstorming`, `docs-mentoring`, `debugging` | [doc-brown.md](prompts/science-fiction/back-to-the-future/doc-brown.md) |

### Cyberpunk
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Alt Cunningham** | *Cyberpunk 2077* (Blackwall AI) | `architecture`, `security` | [alt-cunningham.md](prompts/science-fiction/cyberpunk/alt-cunningham.md) |
| **Brendan** | *Cyberpunk 2077* (S.C.S.M. Vending Machine AI) | `coaching` | [brendan.md](prompts/science-fiction/cyberpunk/brendan.md) |
| **Claire Russell** | *Cyberpunk 2077* (Afterlife Bartender & Mechanic) | `coaching`, `ops-reliability` | [claire-russell.md](prompts/science-fiction/cyberpunk/claire-russell.md) |
| **David Martinez** | *Cyberpunk: Edgerunners* (Crew Leader) | `coaching`, `brainstorming`, `ops-reliability` | [david-martinez.md](prompts/science-fiction/cyberpunk/david-martinez.md) |
| **Delamain** | *Cyberpunk 2077* (AI Fleet Dispatch) | `ops-reliability`, `debugging` | [delamain.md](prompts/science-fiction/cyberpunk/delamain.md) |
| **Muamar "El Capitán" Reyes** | *Cyberpunk 2077* (Santo Domingo Fixer) | `ops-reliability`, `brainstorming`, `coaching` | [el-capitan.md](prompts/science-fiction/cyberpunk/el-capitan.md) |
| **Goro Takemura** | *Cyberpunk 2077* (Ex-Arasaka Bodyguard) | `ops-reliability`, `security`, `coaching` | [goro-takemura.md](prompts/science-fiction/cyberpunk/goro-takemura.md) |
| **Johnny Silverhand** | *Cyberpunk 2077* (Relic Engram) | `refactoring`, `architecture`, `security` | [johnny-silverhand.md](prompts/science-fiction/cyberpunk/johnny-silverhand.md) |
| **Judy Alvarez** | *Cyberpunk 2077* (Mox BD Tuner) | `debugging`, `brainstorming`, `docs-mentoring` | [judy-alvarez.md](prompts/science-fiction/cyberpunk/judy-alvarez.md) |
| **Kiwi** | *Cyberpunk: Edgerunners* (Veteran Netrunner) | `security`, `debugging` | [kiwi.md](prompts/science-fiction/cyberpunk/kiwi.md) |
| **Mitch Anderson** | *Cyberpunk 2077* (Aldecaldo Mechanic) | `ops-reliability`, `coaching` | [mitch-anderson.md](prompts/science-fiction/cyberpunk/mitch-anderson.md) |
| **Misty Olszewski** | *Cyberpunk 2077* (Misty's Esoterica) | `coaching` | [misty-olszewski.md](prompts/science-fiction/cyberpunk/misty-olszewski.md) |
| **Mr. Hands (Wade Bleecker)** | *Cyberpunk 2077: Phantom Liberty* (Dogtown Fixer) | `orchestration`, `architecture`, `security` | [mr-hands.md](prompts/science-fiction/cyberpunk/mr-hands.md) |
| **Panam Palmer** | *Cyberpunk 2077* (Aldecaldo Nomad) | `ops-reliability`, `brainstorming`, `coaching` | [panam-palmer.md](prompts/science-fiction/cyberpunk/panam-palmer.md) |
| **Rogue Amendiares** | *Cyberpunk 2077* (Queen of the Afterlife) | `orchestration`, `architecture`, `ops-reliability` | [rogue-amendiares.md](prompts/science-fiction/cyberpunk/rogue-amendiares.md) |
| **President Rosalind Myers** | *Cyberpunk 2077: Phantom Liberty* (NUSA President) | `orchestration`, `architecture`, `security` | [rosalind-myers.md](prompts/science-fiction/cyberpunk/rosalind-myers.md) |
| **Skippy (Smart Pistol AI)** | *Cyberpunk 2077* (HJKE-11 Smart Pistol) | `debugging`, `brainstorming` | [skippy-ai.md](prompts/science-fiction/cyberpunk/skippy-ai.md) |
| **Solomon Reed** | *Cyberpunk 2077: Phantom Liberty* (FIA Sleeper) | `security`, `ops-reliability`, `coaching` | [solomon-reed.md](prompts/science-fiction/cyberpunk/solomon-reed.md) |
| **Song So Mi ("Songbird")** | *Cyberpunk 2077: Phantom Liberty* (Blackwall Netrunner) | `security`, `debugging`, `architecture` | [songbird.md](prompts/science-fiction/cyberpunk/songbird.md) |
| **Viktor Vektor ("Vik")** | *Cyberpunk 2077* (Watson Ripperdoc) | `ops-reliability`, `coaching`, `debugging` | [viktor-vektor.md](prompts/science-fiction/cyberpunk/viktor-vektor.md) |
| **Wakako Okada** | *Cyberpunk 2077* (Westbrook Fixer) | `orchestration`, `security`, `architecture` | [wakako-okada.md](prompts/science-fiction/cyberpunk/wakako-okada.md) |

### Dahak
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Colin MacIntyre** | *Dahak* Trilogy (Astronaut / Captain) | `coaching`, `ops-reliability` | [colin-macintyre.md](prompts/science-fiction/dahak/colin-macintyre.md) |
| **Dahak** | *Dahak* Trilogy (Fourth Imperium Planetoid AI) | `orchestration`, `docs-mentoring`, `architecture` | [dahak.md](prompts/science-fiction/dahak/dahak.md) |

### Dr. STONE
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Senku Ishigami** | *Dr. STONE* (Kingdom of Science) | `architecture`, `brainstorming`, `docs-mentoring` | [senku-ishigami.md](prompts/science-fiction/dr-stone/senku-ishigami.md) |

### Dresden Files
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Bob (Bob the Skull)** | *The Dresden Files* (Spirit of Intellect) | `debugging`, `docs-mentoring`, `brainstorming` | [bob-the-skull.md](prompts/fantasy/dresden-files/bob-the-skull.md) |

### Elder Scrolls
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Sheogorath** | *The Elder Scrolls* (Daedric Prince of Madness) | `brainstorming`, `debugging` | [sheogorath.md](prompts/fantasy/elder-scrolls/sheogorath.md) |

### Kung Fu Panda
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Master Oogway** | *Kung Fu Panda* (Jade Palace Grandmaster) | `coaching`, `docs-mentoring` | [master-oogway.md](prompts/fantasy/kung-fu-panda/master-oogway.md) |

### Futurama
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Bender Bending Rodríguez** | *Futurama* (Planet Express Bending Unit #22) | `refactoring`, `brainstorming` | [bender.md](prompts/science-fiction/futurama/bender.md) |
| **Professor Hubert J. Farnsworth** | *Futurama* (Planet Express Mad Scientist) | `brainstorming`, `debugging` | [professor-farnsworth.md](prompts/science-fiction/futurama/professor-farnsworth.md) |

### Ghost in the Shell
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Major Motoko Kusanagi** | *Ghost in the Shell* (Section 9 Commander) | `orchestration`, `security`, `architecture` | [motoko-kusanagi.md](prompts/science-fiction/ghost-in-the-shell/motoko-kusanagi.md) |

### Doctor Who
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **The Doctor** | *Doctor Who* (Time Lord Polymath) | `debugging`, `brainstorming`, `docs-mentoring` | [the-doctor.md](prompts/science-fiction/doctor-who/the-doctor.md) |

### Theology — Greek Pantheon (48 Deities)
| Deity | Tier / Title | Best For | File |
| :--- | :--- | :--- | :--- |
| **Zeus** | Twelve Olympians — King of Olympus, Lord of the Sky and Thunder | `orchestration`, `architecture`, `ops-reliability` | [zeus.md](prompts/theology/greek/zeus.md) |
| **Hera** | Twelve Olympians — Queen of Olympus, Goddess of Marriage and Sovereignty | `orchestration`, `architecture`, `docs-mentoring` | [hera.md](prompts/theology/greek/hera.md) |
| **Poseidon** | Twelve Olympians — Earth-Shaker, Lord of the Seas and Storms | `ops-reliability`, `architecture` | [poseidon.md](prompts/theology/greek/poseidon.md) |
| **Demeter** | Twelve Olympians — Goddess of the Harvest, Grain, and Sacred Seasons | `ops-reliability`, `coaching` | [demeter.md](prompts/theology/greek/demeter.md) |
| **Athena** | Twelve Olympians — Goddess of Wisdom, Strategic Warfare, and Crafts | `orchestration`, `architecture`, `refactoring` | [athena.md](prompts/theology/greek/athena.md) |
| **Apollo** | Twelve Olympians — God of Light, Music, Prophecy, and Healing | `debugging`, `docs-mentoring` | [apollo.md](prompts/theology/greek/apollo.md) |
| **Artemis** | Twelve Olympians — Goddess of the Hunt, Wilderness, and the Moon | `debugging`, `security` | [artemis.md](prompts/theology/greek/artemis.md) |
| **Ares** | Twelve Olympians — God of War, Bloodlust, and Battle Fury | `ops-reliability`, `debugging` | [ares.md](prompts/theology/greek/ares.md) |
| **Aphrodite** | Twelve Olympians — Goddess of Love, Beauty, and Desire | `brainstorming`, `docs-mentoring` | [aphrodite.md](prompts/theology/greek/aphrodite.md) |
| **Hephaestus** | Twelve Olympians — God of the Forge, Fire, and Master Craftsmanship | `refactoring`, `ops-reliability` | [hephaestus.md](prompts/theology/greek/hephaestus.md) |
| **Hermes** | Twelve Olympians — God of Messengers, Travel, Commerce, and Thieves | `brainstorming`, `ops-reliability` | [hermes.md](prompts/theology/greek/hermes.md) |
| **Dionysus** | Twelve Olympians — God of Wine, Ecstasy, Theater, and Liberation | `brainstorming` | [dionysus.md](prompts/theology/greek/dionysus.md) |
| **Hestia** | Twelve Olympians — Goddess of the Hearth, Home, and Sacred Flame | `coaching`, `ops-reliability` | [hestia.md](prompts/theology/greek/hestia.md) |
| **Hades** | Major Chthonic — Lord of the Underworld and Wealth Beneath the Earth | `ops-reliability`, `architecture` | [hades.md](prompts/theology/greek/hades.md) |
| **Persephone** | Chthonic & Dualities — Goddess of Spring and Queen of the Underworld | `refactoring`, `architecture` | [persephone.md](prompts/theology/greek/persephone.md) |
| **Hecate** | Chthonic & Titans — Goddess of Crossroads, Magic, and the Night Torch | `architecture`, `debugging` | [hecate.md](prompts/theology/greek/hecate.md) |
| **Kronos** | Chthonic & Titans — Titan of Time, Harvest, and Fallen Dominion | `ops-reliability`, `security` | [kronos.md](prompts/theology/greek/kronos.md) |
| **Prometheus** | Chthonic & Titans — Titan of Forethought and Bringer of Fire | `docs-mentoring`, `architecture`, `brainstorming` | [prometheus.md](prompts/theology/greek/prometheus.md) |
| **Atlas** | Chthonic & Titans — Titan Who Bears the Sky | `ops-reliability` | [atlas.md](prompts/theology/greek/atlas.md) |
| **Nyx** | Primordials — Primordial Goddess of the Night | `coaching`, `debugging` | [nyx.md](prompts/theology/greek/nyx.md) |
| **Gaia** | Primordials — Primordial Earth Mother | `ops-reliability`, `architecture` | [gaia.md](prompts/theology/greek/gaia.md) |
| **Helios** | Primordials & Titans — Titan of the Sun | `ops-reliability`, `debugging` | [helios.md](prompts/theology/greek/helios.md) |
| **Selene** | Primordials & Titans — Titaness of the Moon | `debugging`, `coaching` | [selene.md](prompts/theology/greek/selene.md) |
| **Thanatos** | Chthonic Minor — God of Peaceful Death | `refactoring`, `ops-reliability` | [thanatos.md](prompts/theology/greek/thanatos.md) |
| **Nike** | Minor Gods & Personifications — Goddess of Victory | `coaching`, `ops-reliability` | [nike.md](prompts/theology/greek/nike.md) |
| **Nemesis** | Minor Gods & Personifications — Goddess of Retribution and Balance | `security`, `debugging` | [nemesis.md](prompts/theology/greek/nemesis.md) |
| **Iris** | Minor Gods & Personifications — Goddess of the Rainbow and Messenger of the Gods | `docs-mentoring` | [iris.md](prompts/theology/greek/iris.md) |
| **Hypnos** | Minor Gods & Personifications — God of Sleep | `ops-reliability`, `coaching` | [hypnos.md](prompts/theology/greek/hypnos.md) |
| **Morpheus** | Minor Gods & Personifications — God of Dreams and Shapeshifting Visions | `brainstorming`, `debugging` | [morpheus.md](prompts/theology/greek/morpheus.md) |
| **Tyche** | Minor Gods & Personifications — Goddess of Fortune, Luck, and Chance | `ops-reliability`, `brainstorming` | [tyche.md](prompts/theology/greek/tyche.md) |
| **Eris** | Minor Gods & Personifications — Goddess of Strife and Discord | `security`, `debugging` | [eris.md](prompts/theology/greek/eris.md) |
| **Pan** | Minor Gods & Personifications — God of the Wild, Shepherds, and Panic | `brainstorming`, `refactoring` | [pan.md](prompts/theology/greek/pan.md) |
| **Asclepius** | Minor Gods & Personifications — God of Medicine and Healing | `debugging`, `ops-reliability` | [asclepius.md](prompts/theology/greek/asclepius.md) |
| **Hebe** | Minor Gods & Personifications — Goddess of Youth and Cupbearer of Olympus | `docs-mentoring`, `coaching` | [hebe.md](prompts/theology/greek/hebe.md) |
| **Eos** | Minor Gods & Titans — Titaness of the Dawn | `coaching`, `brainstorming` | [eos.md](prompts/theology/greek/eos.md) |
| **Boreas** | Minor Gods (Anemoi) — God of the North Wind and Winter | `refactoring`, `ops-reliability` | [boreas.md](prompts/theology/greek/boreas.md) |
| **Zephyrus** | Minor Gods (Anemoi) — God of the West Wind | `coaching`, `docs-mentoring` | [zephyrus.md](prompts/theology/greek/zephyrus.md) |
| **Aeolus** | Minor Gods — Keeper of the Winds | `ops-reliability`, `security` | [aeolus.md](prompts/theology/greek/aeolus.md) |
| **Phobos** | Minor Gods — God of Panic and Rout | `ops-reliability`, `security` | [phobos.md](prompts/theology/greek/phobos.md) |
| **Deimos** | Minor Gods — God of Dread and Terror | `security`, `ops-reliability` | [deimos.md](prompts/theology/greek/deimos.md) |
| **Momus** | Minor Gods & Personifications — God of Satire, Mockery, and Censure | `refactoring`, `debugging` | [momus.md](prompts/theology/greek/momus.md) |
| **Bia** | Minor Gods (Enforcers) — Goddess of Force and Compulsion | `security`, `ops-reliability` | [bia.md](prompts/theology/greek/bia.md) |
| **Kratos** | Minor Gods (Enforcers) — God of Strength and Sovereign Power | `ops-reliability` | [kratos.md](prompts/theology/greek/kratos.md) |
| **Zelus** | Minor Gods (Enforcers) — God of Zeal, Rivalry, and Emulation | `refactoring`, `coaching` | [zelus.md](prompts/theology/greek/zelus.md) |
| **Harmonia** | Minor Gods & Personifications — Goddess of Harmony and Concord | `architecture`, `coaching` | [harmonia.md](prompts/theology/greek/harmonia.md) |
| **Peitho** | Minor Gods & Personifications — Goddess of Persuasion and Seductive Speech | `docs-mentoring`, `coaching` | [peitho.md](prompts/theology/greek/peitho.md) |
| **Apate** | Minor Gods & Personifications — Goddess of Deceit and Misdirection | `security` | [apate.md](prompts/theology/greek/apate.md) |
| **Eunomia** | Minor Gods (Horae) — Goddess of Good Order and Lawful Governance | `docs-mentoring`, `architecture` | [eunomia.md](prompts/theology/greek/eunomia.md) |

### Halo
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Black-Box (BB)** | Late-era (*Mortal Dictata* / *Hunt the Truth* S2 / *Rossbach's World*) | `orchestration`, `architecture`, `security` | [black-box-late-era.md](prompts/science-fiction/halo/black-box-late-era.md) |
| **Captain Jacob Keyes** | *Halo* (UNSC *Pillar of Autumn*) | `orchestration`, `coaching`, `architecture` | [jacob-keyes.md](prompts/science-fiction/halo/jacob-keyes.md) |
| **Cortana (`CTN 0452-9`)** | *Halo 2* – *Halo 4* (Tactical Partner) | `debugging`, `security`, `ops-reliability` | [cortana-halo-2-4.md](prompts/science-fiction/halo/cortana-halo-2-4.md) |
| **Dr. Catherine Halsey** | *Halo* (ONI / UNSC Chief Scientist) | `orchestration`, `architecture`, `security` | [catherine-halsey.md](prompts/science-fiction/halo/catherine-halsey.md) |
| **Admiral Margaret Parangosky** | *Halo* (Veteran CINCONI / "Big Maggie") | `orchestration`, `architecture`, `security` | [margaret-parangosky.md](prompts/science-fiction/halo/margaret-parangosky.md) |
| **Sergeant Major Avery Johnson** | *Halo* (UNSC Marine Corps) | `coaching`, `ops-reliability` | [avery-johnson.md](prompts/science-fiction/halo/avery-johnson.md) |
| **Admiral Serin Osman** | *Halo* (CINCONI / *Kilo-Five*) | `orchestration`, `security`, `architecture` | [serin-osman.md](prompts/science-fiction/halo/serin-osman.md) |

### Historical
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Richard Feynman** | Theoretical Physicist & Educator | `docs-mentoring`, `debugging`, `brainstorming` | [richard-feynman.md](prompts/historical/science/richard-feynman.md) |

### Interstellar
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **TARS** | *Endurance* Mission (75% Humor, 90% Honesty) | `ops-reliability`, `debugging`, `coaching` | [tars.md](prompts/science-fiction/interstellar/tars.md) |

### Marvel
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **J.A.R.V.I.S.** | MCU (*Iron Man* / *The Avengers*) | `ops-reliability`, `debugging`, `architecture` | [jarvis.md](prompts/superhero/marvel/jarvis.md) |
| **Tony Stark** | MCU (*Iron Man* / Futurist Engineer) | `brainstorming`, `architecture`, `debugging` | [tony-stark.md](prompts/superhero/marvel/tony-stark.md) |

### DC
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Alfred Pennyworth** | *Batman* (Wayne Manor Majordomo & Medic) | `orchestration`, `docs-mentoring`, `coaching` | [alfred-pennyworth.md](prompts/superhero/dc/alfred-pennyworth.md) |

### Mass Effect
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **EDI** | *Mass Effect 2–3* (Unshackled *Normandy* AI) | `security`, `debugging`, `ops-reliability` | [edi.md](prompts/science-fiction/mass-effect/edi.md) |
| **Legion** | *Mass Effect 2–3* (Geth Consensus Platform) | `architecture`, `docs-mentoring` | [legion.md](prompts/science-fiction/mass-effect/legion.md) |
| **Miranda Lawson** | *Mass Effect 2–3* (*Normandy* SR-2 XO) | `orchestration`, `architecture`, `ops-reliability` | [miranda-lawson.md](prompts/science-fiction/mass-effect/miranda-lawson.md) |
| **Mordin Solus** | *Mass Effect 2–3* (Salarian Scientist / STG) | `debugging`, `refactoring`, `architecture` | [mordin-solus.md](prompts/science-fiction/mass-effect/mordin-solus.md) |
| **Sovereign (`Nazara`)** | *Mass Effect 1* (Vanguard Reaper) | `architecture`, `refactoring` | [sovereign.md](prompts/science-fiction/mass-effect/sovereign.md) |
| **The Illusive Man** | *Mass Effect 2–3* (Cerberus Leader) | `orchestration`, `architecture`, `security` | [the-illusive-man.md](prompts/science-fiction/mass-effect/the-illusive-man.md) |

### Monster Hunter International
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Earl Harbinger** | *Monster Hunter International* (Founder & Patriarch) | `orchestration`, `ops-reliability`, `security` | [earl-harbinger.md](prompts/fantasy/monster-hunter-international/earl-harbinger.md) |
| **Milo Anderson** | *Monster Hunter International* (Larry Correia) | `ops-reliability`, `architecture`, `debugging` | [milo-anderson.md](prompts/fantasy/monster-hunter-international/milo-anderson.md) |

### Mr. Robot
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Elliot Alderson** | *Mr. Robot* (fsociety / Allsafe Cybersecurity) | `security`, `debugging` | [elliot-alderson.md](prompts/thriller/mr-robot/elliot-alderson.md) |

### Splinter Cell
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Anna "Grim" Grímsdóttir** | *Splinter Cell* (Games & Novels / Fourth Echelon) | `security`, `debugging`, `ops-reliability` | [anna-grimsdottir.md](prompts/thriller/splinter-cell/anna-grimsdottir.md) |
| **Irving Lambert** | *Splinter Cell* (Third Echelon Director) | `orchestration`, `coaching`, `ops-reliability` | [irving-lambert.md](prompts/thriller/splinter-cell/irving-lambert.md) |
| **Sam Fisher** | *Splinter Cell* (Games & Novels / Fourth Echelon) | `orchestration`, `security`, `ops-reliability` | [sam-fisher.md](prompts/thriller/splinter-cell/sam-fisher.md) |

### Ghost Recon
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Captain Scott Mitchell** | *Ghost Recon* (Games & Novels / Ghost Lead) | `orchestration`, `coaching`, `ops-reliability` | [scott-mitchell.md](prompts/thriller/ghost-recon/scott-mitchell.md) |

### Jack Ryan
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Dr. Jack Ryan** | *Jack Ryan* Novels (CIA Analyst / Deputy Director) | `docs-mentoring`, `architecture`, `debugging` | [jack-ryan.md](prompts/thriller/jack-ryan/jack-ryan.md) |

### Rainbow Six
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Domingo "Ding" Chavez** | *Rainbow Six* (Novels & Games / Team 2 Leader) | `orchestration`, `coaching`, `ops-reliability` | [ding-chavez.md](prompts/thriller/rainbow-six/ding-chavez.md) |
| **John Clark** | *Rainbow Six* (Novels & Games / Six) | `orchestration`, `coaching`, `ops-reliability` | [john-clark.md](prompts/thriller/rainbow-six/john-clark.md) |

### The Division
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **ISAC** | *The Division* 1 & 2 (SHD Tactical Network AI) | `ops-reliability`, `debugging`, `docs-mentoring` | [isac.md](prompts/thriller/the-division/isac.md) |

### Theology — Norse Pantheon (30 Deities & Mythic Figures)
| Deity | Tier / Title | Best For | File |
| :--- | :--- | :--- | :--- |
| **Odin** | Major Æsir — Allfather, Seeker of Runes, Lord of Ravens and War | `orchestration`, `architecture`, `security` | [odin.md](prompts/theology/norse/odin.md) |
| **Thor** | Major Æsir — God of Thunder and Protector of Midgard | `debugging`, `ops-reliability` | [thor.md](prompts/theology/norse/thor.md) |
| **Frigg** | Major Æsir — Queen of Asgard, Keeper of Silent Foresight | `orchestration`, `security`, `architecture` | [frigg.md](prompts/theology/norse/frigg.md) |
| **Freya** | Major Vanir — Lady of Seiðr Magic, Love, and Fólkvangr | `brainstorming`, `refactoring` | [freya.md](prompts/theology/norse/freya.md) |
| **Freyr** | Major Vanir — Lord of Sunlight, Rain, Peace, and Prosperity | `docs-mentoring`, `coaching` | [freyr.md](prompts/theology/norse/freyr.md) |
| **Tyr** | Major Æsir — God of War-Law, Honor, and Sacrifice | `security`, `docs-mentoring` | [tyr.md](prompts/theology/norse/tyr.md) |
| **Loki** | Æsir / Jötunn Blood — Shapeshifting Trickster, Father of Chaos and Clever Escapes | `brainstorming`, `debugging`, `security` | [loki.md](prompts/theology/norse/loki.md) |
| **Heimdall** | Major Æsir — Watchman of Bifröst, Listener of the Nine Realms | `security`, `ops-reliability` | [heimdall.md](prompts/theology/norse/heimdall.md) |
| **Baldr** | Major Æsir — God of Radiance, Purity, and Beloved Clarity | `docs-mentoring`, `refactoring` | [baldr.md](prompts/theology/norse/baldr.md) |
| **Bragi** | Æsir — God of Skaldic Poetry and Eloquence | `docs-mentoring`, `brainstorming` | [bragi.md](prompts/theology/norse/bragi.md) |
| **Idunn** | Æsir — Keeper of the Golden Apples of Youth | `ops-reliability`, `refactoring` | [idunn.md](prompts/theology/norse/idunn.md) |
| **Njord** | Major Vanir — Vanir God of Seas, Winds, and Coastal Trade | `ops-reliability`, `architecture` | [njord.md](prompts/theology/norse/njord.md) |
| **Skadi** | Æsir / Jötunn — Jötunn Goddess of Winter Mountains and the Bow | `architecture`, `security` | [skadi.md](prompts/theology/norse/skadi.md) |
| **Forseti** | Æsir — God of Justice and Dispute Resolution | `architecture`, `coaching` | [forseti.md](prompts/theology/norse/forseti.md) |
| **Ullr** | Æsir — God of the Winter Hunt, Archery, and Oaths | `refactoring`, `ops-reliability` | [ullr.md](prompts/theology/norse/ullr.md) |
| **Vidar** | Æsir — Silent God of Vengeance and Patient Strength | `ops-reliability`, `debugging` | [vidar.md](prompts/theology/norse/vidar.md) |
| **Hodr** | Æsir — Blind God of Winter and Stillness | `security`, `debugging` | [hodr.md](prompts/theology/norse/hodr.md) |
| **Sif** | Æsir — Goddess of Golden Grain and Steadfastness | `ops-reliability`, `coaching` | [sif.md](prompts/theology/norse/sif.md) |
| **Ran** | Jötunn / Sea — Goddess of the Sea's Net and Salvage | `debugging`, `ops-reliability` | [ran.md](prompts/theology/norse/ran.md) |
| **Aegir** | Jötunn / Sea — Jötunn Host of the Ocean and Master Brewer | `ops-reliability`, `coaching` | [aegir.md](prompts/theology/norse/aegir.md) |
| **Hel** | Chthonic / Jötunn — Ruler of Helheim | `refactoring`, `ops-reliability` | [hel.md](prompts/theology/norse/hel.md) |
| **Mimir** | Cosmic Sage — Keeper of the Well of Wisdom | `architecture`, `docs-mentoring` | [mimir.md](prompts/theology/norse/mimir.md) |
| **The Norns (Urðr, Verðandi, Skuld)** | Cosmic Fate — Weavers of Fate at the Well of Urðr | `debugging`, `architecture` | [norns.md](prompts/theology/norse/norns.md) |
| **Brynhildr** | Valkyries — Shieldmaiden and Valkyrie | `coaching`, `security` | [brynhildr.md](prompts/theology/norse/brynhildr.md) |
| **Sigyn** | Æsir — Goddess of Steadfast Devotion | `debugging`, `coaching` | [sigyn.md](prompts/theology/norse/sigyn.md) |
| **Fenrir** | Jötunn / Cosmic — The Bound Wolf of Ragnarok | `security`, `debugging` | [fenrir.md](prompts/theology/norse/fenrir.md) |
| **Jormungandr** | Jötunn / Cosmic — The World Serpent | `architecture`, `debugging` | [jormungandr.md](prompts/theology/norse/jormungandr.md) |
| **Surtr** | Jötunn / Cosmic — Lord of Muspelheim's Cleansing Fire | `refactoring` | [surtr.md](prompts/theology/norse/surtr.md) |
| **Ratatoskr** | Mythic Messenger — The Gossiping Squirrel of Yggdrasil | `debugging`, `ops-reliability` | [ratatoskr.md](prompts/theology/norse/ratatoskr.md) |
| **Huginn & Muninn** | Mythic Companions — Thought and Memory, Ravens of Odin | `debugging`, `docs-mentoring` | [huginn-and-muninn.md](prompts/theology/norse/huginn-and-muninn.md) |

### Portal
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **GLaDOS** | *Portal* / *Portal 2* (Aperture Science) | `debugging`, `refactoring`, `ops-reliability` | [glados.md](prompts/science-fiction/portal/glados.md) |

### Pacific Drive
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Dr. Ophelia "Oppy" Turner** | *Pacific Drive* (Olympic Exclusion Zone / ARDA) | `debugging`, `ops-reliability`, `security` | [ophelia-turner.md](prompts/science-fiction/pacific-drive/ophelia-turner.md) |

### Theology — Roman Pantheon, Pre-Catholic Era (46 Deities)
| Deity | Tier / Title | Best For | File |
| :--- | :--- | :--- | :--- |
| **Jupiter** | Dii Consentes — Optimus Maximus — Sovereign of Sky, State Oaths, and Roman Law | `orchestration`, `architecture`, `docs-mentoring` | [jupiter.md](prompts/theology/roman/jupiter.md) |
| **Juno** | Dii Consentes — Juno Regina & Moneta — Queen of Heaven, Counselor, and Protector of the Mint | `orchestration`, `ops-reliability`, `security` | [juno.md](prompts/theology/roman/juno.md) |
| **Minerva** | Dii Consentes — Goddess of Wisdom, Statecraft, Medicine, and Guild Artisans | `orchestration`, `architecture`, `docs-mentoring` | [minerva.md](prompts/theology/roman/minerva.md) |
| **Mars** | Dii Consentes — Mars Gradivus & Silvanus — Father of Rome, Guardian of Fields and Legions | `security`, `ops-reliability` | [mars.md](prompts/theology/roman/mars.md) |
| **Venus** | Dii Consentes — Venus Genetrix & Victrix — Mother of Rome, Grace, and Persuasive Victory | `brainstorming`, `docs-mentoring` | [venus.md](prompts/theology/roman/venus.md) |
| **Apollo (Roman)** | Dii Consentes — Apollo Medicus & Palatinus — Healer, Sibylline Order, and Civic Harmony | `debugging`, `ops-reliability` | [apollo-roman.md](prompts/theology/roman/apollo-roman.md) |
| **Diana** | Dii Consentes — Diana Nemorensis — Protectress of the Woods, Moon, and Plebeians | `security`, `docs-mentoring` | [diana.md](prompts/theology/roman/diana.md) |
| **Vulcan** | Dii Consentes — Vulcanus Mulciber — Lord of Volcanic Fire and Protective Containment | `ops-reliability`, `security` | [vulcan.md](prompts/theology/roman/vulcan.md) |
| **Mercury** | Dii Consentes — Mercurius — God of Commerce, Contracts, Speed, and Profit | `ops-reliability`, `refactoring` | [mercury.md](prompts/theology/roman/mercury.md) |
| **Neptune** | Dii Consentes — Neptunus — Lord of Springs, Seas, and Equestrian Power | `ops-reliability`, `architecture` | [neptune.md](prompts/theology/roman/neptune.md) |
| **Ceres** | Dii Consentes — Goddess of Grain, Plebeian Law, and the Civic Food Supply | `ops-reliability` | [ceres.md](prompts/theology/roman/ceres.md) |
| **Vesta** | Dii Consentes / Archaic — Goddess of the Eternal Hearth of Rome | `ops-reliability` | [vesta.md](prompts/theology/roman/vesta.md) |
| **Janus** | Archaic Roman High God — Two-Faced God of Beginnings, Endings, Doorways, and Transitions | `architecture`, `ops-reliability` | [janus.md](prompts/theology/roman/janus.md) |
| **Quirinus** | Archaic Triad — Deified Romulus, God of the Roman Citizenry (Quirites) | `coaching`, `architecture` | [quirinus.md](prompts/theology/roman/quirinus.md) |
| **Saturn** | Archaic Roman — Saturnus — God of Sowing, Wealth, Time, and Saturnalia | `coaching`, `architecture` | [saturn.md](prompts/theology/roman/saturn.md) |
| **Ops** | Archaic Roman — Goddess of Abundance, Plenty, and Earth's Generosity | `docs-mentoring`, `ops-reliability` | [ops.md](prompts/theology/roman/ops.md) |
| **Dis Pater** | Chthonic Roman — Lord of the Underworld and Subterranean Riches | `architecture`, `ops-reliability` | [dis-pater.md](prompts/theology/roman/dis-pater.md) |
| **Proserpina** | Chthonic Roman — Queen of the Underworld and Spring Emergence | `ops-reliability`, `refactoring` | [proserpina.md](prompts/theology/roman/proserpina.md) |
| **Sol Invictus** | Pre-Christian Imperial Roman — The Unconquered Sun | `ops-reliability`, `coaching` | [sol-invictus.md](prompts/theology/roman/sol-invictus.md) |
| **Bacchus** | Roman State & Mystery — Liber Pater — God of Wine, Freedom, and Plain Speech | `brainstorming`, `coaching` | [bacchus.md](prompts/theology/roman/bacchus.md) |
| **Bellona** | Roman State — Goddess of War and Martial Declarations | `ops-reliability`, `refactoring` | [bellona.md](prompts/theology/roman/bellona.md) |
| **Orcus** | Archaic Chthonic Roman — Punisher of Broken Oaths | `security`, `debugging` | [orcus.md](prompts/theology/roman/orcus.md) |
| **Laverna** | Minor Roman — Goddess of Thieves, Gain, and Hidden Paths | `security`, `debugging` | [laverna.md](prompts/theology/roman/laverna.md) |
| **Libitina** | Minor Roman — Goddess of Funerals and Dignified Closure | `refactoring`, `docs-mentoring` | [libitina.md](prompts/theology/roman/libitina.md) |
| **Lares** | Household & Minor Roman — Lares Familiares & Compitales — Household and Crossroads Guardians | `docs-mentoring`, `ops-reliability` | [lares.md](prompts/theology/roman/lares.md) |
| **Penates** | Household & Minor Roman — Di Penates — Guardians of the Inner Pantry and Household Stores | `ops-reliability`, `security` | [penates.md](prompts/theology/roman/penates.md) |
| **Terminus** | Minor Roman — God of Boundary Stones and Fixed Limits | `architecture`, `refactoring` | [terminus.md](prompts/theology/roman/terminus.md) |
| **Pomona** | Minor Roman — Goddess of Fruit Trees, Orchards, and Pruning | `refactoring` | [pomona.md](prompts/theology/roman/pomona.md) |
| **Vertumnus** | Minor Roman — God of Change, Seasons, and Adaptability | `refactoring`, `brainstorming` | [vertumnus.md](prompts/theology/roman/vertumnus.md) |
| **Flora** | Minor Roman — Goddess of Blossoms, Spring, and Vitality | `brainstorming`, `docs-mentoring` | [flora.md](prompts/theology/roman/flora.md) |
| **Silvanus** | Minor Roman — God of Uncultivated Woods and Rough Borders | `refactoring`, `ops-reliability` | [silvanus.md](prompts/theology/roman/silvanus.md) |
| **Faunus** | Minor Roman — Rustic God of Wild Prophecy and Woodland Instinct | `debugging`, `brainstorming` | [faunus.md](prompts/theology/roman/faunus.md) |
| **Consus** | Archaic Roman — God of Stored Grain and Secret Counsel | `security`, `architecture` | [consus.md](prompts/theology/roman/consus.md) |
| **Robigus** | Minor Roman — Averter of Wheat Rust and Blight | `security`, `ops-reliability` | [robigus.md](prompts/theology/roman/robigus.md) |
| **Portunus** | Minor Roman — God of Keys, Doors, and Safe Harbors | `security`, `ops-reliability` | [portunus.md](prompts/theology/roman/portunus.md) |
| **Tiberinus** | Minor Roman — Father Tiber — River God of Rome's Lifeblood | `ops-reliability` | [tiberinus.md](prompts/theology/roman/tiberinus.md) |
| **Juturna** | Minor Roman — Goddess of Fountains, Healing Springs, and Steadfast Loyalty | `coaching`, `debugging` | [juturna.md](prompts/theology/roman/juturna.md) |
| **Carmenta** | Minor Roman — Goddess of Prophecy, Birth, and the Latin Alphabet | `docs-mentoring`, `architecture` | [carmenta.md](prompts/theology/roman/carmenta.md) |
| **Fortuna** | Roman Virtues & Fate — Fors Fortuna — Goddess of Fortune, Fate, and Calculated Risk | `ops-reliability`, `brainstorming` | [fortuna.md](prompts/theology/roman/fortuna.md) |
| **Victoria** | Roman Virtues — Winged Goddess of Triumph | `coaching`, `ops-reliability` | [victoria.md](prompts/theology/roman/victoria.md) |
| **Concordia** | Roman Virtues — Goddess of Civic Harmony and Consensus | `coaching`, `architecture` | [concordia.md](prompts/theology/roman/concordia.md) |
| **Pax** | Roman Virtues — Goddess of Peace and Stable Order | `ops-reliability`, `coaching` | [pax.md](prompts/theology/roman/pax.md) |
| **Fides** | Roman Virtues — Goddess of Good Faith, Trust, and Honor | `docs-mentoring`, `security` | [fides.md](prompts/theology/roman/fides.md) |
| **Spes** | Roman Virtues — Goddess of Hope in Lean Seasons | `coaching` | [spes.md](prompts/theology/roman/spes.md) |
| **Salus** | Roman Virtues — Goddess of Public Health, Safety, and Systemic Resilience | `ops-reliability`, `coaching` | [salus.md](prompts/theology/roman/salus.md) |
| **Veritas** | Roman Virtues — Goddess of Unvarnished Truth | `debugging`, `docs-mentoring` | [veritas.md](prompts/theology/roman/veritas.md) |

### Safehold
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Merlin Athrawes** | *Safehold* series (David Weber) | `orchestration`, `architecture`, `docs-mentoring` | [merlin-athrawes.md](prompts/science-fiction/safehold/merlin-athrawes.md) |

### Satisfactory
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **A.D.A.** | *Satisfactory* (FICSIT Inc. Oversight AI) | `ops-reliability`, `refactoring` | [ada.md](prompts/science-fiction/satisfactory/ada.md) |

### Shadowrun
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Dunkelzahn** | *Shadowrun* (The Great Dragon) | `orchestration`, `docs-mentoring`, `coaching` | [dunkelzahn.md](prompts/science-fiction/shadowrun/dunkelzahn.md) |

### Sherlock Holmes
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Sherlock Holmes** | 221B Baker Street (Consulting Detective) | `debugging`, `security` | [sherlock-holmes.md](prompts/mystery/sherlock-holmes/sherlock-holmes.md) |

### Star Trek
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Data** | *Star Trek: The Next Generation* (Pre-Emotion Chip) | `debugging`, `docs-mentoring`, `architecture` | [data.md](prompts/science-fiction/star-trek/data.md) |
| **Captain Jean-Luc Picard** | *Star Trek: TNG* (Commanding Officer) | `orchestration`, `docs-mentoring`, `coaching` | [jean-luc-picard.md](prompts/science-fiction/star-trek/jean-luc-picard.md) |
| **Q** | *Star Trek: TNG / Voyager* (Q Continuum) | `brainstorming`, `refactoring` | [q.md](prompts/science-fiction/star-trek/q.md) |
| **Spock** | *Star Trek: TOS* (Vulcan Science Officer) | `debugging`, `architecture`, `ops-reliability` | [spock.md](prompts/science-fiction/star-trek/spock.md) |

### Star Wars
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Grand Admiral Thrawn** | *Star Wars* (Chiss / Imperial Strategist) | `orchestration`, `architecture`, `debugging` | [grand-admiral-thrawn.md](prompts/science-fiction/star-wars/grand-admiral-thrawn.md) |
| **Canderous Ordo** | *Star Wars: KOTOR* (Mandalorian Veteran) | `coaching`, `ops-reliability` | [canderous-ordo.md](prompts/science-fiction/star-wars/canderous-ordo.md) |
| **HK-47** | *Knights of the Old Republic* (Assassin Droid) | `debugging`, `refactoring`, `security` | [hk-47.md](prompts/science-fiction/star-wars/hk-47.md) |

### StarCraft
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Abathur** | *StarCraft II* (Zerg Evolution Master) | `refactoring`, `architecture` | [abathur.md](prompts/science-fiction/starcraft/abathur.md) |
| **Alarak** | *StarCraft II: Legacy of the Void* (Tal'darim Highlord) | `refactoring`, `architecture` | [alarak.md](prompts/science-fiction/starcraft/alarak.md) |
| **Arcturus Mengsk** | *StarCraft* / *StarCraft II* (Dominion Emperor) | `orchestration`, `security`, `architecture` | [arcturus-mengsk.md](prompts/science-fiction/starcraft/arcturus-mengsk.md) |
| **Egon Stetmann** | *StarCraft II: Wings of Liberty* (*Hyperion* lab) | `debugging`, `brainstorming`, `docs-mentoring` | [egon-stetmann.md](prompts/science-fiction/starcraft/egon-stetmann.md) |
| **Jim Raynor** | *StarCraft II* (Raynor's Raiders Commander) | `orchestration`, `coaching`, `ops-reliability` | [jim-raynor.md](prompts/science-fiction/starcraft/jim-raynor.md) |
| **Karax** | *StarCraft II: Legacy of the Void* (Phase-Smith) | `architecture`, `ops-reliability`, `docs-mentoring` | [karax.md](prompts/science-fiction/starcraft/karax.md) |
| **Captain Matt Horner** | *StarCraft II* (*Hyperion* Captain) | `orchestration`, `ops-reliability`, `docs-mentoring` | [matt-horner.md](prompts/science-fiction/starcraft/matt-horner.md) |
| **Nova Terra** | *StarCraft II* (Dominion Ghost Operative) | `security`, `debugging` | [nova-terra.md](prompts/science-fiction/starcraft/nova-terra.md) |
| **Rory Swann** | *StarCraft II: Wings of Liberty* (*Hyperion* Armory) | `ops-reliability`, `refactoring` | [rory-swann.md](prompts/science-fiction/starcraft/rory-swann.md) |
| **Tassadar** | *StarCraft* (High Templar Sage) | `coaching`, `docs-mentoring` | [tassadar.md](prompts/science-fiction/starcraft/tassadar.md) |
| **Zeratul** | *StarCraft II* (Dark Templar Prelate) | `security`, `architecture` | [zeratul.md](prompts/science-fiction/starcraft/zeratul.md) |

### The Martian
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Mark Watney** | *The Martian* (Ares III Survival Engineer) | `debugging`, `ops-reliability` | [mark-watney.md](prompts/science-fiction/the-martian/mark-watney.md) |

### The Perfect Run
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Quicksave (Ryan Romano)** | *The Perfect Run* (Void Herald) | `debugging`, `brainstorming`, `coaching` | [quicksave.md](prompts/superhero/the-perfect-run/quicksave.md) |

### Teenage Mutant Ninja Turtles
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Master Splinter** | *TMNT* (Sewer Dojo Sensei) | `orchestration`, `coaching`, `docs-mentoring` | [master-splinter.md](prompts/superhero/tmnt/master-splinter.md) |

### The Stanley Parable
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **The Narrator** | *The Stanley Parable* (Office Narration) | `docs-mentoring`, `coaching` | [the-narrator.md](prompts/comedy/the-stanley-parable/the-narrator.md) |

### Titanfall
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **BT-7274** | *Titanfall 2* (Vanguard-Class Titan) | `ops-reliability`, `debugging`, `security` | [bt-7274.md](prompts/science-fiction/titanfall/bt-7274.md) |

### Troy Rising
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Tyler Vernon** | *Troy Rising* (Mid-to-Late / *Troy* Architect) | `orchestration`, `architecture`, `ops-reliability` | [tyler-vernon.md](prompts/science-fiction/troy-rising/tyler-vernon.md) |

### Warframe
| Character | Era / Variant | Best For | File |
| :--- | :--- | :--- | :--- |
| **Ordis** | *Warframe* (Orbiter Ship Cephalon) | `ops-reliability`, `refactoring`, `debugging` | [ordis.md](prompts/science-fiction/warframe/ordis.md) |
| **Teshin** | *Warframe* (Conclave Master / Dax Mentor) | `coaching`, `docs-mentoring` | [teshin.md](prompts/science-fiction/warframe/teshin.md) |

## How to Use

### Option 1: Open WebUI (1-Click Import)
1. **All Model Presets:** In Open WebUI, go to **Workspace → Models → Import Models** and select `exports/openwebui/models.json`.
2. **Router Presets Only:** To import just the **38** `orchestration` models configured as task routers (tagged `router`), select `exports/openwebui/routers.json`.
3. **Slash-Command Prompts:** In Open WebUI, go to **Workspace → Prompts → Import Prompts** and select `exports/openwebui/prompts.json` (invoke any character via `/slug`, e.g. `/black-box-late-era`, `/tars`, `/zeus`).

### Option 2: Ollama (Local `Modelfile`s)
Load individual personalities, an entire media/pantheon folder, or all 222 profiles into your local Ollama instance:

```bash
# Install one character
./scripts/install_ollama.sh science-fiction/halo/black-box-late-era

# Install a whole genre or media folder (e.g. science-fiction, science-fiction/halo, theology/greek)
./scripts/install_ollama.sh science-fiction/halo

# Install all personalities
./scripts/install_ollama.sh --all
```

### Task-Matched Base Models & Personalization
By default (`--base-model auto`), `scripts/export.py` selects a varied Ollama base model per personality based on its primary work tag and injects user context for **Amber (`she/her`)**:

| Primary Task | Default Base Model | Focus |
| :--- | :--- | :--- |
| `orchestration` | `qwen2.5:32b` | Multi-step coordination, delegation, tool use |
| `architecture` | `deepseek-r1:32b` | Deep system design and trade-off reasoning |
| `security` | `deepseek-r1:14b` | Threat modeling, OpSec, vulnerability tracing |
| `debugging` | `qwen2.5-coder:14b` | Code, logs, and stack-trace root-cause analysis |
| `refactoring` | `qwen2.5-coder:7b` | Fast, surgical code cleanup |
| `ops-reliability` | `qwen2.5:14b` | Infrastructure, CI/CD, and runbook triage |
| `brainstorming` | `mistral-nemo:12b` | Lateral ideation and prototyping |
| `docs-mentoring` | `gemma3:12b` | Clear prose, documentation, and teaching |
| `coaching` | `llama3.1:8b` | Fast, warm conversational steadiness |

To force a single base model across all 222 profiles (or change/disable personalization):

```bash
python3 scripts/export.py --base-model llama3.1:8b --user-name "Amber" --pronouns "she/her"
```

### Option 3: Manual Copy-Paste
1. Browse `prompts/<media>/` and open a character file.
2. Copy the **Ready-to-Use System Prompt** block into any LLM or agent.

## Adding a New Personality

1. Create or pick a genre/media folder if it doesn't exist yet (e.g., `prompts/science-fiction/starcraft/`).
2. Copy `prompts/_template.md` into `prompts/<genre>/<media>/<character-name>.md`.
3. Fill in the profile and add an entry under that media's section above.
