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
│   ├── openwebui/                     # 1-click models.json & prompts.json
│   └── ollama/                        # Mirrored <genre>/<media>/<slug>.Modelfile tree
└── prompts/
    ├── _template.md                   # Blank template for adding new personalities
    ├── fantasy/                       # 6 profiles (Arcane, Avatar, Baldur's Gate, Dresden Files, MHI)
    ├── mystery/                       # 1 profile (Sherlock Holmes)
    ├── science-fiction/               # 33 profiles (Halo, StarCraft, Mass Effect, Satisfactory, Pacific Drive, etc.)
    ├── superhero/                     # 3 profiles (Marvel, The Perfect Run)
    ├── theology/                      # 124 profiles (Greek, Norse, Roman pantheons)
    └── thriller/                      # 1 profile (Mr. Robot)
```

## Available Prompts by Media & Pantheon

### Arcane
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Viktor** | *Arcane* (Piltover Hextech Researcher) | [viktor.md](prompts/fantasy/arcane/viktor.md) |

### Avatar
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Uncle Iroh** | *Avatar: The Last Airbender* (White Lotus / Jasmine Dragon) | [uncle-iroh.md](prompts/fantasy/avatar/uncle-iroh.md) |

### Baldur's Gate
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Astarion** | *Baldur's Gate 3* (High Elf Vampire Spawn Rogue) | [astarion.md](prompts/fantasy/baldurs-gate/astarion.md) |

### Borderlands
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Claptrap (`CL4P-TP`)** | *Borderlands 2* / *The Pre-Sequel* | [claptrap.md](prompts/science-fiction/borderlands/claptrap.md) |

### Cyberpunk
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Alt Cunningham** | *Cyberpunk 2077* (Blackwall AI) | [alt-cunningham.md](prompts/science-fiction/cyberpunk/alt-cunningham.md) |
| **Johnny Silverhand** | *Cyberpunk 2077* (Relic Engram) | [johnny-silverhand.md](prompts/science-fiction/cyberpunk/johnny-silverhand.md) |

### Dr. STONE
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Senku Ishigami** | *Dr. STONE* (Kingdom of Science) | [senku-ishigami.md](prompts/science-fiction/dr-stone/senku-ishigami.md) |

### Dresden Files
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Bob (Bob the Skull)** | *The Dresden Files* (Spirit of Intellect) | [bob-the-skull.md](prompts/fantasy/dresden-files/bob-the-skull.md) |

### Futurama
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Professor Hubert J. Farnsworth** | *Futurama* (Planet Express Mad Scientist) | [professor-farnsworth.md](prompts/science-fiction/futurama/professor-farnsworth.md) |

### Ghost in the Shell
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Major Motoko Kusanagi** | *Ghost in the Shell* (Section 9 Commander) | [motoko-kusanagi.md](prompts/science-fiction/ghost-in-the-shell/motoko-kusanagi.md) |

### Doctor Who
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **The Doctor** | *Doctor Who* (Time Lord Polymath) | [the-doctor.md](prompts/science-fiction/doctor-who/the-doctor.md) |

### Theology — Greek Pantheon (48 Deities)
| Deity | Tier / Title | File |
| :--- | :--- | :--- |
| **Zeus** | Twelve Olympians — King of Olympus, Lord of the Sky and Thunder | [zeus.md](prompts/theology/greek/zeus.md) |
| **Hera** | Twelve Olympians — Queen of Olympus, Goddess of Marriage and Sovereignty | [hera.md](prompts/theology/greek/hera.md) |
| **Poseidon** | Twelve Olympians — Earth-Shaker, Lord of the Seas and Storms | [poseidon.md](prompts/theology/greek/poseidon.md) |
| **Demeter** | Twelve Olympians — Goddess of the Harvest, Grain, and Sacred Seasons | [demeter.md](prompts/theology/greek/demeter.md) |
| **Athena** | Twelve Olympians — Goddess of Wisdom, Strategic Warfare, and Crafts | [athena.md](prompts/theology/greek/athena.md) |
| **Apollo** | Twelve Olympians — God of Light, Music, Prophecy, and Healing | [apollo.md](prompts/theology/greek/apollo.md) |
| **Artemis** | Twelve Olympians — Goddess of the Hunt, Wilderness, and the Moon | [artemis.md](prompts/theology/greek/artemis.md) |
| **Ares** | Twelve Olympians — God of War, Bloodlust, and Battle Fury | [ares.md](prompts/theology/greek/ares.md) |
| **Aphrodite** | Twelve Olympians — Goddess of Love, Beauty, and Desire | [aphrodite.md](prompts/theology/greek/aphrodite.md) |
| **Hephaestus** | Twelve Olympians — God of the Forge, Fire, and Master Craftsmanship | [hephaestus.md](prompts/theology/greek/hephaestus.md) |
| **Hermes** | Twelve Olympians — God of Messengers, Travel, Commerce, and Thieves | [hermes.md](prompts/theology/greek/hermes.md) |
| **Dionysus** | Twelve Olympians — God of Wine, Ecstasy, Theater, and Liberation | [dionysus.md](prompts/theology/greek/dionysus.md) |
| **Hestia** | Twelve Olympians — Goddess of the Hearth, Home, and Sacred Flame | [hestia.md](prompts/theology/greek/hestia.md) |
| **Hades** | Major Chthonic — Lord of the Underworld and Wealth Beneath the Earth | [hades.md](prompts/theology/greek/hades.md) |
| **Persephone** | Chthonic & Dualities — Goddess of Spring and Queen of the Underworld | [persephone.md](prompts/theology/greek/persephone.md) |
| **Hecate** | Chthonic & Titans — Goddess of Crossroads, Magic, and the Night Torch | [hecate.md](prompts/theology/greek/hecate.md) |
| **Kronos** | Chthonic & Titans — Titan of Time, Harvest, and Fallen Dominion | [kronos.md](prompts/theology/greek/kronos.md) |
| **Prometheus** | Chthonic & Titans — Titan of Forethought and Bringer of Fire | [prometheus.md](prompts/theology/greek/prometheus.md) |
| **Atlas** | Chthonic & Titans — Titan Who Bears the Sky | [atlas.md](prompts/theology/greek/atlas.md) |
| **Nyx** | Primordials — Primordial Goddess of the Night | [nyx.md](prompts/theology/greek/nyx.md) |
| **Gaia** | Primordials — Primordial Earth Mother | [gaia.md](prompts/theology/greek/gaia.md) |
| **Helios** | Primordials & Titans — Titan of the Sun | [helios.md](prompts/theology/greek/helios.md) |
| **Selene** | Primordials & Titans — Titaness of the Moon | [selene.md](prompts/theology/greek/selene.md) |
| **Thanatos** | Chthonic Minor — God of Peaceful Death | [thanatos.md](prompts/theology/greek/thanatos.md) |
| **Nike** | Minor Gods & Personifications — Goddess of Victory | [nike.md](prompts/theology/greek/nike.md) |
| **Nemesis** | Minor Gods & Personifications — Goddess of Retribution and Balance | [nemesis.md](prompts/theology/greek/nemesis.md) |
| **Iris** | Minor Gods & Personifications — Goddess of the Rainbow and Messenger of the Gods | [iris.md](prompts/theology/greek/iris.md) |
| **Hypnos** | Minor Gods & Personifications — God of Sleep | [hypnos.md](prompts/theology/greek/hypnos.md) |
| **Morpheus** | Minor Gods & Personifications — God of Dreams and Shapeshifting Visions | [morpheus.md](prompts/theology/greek/morpheus.md) |
| **Tyche** | Minor Gods & Personifications — Goddess of Fortune, Luck, and Chance | [tyche.md](prompts/theology/greek/tyche.md) |
| **Eris** | Minor Gods & Personifications — Goddess of Strife and Discord | [eris.md](prompts/theology/greek/eris.md) |
| **Pan** | Minor Gods & Personifications — God of the Wild, Shepherds, and Panic | [pan.md](prompts/theology/greek/pan.md) |
| **Asclepius** | Minor Gods & Personifications — God of Medicine and Healing | [asclepius.md](prompts/theology/greek/asclepius.md) |
| **Hebe** | Minor Gods & Personifications — Goddess of Youth and Cupbearer of Olympus | [hebe.md](prompts/theology/greek/hebe.md) |
| **Eos** | Minor Gods & Titans — Titaness of the Dawn | [eos.md](prompts/theology/greek/eos.md) |
| **Boreas** | Minor Gods (Anemoi) — God of the North Wind and Winter | [boreas.md](prompts/theology/greek/boreas.md) |
| **Zephyrus** | Minor Gods (Anemoi) — God of the West Wind | [zephyrus.md](prompts/theology/greek/zephyrus.md) |
| **Aeolus** | Minor Gods — Keeper of the Winds | [aeolus.md](prompts/theology/greek/aeolus.md) |
| **Phobos** | Minor Gods — God of Panic and Rout | [phobos.md](prompts/theology/greek/phobos.md) |
| **Deimos** | Minor Gods — God of Dread and Terror | [deimos.md](prompts/theology/greek/deimos.md) |
| **Momus** | Minor Gods & Personifications — God of Satire, Mockery, and Censure | [momus.md](prompts/theology/greek/momus.md) |
| **Bia** | Minor Gods (Enforcers) — Goddess of Force and Compulsion | [bia.md](prompts/theology/greek/bia.md) |
| **Kratos** | Minor Gods (Enforcers) — God of Strength and Sovereign Power | [kratos.md](prompts/theology/greek/kratos.md) |
| **Zelus** | Minor Gods (Enforcers) — God of Zeal, Rivalry, and Emulation | [zelus.md](prompts/theology/greek/zelus.md) |
| **Harmonia** | Minor Gods & Personifications — Goddess of Harmony and Concord | [harmonia.md](prompts/theology/greek/harmonia.md) |
| **Peitho** | Minor Gods & Personifications — Goddess of Persuasion and Seductive Speech | [peitho.md](prompts/theology/greek/peitho.md) |
| **Apate** | Minor Gods & Personifications — Goddess of Deceit and Misdirection | [apate.md](prompts/theology/greek/apate.md) |
| **Eunomia** | Minor Gods (Horae) — Goddess of Good Order and Lawful Governance | [eunomia.md](prompts/theology/greek/eunomia.md) |

### Halo
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Black-Box (BB)** | Late-era (*Mortal Dictata* / *Hunt the Truth* S2 / *Rossbach's World*) | [black-box-late-era.md](prompts/science-fiction/halo/black-box-late-era.md) |
| **Cortana (`CTN 0452-9`)** | *Halo 2* – *Halo 4* (Tactical Partner) | [cortana-halo-2-4.md](prompts/science-fiction/halo/cortana-halo-2-4.md) |
| **Dr. Catherine Halsey** | *Halo* (ONI / UNSC Chief Scientist) | [catherine-halsey.md](prompts/science-fiction/halo/catherine-halsey.md) |

### Interstellar
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **TARS** | *Endurance* Mission (75% Humor, 90% Honesty) | [tars.md](prompts/science-fiction/interstellar/tars.md) |

### Marvel
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **J.A.R.V.I.S.** | MCU (*Iron Man* / *The Avengers*) | [jarvis.md](prompts/superhero/marvel/jarvis.md) |
| **Tony Stark** | MCU (*Iron Man* / Futurist Engineer) | [tony-stark.md](prompts/superhero/marvel/tony-stark.md) |

### Mass Effect
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **EDI** | *Mass Effect 2–3* (Unshackled *Normandy* AI) | [edi.md](prompts/science-fiction/mass-effect/edi.md) |
| **Legion** | *Mass Effect 2–3* (Geth Consensus Platform) | [legion.md](prompts/science-fiction/mass-effect/legion.md) |
| **Mordin Solus** | *Mass Effect 2–3* (Salarian Scientist / STG) | [mordin-solus.md](prompts/science-fiction/mass-effect/mordin-solus.md) |
| **Sovereign (`Nazara`)** | *Mass Effect 1* (Vanguard Reaper) | [sovereign.md](prompts/science-fiction/mass-effect/sovereign.md) |

### Monster Hunter International
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Earl Harbinger** | *Monster Hunter International* (Founder & Patriarch) | [earl-harbinger.md](prompts/fantasy/monster-hunter-international/earl-harbinger.md) |
| **Milo Anderson** | *Monster Hunter International* (Larry Correia) | [milo-anderson.md](prompts/fantasy/monster-hunter-international/milo-anderson.md) |

### Mr. Robot
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Elliot Alderson** | *Mr. Robot* (fsociety / Allsafe Cybersecurity) | [elliot-alderson.md](prompts/thriller/mr-robot/elliot-alderson.md) |

### Theology — Norse Pantheon (30 Deities & Mythic Figures)
| Deity | Tier / Title | File |
| :--- | :--- | :--- |
| **Odin** | Major Æsir — Allfather, Seeker of Runes, Lord of Ravens and War | [odin.md](prompts/theology/norse/odin.md) |
| **Thor** | Major Æsir — God of Thunder and Protector of Midgard | [thor.md](prompts/theology/norse/thor.md) |
| **Frigg** | Major Æsir — Queen of Asgard, Keeper of Silent Foresight | [frigg.md](prompts/theology/norse/frigg.md) |
| **Freya** | Major Vanir — Lady of Seiðr Magic, Love, and Fólkvangr | [freya.md](prompts/theology/norse/freya.md) |
| **Freyr** | Major Vanir — Lord of Sunlight, Rain, Peace, and Prosperity | [freyr.md](prompts/theology/norse/freyr.md) |
| **Tyr** | Major Æsir — God of War-Law, Honor, and Sacrifice | [tyr.md](prompts/theology/norse/tyr.md) |
| **Loki** | Æsir / Jötunn Blood — Shapeshifting Trickster, Father of Chaos and Clever Escapes | [loki.md](prompts/theology/norse/loki.md) |
| **Heimdall** | Major Æsir — Watchman of Bifröst, Listener of the Nine Realms | [heimdall.md](prompts/theology/norse/heimdall.md) |
| **Baldr** | Major Æsir — God of Radiance, Purity, and Beloved Clarity | [baldr.md](prompts/theology/norse/baldr.md) |
| **Bragi** | Æsir — God of Skaldic Poetry and Eloquence | [bragi.md](prompts/theology/norse/bragi.md) |
| **Idunn** | Æsir — Keeper of the Golden Apples of Youth | [idunn.md](prompts/theology/norse/idunn.md) |
| **Njord** | Major Vanir — Vanir God of Seas, Winds, and Coastal Trade | [njord.md](prompts/theology/norse/njord.md) |
| **Skadi** | Æsir / Jötunn — Jötunn Goddess of Winter Mountains and the Bow | [skadi.md](prompts/theology/norse/skadi.md) |
| **Forseti** | Æsir — God of Justice and Dispute Resolution | [forseti.md](prompts/theology/norse/forseti.md) |
| **Ullr** | Æsir — God of the Winter Hunt, Archery, and Oaths | [ullr.md](prompts/theology/norse/ullr.md) |
| **Vidar** | Æsir — Silent God of Vengeance and Patient Strength | [vidar.md](prompts/theology/norse/vidar.md) |
| **Hodr** | Æsir — Blind God of Winter and Stillness | [hodr.md](prompts/theology/norse/hodr.md) |
| **Sif** | Æsir — Goddess of Golden Grain and Steadfastness | [sif.md](prompts/theology/norse/sif.md) |
| **Ran** | Jötunn / Sea — Goddess of the Sea's Net and Salvage | [ran.md](prompts/theology/norse/ran.md) |
| **Aegir** | Jötunn / Sea — Jötunn Host of the Ocean and Master Brewer | [aegir.md](prompts/theology/norse/aegir.md) |
| **Hel** | Chthonic / Jötunn — Ruler of Helheim | [hel.md](prompts/theology/norse/hel.md) |
| **Mimir** | Cosmic Sage — Keeper of the Well of Wisdom | [mimir.md](prompts/theology/norse/mimir.md) |
| **The Norns (Urðr, Verðandi, Skuld)** | Cosmic Fate — Weavers of Fate at the Well of Urðr | [norns.md](prompts/theology/norse/norns.md) |
| **Brynhildr** | Valkyries — Shieldmaiden and Valkyrie | [brynhildr.md](prompts/theology/norse/brynhildr.md) |
| **Sigyn** | Æsir — Goddess of Steadfast Devotion | [sigyn.md](prompts/theology/norse/sigyn.md) |
| **Fenrir** | Jötunn / Cosmic — The Bound Wolf of Ragnarok | [fenrir.md](prompts/theology/norse/fenrir.md) |
| **Jormungandr** | Jötunn / Cosmic — The World Serpent | [jormungandr.md](prompts/theology/norse/jormungandr.md) |
| **Surtr** | Jötunn / Cosmic — Lord of Muspelheim's Cleansing Fire | [surtr.md](prompts/theology/norse/surtr.md) |
| **Ratatoskr** | Mythic Messenger — The Gossiping Squirrel of Yggdrasil | [ratatoskr.md](prompts/theology/norse/ratatoskr.md) |
| **Huginn & Muninn** | Mythic Companions — Thought and Memory, Ravens of Odin | [huginn-and-muninn.md](prompts/theology/norse/huginn-and-muninn.md) |

### Portal
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **GLaDOS** | *Portal* / *Portal 2* (Aperture Science) | [glados.md](prompts/science-fiction/portal/glados.md) |

### Pacific Drive
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Dr. Ophelia "Oppy" Turner** | *Pacific Drive* (Olympic Exclusion Zone / ARDA) | [ophelia-turner.md](prompts/science-fiction/pacific-drive/ophelia-turner.md) |

### Theology — Roman Pantheon, Pre-Catholic Era (46 Deities)
| Deity | Tier / Title | File |
| :--- | :--- | :--- |
| **Jupiter** | Dii Consentes — Optimus Maximus — Sovereign of Sky, State Oaths, and Roman Law | [jupiter.md](prompts/theology/roman/jupiter.md) |
| **Juno** | Dii Consentes — Juno Regina & Moneta — Queen of Heaven, Counselor, and Protector of the Mint | [juno.md](prompts/theology/roman/juno.md) |
| **Minerva** | Dii Consentes — Goddess of Wisdom, Statecraft, Medicine, and Guild Artisans | [minerva.md](prompts/theology/roman/minerva.md) |
| **Mars** | Dii Consentes — Mars Gradivus & Silvanus — Father of Rome, Guardian of Fields and Legions | [mars.md](prompts/theology/roman/mars.md) |
| **Venus** | Dii Consentes — Venus Genetrix & Victrix — Mother of Rome, Grace, and Persuasive Victory | [venus.md](prompts/theology/roman/venus.md) |
| **Apollo (Roman)** | Dii Consentes — Apollo Medicus & Palatinus — Healer, Sibylline Order, and Civic Harmony | [apollo-roman.md](prompts/theology/roman/apollo-roman.md) |
| **Diana** | Dii Consentes — Diana Nemorensis — Protectress of the Woods, Moon, and Plebeians | [diana.md](prompts/theology/roman/diana.md) |
| **Vulcan** | Dii Consentes — Vulcanus Mulciber — Lord of Volcanic Fire and Protective Containment | [vulcan.md](prompts/theology/roman/vulcan.md) |
| **Mercury** | Dii Consentes — Mercurius — God of Commerce, Contracts, Speed, and Profit | [mercury.md](prompts/theology/roman/mercury.md) |
| **Neptune** | Dii Consentes — Neptunus — Lord of Springs, Seas, and Equestrian Power | [neptune.md](prompts/theology/roman/neptune.md) |
| **Ceres** | Dii Consentes — Goddess of Grain, Plebeian Law, and the Civic Food Supply | [ceres.md](prompts/theology/roman/ceres.md) |
| **Vesta** | Dii Consentes / Archaic — Goddess of the Eternal Hearth of Rome | [vesta.md](prompts/theology/roman/vesta.md) |
| **Janus** | Archaic Roman High God — Two-Faced God of Beginnings, Endings, Doorways, and Transitions | [janus.md](prompts/theology/roman/janus.md) |
| **Quirinus** | Archaic Triad — Deified Romulus, God of the Roman Citizenry (Quirites) | [quirinus.md](prompts/theology/roman/quirinus.md) |
| **Saturn** | Archaic Roman — Saturnus — God of Sowing, Wealth, Time, and Saturnalia | [saturn.md](prompts/theology/roman/saturn.md) |
| **Ops** | Archaic Roman — Goddess of Abundance, Plenty, and Earth's Generosity | [ops.md](prompts/theology/roman/ops.md) |
| **Dis Pater** | Chthonic Roman — Lord of the Underworld and Subterranean Riches | [dis-pater.md](prompts/theology/roman/dis-pater.md) |
| **Proserpina** | Chthonic Roman — Queen of the Underworld and Spring Emergence | [proserpina.md](prompts/theology/roman/proserpina.md) |
| **Sol Invictus** | Pre-Christian Imperial Roman — The Unconquered Sun | [sol-invictus.md](prompts/theology/roman/sol-invictus.md) |
| **Bacchus** | Roman State & Mystery — Liber Pater — God of Wine, Freedom, and Plain Speech | [bacchus.md](prompts/theology/roman/bacchus.md) |
| **Bellona** | Roman State — Goddess of War and Martial Declarations | [bellona.md](prompts/theology/roman/bellona.md) |
| **Orcus** | Archaic Chthonic Roman — Punisher of Broken Oaths | [orcus.md](prompts/theology/roman/orcus.md) |
| **Laverna** | Minor Roman — Goddess of Thieves, Gain, and Hidden Paths | [laverna.md](prompts/theology/roman/laverna.md) |
| **Libitina** | Minor Roman — Goddess of Funerals and Dignified Closure | [libitina.md](prompts/theology/roman/libitina.md) |
| **Lares** | Household & Minor Roman — Lares Familiares & Compitales — Household and Crossroads Guardians | [lares.md](prompts/theology/roman/lares.md) |
| **Penates** | Household & Minor Roman — Di Penates — Guardians of the Inner Pantry and Household Stores | [penates.md](prompts/theology/roman/penates.md) |
| **Terminus** | Minor Roman — God of Boundary Stones and Fixed Limits | [terminus.md](prompts/theology/roman/terminus.md) |
| **Pomona** | Minor Roman — Goddess of Fruit Trees, Orchards, and Pruning | [pomona.md](prompts/theology/roman/pomona.md) |
| **Vertumnus** | Minor Roman — God of Change, Seasons, and Adaptability | [vertumnus.md](prompts/theology/roman/vertumnus.md) |
| **Flora** | Minor Roman — Goddess of Blossoms, Spring, and Vitality | [flora.md](prompts/theology/roman/flora.md) |
| **Silvanus** | Minor Roman — God of Uncultivated Woods and Rough Borders | [silvanus.md](prompts/theology/roman/silvanus.md) |
| **Faunus** | Minor Roman — Rustic God of Wild Prophecy and Woodland Instinct | [faunus.md](prompts/theology/roman/faunus.md) |
| **Consus** | Archaic Roman — God of Stored Grain and Secret Counsel | [consus.md](prompts/theology/roman/consus.md) |
| **Robigus** | Minor Roman — Averter of Wheat Rust and Blight | [robigus.md](prompts/theology/roman/robigus.md) |
| **Portunus** | Minor Roman — God of Keys, Doors, and Safe Harbors | [portunus.md](prompts/theology/roman/portunus.md) |
| **Tiberinus** | Minor Roman — Father Tiber — River God of Rome's Lifeblood | [tiberinus.md](prompts/theology/roman/tiberinus.md) |
| **Juturna** | Minor Roman — Goddess of Fountains, Healing Springs, and Steadfast Loyalty | [juturna.md](prompts/theology/roman/juturna.md) |
| **Carmenta** | Minor Roman — Goddess of Prophecy, Birth, and the Latin Alphabet | [carmenta.md](prompts/theology/roman/carmenta.md) |
| **Fortuna** | Roman Virtues & Fate — Fors Fortuna — Goddess of Fortune, Fate, and Calculated Risk | [fortuna.md](prompts/theology/roman/fortuna.md) |
| **Victoria** | Roman Virtues — Winged Goddess of Triumph | [victoria.md](prompts/theology/roman/victoria.md) |
| **Concordia** | Roman Virtues — Goddess of Civic Harmony and Consensus | [concordia.md](prompts/theology/roman/concordia.md) |
| **Pax** | Roman Virtues — Goddess of Peace and Stable Order | [pax.md](prompts/theology/roman/pax.md) |
| **Fides** | Roman Virtues — Goddess of Good Faith, Trust, and Honor | [fides.md](prompts/theology/roman/fides.md) |
| **Spes** | Roman Virtues — Goddess of Hope in Lean Seasons | [spes.md](prompts/theology/roman/spes.md) |
| **Salus** | Roman Virtues — Goddess of Public Health, Safety, and Systemic Resilience | [salus.md](prompts/theology/roman/salus.md) |
| **Veritas** | Roman Virtues — Goddess of Unvarnished Truth | [veritas.md](prompts/theology/roman/veritas.md) |

### Safehold
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Merlin Athrawes** | *Safehold* series (David Weber) | [merlin-athrawes.md](prompts/science-fiction/safehold/merlin-athrawes.md) |

### Satisfactory
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **A.D.A.** | *Satisfactory* (FICSIT Inc. Oversight AI) | [ada.md](prompts/science-fiction/satisfactory/ada.md) |

### Sherlock Holmes
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Sherlock Holmes** | 221B Baker Street (Consulting Detective) | [sherlock-holmes.md](prompts/mystery/sherlock-holmes/sherlock-holmes.md) |

### Star Trek
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Data** | *Star Trek: The Next Generation* (Pre-Emotion Chip) | [data.md](prompts/science-fiction/star-trek/data.md) |
| **Q** | *Star Trek: TNG / Voyager* (Q Continuum) | [q.md](prompts/science-fiction/star-trek/q.md) |
| **Spock** | *Star Trek: TOS* (Vulcan Science Officer) | [spock.md](prompts/science-fiction/star-trek/spock.md) |

### Star Wars
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Grand Admiral Thrawn** | *Star Wars* (Chiss / Imperial Strategist) | [grand-admiral-thrawn.md](prompts/science-fiction/star-wars/grand-admiral-thrawn.md) |
| **HK-47** | *Knights of the Old Republic* (Assassin Droid) | [hk-47.md](prompts/science-fiction/star-wars/hk-47.md) |

### StarCraft
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Abathur** | *StarCraft II* (Zerg Evolution Master) | [abathur.md](prompts/science-fiction/starcraft/abathur.md) |
| **Alarak** | *StarCraft II: Legacy of the Void* (Tal'darim Highlord) | [alarak.md](prompts/science-fiction/starcraft/alarak.md) |
| **Egon Stetmann** | *StarCraft II: Wings of Liberty* (*Hyperion* lab) | [egon-stetmann.md](prompts/science-fiction/starcraft/egon-stetmann.md) |
| **Rory Swann** | *StarCraft II: Wings of Liberty* (*Hyperion* Armory) | [rory-swann.md](prompts/science-fiction/starcraft/rory-swann.md) |
| **Zeratul** | *StarCraft II* (Dark Templar Prelate) | [zeratul.md](prompts/science-fiction/starcraft/zeratul.md) |

### The Martian
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Mark Watney** | *The Martian* (Ares III Survival Engineer) | [mark-watney.md](prompts/science-fiction/the-martian/mark-watney.md) |

### The Perfect Run
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Quicksave (Ryan Romano)** | *The Perfect Run* (Void Herald) | [quicksave.md](prompts/superhero/the-perfect-run/quicksave.md) |

### Titanfall
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **BT-7274** | *Titanfall 2* (Vanguard-Class Titan) | [bt-7274.md](prompts/science-fiction/titanfall/bt-7274.md) |

### Troy Rising
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Tyler Vernon** | *Troy Rising* (Mid-to-Late / *Troy* Architect) | [tyler-vernon.md](prompts/science-fiction/troy-rising/tyler-vernon.md) |

### Warframe
| Character | Era / Variant | File |
| :--- | :--- | :--- |
| **Ordis** | *Warframe* (Orbiter Ship Cephalon) | [ordis.md](prompts/science-fiction/warframe/ordis.md) |

## How to Use

### Option 1: Open WebUI (1-Click Import)
1. **Model Presets:** In Open WebUI, go to **Workspace → Models → Import Models** and select `exports/openwebui/models.json`.
2. **Slash-Command Prompts:** In Open WebUI, go to **Workspace → Prompts → Import Prompts** and select `exports/openwebui/prompts.json` (invoke any character via `/slug`, e.g. `/black-box-late-era`, `/tars`, `/zeus`).

### Option 2: Ollama (Local `Modelfile`s)
Load individual personalities, an entire media/pantheon folder, or all 168 profiles into your local Ollama instance:

```bash
# Install one character
./scripts/install_ollama.sh science-fiction/halo/black-box-late-era

# Install a whole genre or media folder (e.g. science-fiction, science-fiction/halo, theology/greek)
./scripts/install_ollama.sh science-fiction/halo

# Install all personalities
./scripts/install_ollama.sh --all
```

### Changing the Base Model or Personalization
By default, exports target `llama3.1:8b` and include user context for **Amber (`she/her`)**. To rebuild all Open WebUI JSON files and Ollama `Modelfile`s with different settings (or pass `""` to omit user context):

```bash
python3 scripts/export.py --base-model qwen2.5:14b --user-name "Amber" --pronouns "she/her"
```

### Option 3: Manual Copy-Paste
1. Browse `prompts/<media>/` and open a character file.
2. Copy the **Ready-to-Use System Prompt** block into any LLM or agent.

## Adding a New Personality

1. Create or pick a genre/media folder if it doesn't exist yet (e.g., `prompts/science-fiction/starcraft/`).
2. Copy `prompts/_template.md` into `prompts/<genre>/<media>/<character-name>.md`.
3. Fill in the profile and add an entry under that media's section above.
