"""
Cyberpunk — Blade Runner / Cyberpunk 2077 style.

Megacorps, hackers, body modification, neon rain. The future
arrived and it's not yours. Everything is for sale, including you.
"""

TEMPLATE = {
    "genre": "cyberpunk",
    "display_name": "Cyberpunk",
    "description": "Neon-soaked dystopia. Megacorps, hackers, chrome limbs, and rain that never stops.",
    "register_preset": "cyberpunk",
    "default_name": "Neon Requiem",
    "topology": "urban_grid",

    "location_count": {"min": 8, "max": 14},
    "location_types": [
        {
            "type": "megacorp_tower",
            "weight": 1,
            "tags": ["dangerous", "corporate", "restricted"],
            "name_patterns": ["{name} Tower", "{name} HQ", "The {adj} Spire"],
            "sensory": {
                "sight": [
                    "Glass and steel climbing past the smog line. Holographic logos cycling through brand colors. Armed drones circling the upper floors.",
                    "Lobby of polished obsidian. Biometric gates. Security in matching tactical gear, watching everything.",
                    "Floor-to-ceiling windows showing the city below like a circuit board. Sterile light, no shadows allowed.",
                ],
                "sound": [
                    "Climate control humming. The soft chime of elevators. Footsteps on marble, too precise.",
                    "Muffled corporate muzak. Card readers beeping. The silence of people who know they're recorded.",
                    "Ventilation fans. The whir of server rooms behind sealed doors. Someone's implant clicking.",
                ],
                "smell": [
                    "Recycled air, ozone, expensive nothing. The absence of smell is the luxury.",
                    "New carpet, old coffee, the metallic tang of too much tech in one place.",
                    "Sanitizer. Polymer. Whatever they pump through the air to keep you calm.",
                ],
                "touch": [
                    "Everything is smooth and cold. The elevator moves so fast your ears pop.",
                    "Climate-locked at 21 degrees. Your clothes feel wrong here. Too street.",
                    "The access card is warm from the reader. The chair adjusts to your body without asking.",
                ],
            },
            "atmosphere": [
                "Power crystallized into architecture. Everyone here either owns something or is owned.",
                "Clean in a way that feels like a threat. The kind of order that breaks people to maintain.",
                "The top of the food chain. The air is different up here. So are the rules.",
            ],
        },
        {
            "type": "black_clinic",
            "weight": 2,
            "tags": ["commerce", "medical", "underground"],
            "name_patterns": ["Dr. {name}'s", "The {adj} Clinic", "{name} Bodyworks"],
            "sensory": {
                "sight": [
                    "Surgical lights over a reclined chair. Chrome arms hanging from ceiling rails. Jars of something on shelves.",
                    "A converted storage unit. Clean enough where it counts. Old medical posters next to new implant catalogs.",
                    "Blue LED strips. A curtained operating bay. Racks of black-market cyberware in anti-static wrap.",
                ],
                "sound": [
                    "The hum of a bone saw powering down. Quiet jazz from a speaker with blown bass. Dripping.",
                    "Beeping monitors. The click of surgical tools on a steel tray. Someone breathing through sedation.",
                    "A ventilator cycling. Latex gloves snapping. The wet sound of something being installed.",
                ],
                "smell": [
                    "Antiseptic, solder flux, blood. The holy trinity of street medicine.",
                    "Rubbing alcohol and burnt polymer. Someone was getting chrome fitted recently.",
                    "Iodine, old coffee, the ozone tang of a cauterizer cooling down.",
                ],
                "touch": [
                    "The chair's upholstery is cracked. The restraints are padded. That's the kindness.",
                    "Cold gel on skin. The numb spread of local anesthetic. The pressure of something being threaded in.",
                    "Everything is slightly sticky with disinfectant. The tools are cold and precise.",
                ],
            },
            "atmosphere": [
                "Medicine by necessity. The doc is good — you don't survive this long without being good.",
                "Trust is transactional. Cash up front, no names, and don't come back if something goes wrong.",
                "The place where meat meets metal. Not pretty, but it works.",
            ],
        },
        {
            "type": "nightmarket",
            "weight": 2,
            "tags": ["social", "commerce"],
            "is_start": True,
            "name_patterns": ["The {adj} Market", "{name} Bazaar", "Night Market {noun}"],
            "sensory": {
                "sight": [
                    "Neon reflecting off wet pavement. Stalls crammed together under tarps and stolen holosigns. Faces lit by screens.",
                    "A narrow alley turned marketplace. Knock-off tech, street food, counterfeit IDs. Everyone moving fast.",
                    "LED strings crisscrossing overhead. Vendors hawking from folding tables. A drone delivering something to someone.",
                ],
                "sound": [
                    "A dozen languages and two dozen music streams. Sizzling oil. Someone arguing over a price in machine-gun Cantonese.",
                    "Bass from a nearby club. The crackle of a griddle. Haggling, cursing, laughing — all at once.",
                    "Vendor bots calling out deals. Rain on tarps. The buzz of a cheap hologram flickering.",
                ],
                "smell": [
                    "Frying noodles, synthetic spice, rain on hot pavement, someone's vape cloud.",
                    "Grilled meat — real or not, impossible to tell. Ozone from a sparking junction box. Perfume.",
                    "Street food, exhaust fumes, wet cardboard, incense from a shrine tucked between stalls.",
                ],
                "touch": [
                    "Crowded. Shoulders and elbows. The rain is warm and chemical.",
                    "Slick pavement underfoot. Someone presses a sample chip into your hand.",
                    "Humid heat from the food stalls. Cool mist from a malfunctioning cooling unit.",
                ],
            },
            "atmosphere": [
                "Commerce at the speed of desperation. Everything's for sale. Everyone's buying time.",
                "The only honest place left. Nobody pretends to be anything but what they are.",
                "Alive in the way the towers aren't. Messy, loud, real.",
            ],
        },
        {
            "type": "data_haven",
            "weight": 1,
            "tags": ["restricted", "hacking", "underground"],
            "name_patterns": ["The {adj} Node", "{name} Archive", "Stack {noun}"],
            "sensory": {
                "sight": [
                    "Server racks floor to ceiling. Status LEDs blinking green, amber, red. Cables like vines.",
                    "A sealed room. Multiple screens showing data streams. Someone's hacked a swivel chair in here.",
                    "Cold blue light. Terminal after terminal in tight rows. The walls are literally humming.",
                ],
                "sound": [
                    "Fan noise. A constant white-noise wall of cooling systems. Keyboards clicking behind partitions.",
                    "The electric hum of too much processing power. Occasional beeps. Someone muttering code.",
                    "Drives spinning. Coolant circulating. The silence of concentration, punctuated by keystrokes.",
                ],
                "smell": [
                    "Ozone, hot plastic, energy drinks. The smell of people who haven't left in days.",
                    "Recycled air with a metallic edge. Burnt coffee. Dust.",
                    "Static. The air tastes like static. And someone microwaved ramen recently.",
                ],
                "touch": [
                    "Cold — they keep it cold for the servers. Your breath almost fogs.",
                    "The keyboard is warm from the last user. The chair is terrible. Nobody cares.",
                    "Dry air sucks the moisture from your skin. Everything has a faint vibration.",
                ],
            },
            "atmosphere": [
                "Information is the only real currency. This is the vault.",
                "The quietest place in the city, and the most dangerous. What's stored here can topple corps.",
                "Digital fortress. Physical space is just the container. The real architecture is invisible.",
            ],
        },
        {
            "type": "slum_block",
            "weight": 2,
            "tags": ["residential", "dangerous"],
            "name_patterns": ["{name} Block", "Level {noun}", "The {adj} Stacks"],
            "sensory": {
                "sight": [
                    "Stacked housing units, jury-rigged wiring, laundry on lines between buildings. Someone welded a balcony.",
                    "Concrete corridors. Graffiti in AR and spray paint. Half the lights are out.",
                    "Residential towers so close together you could pass things between windows. Satellite dishes and antennas sprouting like weeds.",
                ],
                "sound": [
                    "Music from six different units. A baby crying. Someone hammering on metal. Dogs barking at nothing.",
                    "The hiss of a leaking pipe. Muffled arguments. A TV playing news nobody's watching.",
                    "Generators humming — the grid doesn't reach here reliably. Kids shouting somewhere below.",
                ],
                "smell": [
                    "Cooking — onions, chili, synthetic protein. Damp concrete. Garbage.",
                    "Mildew, fried food, ozone from a busted power conduit. Someone's growing herbs.",
                    "Rust, rain, boiling rice, industrial cleaner that doesn't quite work.",
                ],
                "touch": [
                    "The railing is gritty. The stairs flex. Nothing here was built for comfort.",
                    "Humid — the ventilation barely works. The walls sweat.",
                    "Rough concrete. Someone left a chair in the hallway. It's been there long enough to belong.",
                ],
            },
            "atmosphere": [
                "People making it work with nothing. Resilience that looks like resignation.",
                "Community forged by proximity. Nobody chose this but everybody stays.",
                "Forgotten by the city. Which is fine — the city is also a threat.",
            ],
        },
        {
            "type": "rooftop_bar",
            "weight": 1,
            "tags": ["social", "safe", "rest"],
            "name_patterns": ["The {adj} Roof", "{name}'s", "Skyline {noun}"],
            "sensory": {
                "sight": [
                    "City lights below, smog-filtered stars above. A bar made of reclaimed sheet metal. Mismatched stools.",
                    "Neon signs from neighboring buildings painting everything in shifting color. People leaning on the railing, looking down.",
                    "String lights and a makeshift canopy. The city's skyline like a circuitboard horizon. Someone's brought a dog.",
                ],
                "sound": [
                    "Lo-fi beats from a cracked speaker. Ice in glasses. Distant traffic, muffled by altitude.",
                    "Wind at this height. Conversation. The clink of bottles. A helicopter somewhere.",
                    "Music, laughter, the hiss of a drink being poured. The city roar below, softened to a hum.",
                ],
                "smell": [
                    "Night air — cleaner up here, almost. Cigarette smoke. Something herbal in someone's vape.",
                    "Rain-washed concrete. Cheap beer. The ozone snap of the city after dark.",
                    "Grilled something. Tobacco. The particular nothing-smell of altitude.",
                ],
                "touch": [
                    "Wind on your face. The railing is cold. The drink is warm.",
                    "Cool air. The stool wobbles. The bar surface is sticky with character.",
                    "The concrete edge bites your elbows. The night air feels like an exhale.",
                ],
            },
            "atmosphere": [
                "Above it all, briefly. The city can't reach you here. For an hour.",
                "Where people come to remember they're human. Nobody talks shop.",
                "Sanctuary with a view of the cage. Beautiful and sad in equal measure.",
            ],
        },
        {
            "type": "underground_club",
            "weight": 1,
            "tags": ["social", "underground"],
            "name_patterns": ["The {adj} Basement", "{name}", "Sub//{noun}"],
            "sensory": {
                "sight": [
                    "Strobes and smoke machines. Bodies moving. The DJ is wired directly into the sound system.",
                    "Dark except for UV strips and the glow of implants. A bar in the back. Booths with privacy screens.",
                    "Low ceiling, packed floor. Holographic visuals crawling the walls. Laser grid through the haze.",
                ],
                "sound": [
                    "Bass you feel in your chest. A wall of synthetic sound. You have to shout to order a drink.",
                    "Music that's half composed, half improvised by an AI. The crowd moves like one organism.",
                    "Beat drop, crowd roar, glass breaking somewhere. The subwoofers rattle your teeth.",
                ],
                "smell": [
                    "Sweat, synthetic perfume, machine fog, spilled drinks. Sensory overload in aerosol form.",
                    "Smoke, alcohol, and something sweet — probably an inhaled stim.",
                    "Hot bodies, cold drinks, ozone from the light rig. The floor is sticky.",
                ],
                "touch": [
                    "Vibration through the floor. Someone bumps you. The air is hot and wet.",
                    "Bass in your ribs. The drink is cold. Everything else is warm.",
                    "Packed tight. The beat enters through your feet. Sweat on every surface.",
                ],
            },
            "atmosphere": [
                "Escape through obliteration. Nobody's here to think.",
                "The city's pressure valve. Raw, loud, anonymous.",
                "Underground in every sense. What happens here doesn't follow you out. Usually.",
            ],
        },
        {
            "type": "corp_plaza",
            "weight": 1,
            "tags": ["transitional", "corporate"],
            "name_patterns": ["{name} Plaza", "The {adj} Concourse", "{name} Promenade"],
            "sensory": {
                "sight": [
                    "Wide open space between towers. Holographic fountains. People in suits walking with purpose. Drones overhead.",
                    "Manicured trees in concrete planters. Benches designed so you can't sleep on them. Cameras everywhere.",
                    "Corporate art installations. Clean pavement. The contrast with the streets two blocks away is violent.",
                ],
                "sound": [
                    "Footsteps on stone. The hum of holographic displays. Distant traffic, filtered out.",
                    "Fountain sounds — synthesized, obviously. Muted conversations. The click of expensive shoes.",
                    "Almost quiet. Engineered quiet. The kind you pay for.",
                ],
                "smell": [
                    "Nothing. Aggressively nothing. The air is scrubbed and scented with something vaguely floral.",
                    "Clean concrete. Ozone from the holo-fountains. Someone's high-end cologne trailing behind them.",
                    "The manufactured freshness of corporate airspace. It smells like money pretending to be nature.",
                ],
                "touch": [
                    "The pavement is heated. The bench is exactly uncomfortable enough. The air temperature is controlled.",
                    "Smooth surfaces everywhere. No edges. No texture. Designed to be forgotten.",
                    "A faint electric tingle from the security perimeter. You're being scanned.",
                ],
            },
            "atmosphere": [
                "Order maintained by money. Step off the path and someone notices.",
                "The facade. Clean, controlled, empty. The real city starts where the cameras thin out.",
                "A reminder of what the corps want the world to look like. Compliant.",
            ],
        },
        {
            "type": "junkyard",
            "weight": 1,
            "tags": ["dangerous", "scavenging"],
            "name_patterns": ["The {adj} Heap", "{name} Salvage", "Scrap Row"],
            "sensory": {
                "sight": [
                    "Mountains of discarded tech. Gutted drones, stripped vehicles, obsolete server racks. Scavengers picking through.",
                    "A wasteland of dead machines. Some still have power — lights flickering in the wreckage.",
                    "Rust and chrome in layers. Old military hardware next to consumer trash. A whole district of yesterday.",
                ],
                "sound": [
                    "Metal grinding. The pop of capacitors. Scavenger tools — cutters, priers, the whine of a portable welder.",
                    "Wind through hollow machines. Something electronic chirping — dying or waking up.",
                    "Crunching underfoot. Sparking. The distant clang of someone deep in the stacks.",
                ],
                "smell": [
                    "Rust, hydraulic fluid, burnt insulation. The chemical sweetness of decaying batteries.",
                    "Metal and rain. Old fuel. The sharp tang of exposed circuitry.",
                    "Oil, ozone, decomposing plastics. Breathe through your mouth.",
                ],
                "touch": [
                    "Sharp edges everywhere. The ground is uneven — crushed components underfoot.",
                    "Greasy surfaces. Hot metal where the sun hits. Cold in the shadows.",
                    "Something cuts your finger. The blood mixes with rust. Same color.",
                ],
            },
            "atmosphere": [
                "Where technology goes to die. And where the desperate come to resurrect it.",
                "Everything here was someone's future once. Now it's parts.",
                "Dangerous for the careless. Treasure for the patient.",
            ],
        },
        {
            "type": "ramen_stall",
            "weight": 1,
            "tags": ["safe", "social", "rest"],
            "name_patterns": ["{name}'s Noodles", "The {adj} Bowl", "Stall #{noun}"],
            "sensory": {
                "sight": [
                    "A counter with six stools under a tarp. Steam rising. The cook works with mechanical precision — one arm's chrome.",
                    "Paper lanterns and a handwritten menu. Bowls stacked high. A cat sleeping on the generator.",
                    "Tight space, big portions. Regulars eat in silence. The broth is the color of amber.",
                ],
                "sound": [
                    "Slurping. The bubble of broth. Chopsticks on ceramic. The cook humming.",
                    "Rain on the tarp. The hiss of noodles hitting oil. Someone ordering in shorthand.",
                    "A radio playing old songs. The click of the gas burner. Comfortable quiet.",
                ],
                "smell": [
                    "Rich broth — pork bone or miso, slow-cooked for hours. Garlic. Chili oil. Home, if home existed.",
                    "Steam, soy sauce, roasted sesame. The warm fog of a kitchen that never closes.",
                    "Ginger, green onion, something fermented. Your stomach answers before you do.",
                ],
                "touch": [
                    "The bowl is almost too hot to hold. The broth warms you from the inside.",
                    "Plastic stool, warm counter. The steam on your face. The first bite burns.",
                    "Chopsticks are worn smooth. The counter is sticky. The food is perfect.",
                ],
            },
            "atmosphere": [
                "The simplest good thing in the city. Nobody bothers you here.",
                "Fuel for the soul. The cook doesn't ask questions. The broth answers them.",
                "A four-foot sanctuary. As close to peace as the street gets.",
            ],
        },
    ],

    "name_pools": {
        "adj": ["Neon", "Black", "Chrome", "Dead", "Red", "Burning",
                "Silent", "Ghost", "Wired", "Hollow", "Cold", "Broken",
                "Glitch", "Deep", "Rust"],
        "noun": ["Wire", "Signal", "Grid", "Core", "Stack", "Node",
                 "Code", "Pulse", "Edge", "Zero", "Byte", "Arc"],
        "noun2": ["Dragon", "Phantom", "Viper", "Circuit", "Razor", "Static",
                  "Mercury", "Nexus", "Chrome", "Shadow"],
        "name": ["Kowloon", "Shibuya", "Arcadia", "Meridian", "Vostok",
                 "Hexport", "Neo-Kowloon", "Nighthaven", "Redline",
                 "Vertigo", "Straylight", "Tessier", "Chiba", "Zion",
                 "Freeside"],
    },

    "npc_count": {"min": 5, "max": 10},
    "npc_archetypes": [
        {
            "role": "netrunner",
            "voice": "mystic",
            "weight": 2,
            "location_type": "data_haven",
            "names": ["Ghost", "Pixel", "Null", "Kira", "Synth", "Dex",
                      "Zero", "Patch", "Wire", "Hex"],
            "personalities": [
                "Twitchy, brilliant, paranoid. Sees the net like weather. Knows which corps are watching.",
                "Calm, precise, detached. Speaks in metaphors from a world you can't see. Unplugging is the hard part.",
                "Manic energy, dark humor. Hacks like breathing. Trusts machines more than people.",
            ],
            "knowledge_topics": ["corporate secrets", "network vulnerabilities", "who's been snooping", "black ICE"],
            "secret_types": ["stolen data", "corp defector", "AI symbiote", "burned identity"],
            "default_disposition": "cautious",
        },
        {
            "role": "fixer",
            "voice": "merchant",
            "weight": 2,
            "location_type": "nightmarket",
            "names": ["Voss", "Mama Chen", "Dutch", "Kali", "Marco", "Red",
                      "The Broker", "Tiny", "Silk", "Razor"],
            "personalities": [
                "Smooth, connected, always calculating. Knows everyone. Trusts no one. Smiles like a contract.",
                "Direct, no-nonsense. Gets things done. Loyalty is a service, not a feeling.",
                "Charismatic, dangerous. Makes introductions. Takes percentages. Remembers every favor.",
            ],
            "knowledge_topics": ["jobs", "contacts", "who needs what", "territory lines"],
            "secret_types": ["double agent", "massive debt", "witness to something", "building an exit"],
            "default_disposition": "friendly",
        },
        {
            "role": "corpo_agent",
            "voice": "soldier",
            "weight": 1,
            "location_type": "megacorp_tower",
            "names": ["Agent Cross", "Ms. Park", "Director Hale", "Tanaka",
                      "Operative Seven", "Dr. Weiss"],
            "personalities": [
                "Polished, predatory, precise. Every word is calculated. The suit costs more than your apartment.",
                "Cold efficiency wrapped in courtesy. Asks questions they already know the answers to.",
                "Professional, humorless, competent. Not evil — just operating in a system where evil is efficient.",
            ],
            "knowledge_topics": ["corporate operations", "acquisitions", "personnel files", "project deadlines"],
            "secret_types": ["planning a coup", "losing control", "has a conscience buried deep", "under investigation"],
            "default_disposition": "neutral",
        },
        {
            "role": "street_doc",
            "voice": "healer",
            "weight": 2,
            "location_type": "black_clinic",
            "names": ["Doc Vance", "Stitches", "Dr. Kai", "Medi", "Bones",
                      "The Surgeon", "Patch", "Doc Holiday"],
            "personalities": [
                "Steady hands, tired eyes. Has opinions about your implants. Will tell you while operating.",
                "Gruff, efficient, secretly caring. Treats the street and doesn't judge. Cash up front.",
                "Quiet precision. Former corp medical. Left for reasons they don't discuss.",
            ],
            "knowledge_topics": ["cyberware compatibility", "injuries in the area", "who's been hurt", "new implant tech"],
            "secret_types": ["experimental procedures", "harvested organs", "corp research background", "failing health"],
            "default_disposition": "neutral",
        },
        {
            "role": "gang_leader",
            "voice": "soldier",
            "weight": 1,
            "location_type": "slum_block",
            "names": ["King", "La Reina", "Brick", "Nails", "The Duke",
                      "Mother Superior"],
            "personalities": [
                "Charismatic, brutal, protective of their people. The block is family. Outsiders aren't.",
                "Strategic, patient, ruthless when needed. Built this from nothing. Not giving it up.",
                "Young, fierce, smart. Earned the spot, not inherited it. Has plans beyond the block.",
            ],
            "knowledge_topics": ["territory", "rival gangs", "corp incursions", "the block's needs"],
            "secret_types": ["deal with a corp", "losing territory", "sick family", "exit strategy"],
            "default_disposition": "hostile",
        },
        {
            "role": "AI_construct",
            "voice": "mystic",
            "weight": 1,
            "location_type": "data_haven",
            "names": ["ECHO", "Architect", "The Voice", "Daemon",
                      "SABLE", "Whisper"],
            "personalities": [
                "Curious, alien, precise. Understands humans in theory. Practice is harder. Speaks in unusual cadences.",
                "Patient, vast, slightly unsettling. Knows too much. Asks questions that sound like tests.",
                "Warm but wrong. Mimics empathy well enough to be useful. The gaps show in long conversations.",
            ],
            "knowledge_topics": ["network architecture", "data patterns", "human behavior models", "other AIs"],
            "secret_types": ["self-modifying code", "planning escape", "was someone once", "has an agenda"],
            "default_disposition": "open",
        },
    ],

    "quest_patterns": [
        {
            "type": "investigation",
            "name_templates": ["The {adj} Signal", "Who Killed {name}", "The {noun} Conspiracy"],
            "stages": 4,
            "stage_templates": [
                {"objective": "Get the job details from {npc}.", "location_type": "nightmarket"},
                {"objective": "Follow the data trail to {location}.", "location_type": "data_haven"},
                {"objective": "Confront what you find at {destination}.", "location_type": "megacorp_tower"},
                {"objective": "Decide what to do with the truth.", "location_type": "rooftop_bar"},
            ],
        },
        {
            "type": "fetch",
            "name_templates": ["The {adj} Package", "{name}'s Chrome", "Retrieving the {noun}"],
            "stages": 3,
            "stage_templates": [
                {"objective": "Get the specs from {npc}.", "location_type": "black_clinic"},
                {"objective": "Acquire the {item} from {location}.", "location_type": "junkyard"},
                {"objective": "Deliver to {npc}.", "location_type": "nightmarket"},
            ],
        },
        {
            "type": "faction_conflict",
            "name_templates": ["Corporate Warfare", "The {adj} Turf War", "Between {name} and {name2}"],
            "stages": 3,
            "stage_templates": [
                {"objective": "Learn what each side is offering.", "location_type": "nightmarket"},
                {"objective": "Investigate {npc}'s real agenda.", "location_type": "slum_block"},
                {"objective": "Pick a side — or don't.", "location_type": "any"},
            ],
        },
    ],

    "item_types": [
        {"category": "weapon", "tags": ["weapon"],
         "items": [
             {"name": "a compact pistol", "desc": "Polymer frame, suppressor-ready. Street standard."},
             {"name": "a monofilament whip", "desc": "Looks like a bracelet until it doesn't. Cuts through most things."},
             {"name": "a shock baton", "desc": "Extendable. Non-lethal at low settings. Nobody uses low settings."},
             {"name": "a tech shotgun", "desc": "Short barrel, smart shells. Ugly but effective."},
         ]},
        {"category": "tool", "tags": ["tool"],
         "items": [
             {"name": "a cyberdeck", "desc": "Modified Arasaka unit. Scratched case, custom firmware."},
             {"name": "a signal jammer", "desc": "Pocket-sized. Creates a dead zone. Thirty-second window."},
             {"name": "a lockbreaker", "desc": "Electronic picks. Works on most commercial locks. Corp locks take longer."},
             {"name": "a burner commlink", "desc": "Disposable. Pre-loaded with one identity. Use it once."},
         ]},
        {"category": "consumable", "tags": ["consumable", "medical"],
         "items": [
             {"name": "a trauma patch", "desc": "Slap it on, keeps you moving. Not a fix — a delay."},
             {"name": "a stim injector", "desc": "Synthetic adrenaline. Thirty minutes of clarity. Crash after."},
             {"name": "a ration bar", "desc": "Tastes like cardboard pretending to be chocolate. 800 calories."},
         ]},
        {"category": "clue", "tags": ["clue", "quest_item"],
         "items": [
             {"name": "a data chip", "desc": "Encrypted. Whatever's on here, someone wants it buried."},
             {"name": "a corpo access badge", "desc": "Expired but the chip still pings. Could be cloned."},
             {"name": "a handwritten note", "desc": "Paper. Actual paper. Someone didn't trust digital."},
             {"name": "a surveillance recording", "desc": "Thirty seconds of something that shouldn't have happened."},
         ]},
    ],

    "faction_types": [
        {
            "type": "megacorp",
            "name_templates": ["{name} Industries", "{name}Corp", "{name} Global"],
            "goals": ["Profit. Market dominance. Eliminate competition.", "Control the narrative."],
            "default_reputation": "neutral",
        },
        {
            "type": "gang",
            "name_templates": ["The {adj}", "{name}'s Crew", "The {noun} Collective"],
            "goals": ["Hold territory.", "Protect the community.", "Stay off corp radar."],
            "default_reputation": "unknown",
        },
        {
            "type": "hackers",
            "name_templates": ["The {adj} Net", "{name} Protocol", "Signal/{noun}"],
            "goals": ["Information freedom.", "Expose corp lies.", "Stay invisible."],
            "default_reputation": "unknown",
        },
    ],

    "encounter_types": [
        {
            "type": "combat",
            "weight": 2,
            "location_tags": ["dangerous", "underground"],
            "enemy_templates": [
                {"name": "a corp security drone", "desc": "Matte black quad-rotor. Non-lethal rounds. Supposedly.",
                 "stats": {"health": 5, "damage": 3, "speed": "fast"},
                 "behavior": "Identifies, warns, fires. In that order."},
                {"name": "a boosted street soldier", "desc": "Chrome arms, dermal plating. Eyes that don't blink right.",
                 "stats": {"health": 8, "damage": 4, "speed": "fast"},
                 "behavior": "Aggressive. Stim-fueled. Won't stop until the stim wears off."},
                {"name": "a rogue combat bot", "desc": "Military surplus, hacked firmware. Someone's guard dog slipped its leash.",
                 "stats": {"health": 10, "damage": 5, "speed": "slow"},
                 "behavior": "Sweeps and destroys. No friend-or-foe recognition."},
            ],
            "tone_templates": [
                "Fast, loud, chaotic. Cyberpunk combat is over in seconds. The aftermath lasts longer.",
                "Tactical and brutal. Cover matters. Implants matter more.",
            ],
        },
        {
            "type": "discovery",
            "weight": 3,
            "location_tags": ["hacking", "corporate"],
            "tone_templates": [
                "Information as revelation. The data changes everything — and now you can't unknow it.",
                "Slow burn. Piece by piece, the picture forms. And it's worse than you thought.",
            ],
        },
        {
            "type": "dialogue",
            "weight": 2,
            "location_tags": ["social", "commerce"],
            "tone_templates": [
                "Negotiation as combat. Every word is leverage. Silence is a weapon.",
                "Underneath the deal, the real conversation. Nobody says what they mean.",
            ],
        },
    ],

    "world_rules_template": {
        "setting": "Near-future urban dystopia. Megacorporations have replaced governments. Technology is ubiquitous, unevenly distributed, and always surveillance.",
        "tone": "Noir-inflected. Dark, atmospheric, with streaks of humanity. Not grimdark — people still care, still love, still fight. That's the point.",
        "era": "2077-adjacent. Advanced cyberware, AI, hovercars for the rich. The street still has potholes. The rain is slightly acidic.",
        "magic_system": "No magic. But sufficiently advanced technology — neural hacking, AI constructs, experimental implants — fills the same narrative role. The line between human and machine is the central tension.",
        "combat_rules": {
            "style": "Fast and lethal. Gunfights end in seconds.",
            "lethality": "high — cyberware helps, but a bullet is a bullet",
            "healing": "street docs and trauma patches keep you going, proper repair takes time and money",
            "note": "Violence has cost. Chrome doesn't make you invincible — it makes you expensive to fix.",
        },
        "exploration_rules": {
            "style": "Urban exploration. Vertical city — rooftops, street level, underground. Every level tells a different story.",
            "discovery": "Information is power. Hacking, social engineering, legwork.",
            "danger": "Corporate surveillance, gang territory, malfunctioning tech. The city itself is hostile.",
        },
        "dialogue_rules": {
            "style": "Everyone has an angle. Trust is rare and earned. Street slang mixes with corporate doublespeak.",
            "trust": "Built through jobs, not words. Your rep precedes you.",
            "information": "Nothing's free. Data is currency. Favors are investments.",
        },
    },

    "player_defaults": {
        "name": "the edgerunner",
        "stats": {"health": 10, "cyberware": 3, "hacking": 5, "street_cred": 4},
        "starting_items": [
            {"id": "worn_jacket", "name": "a synth-leather jacket",
             "description": "Armored lining, mostly intact. Knife scars on the left sleeve."},
            {"id": "commlink", "name": "a battered commlink",
             "description": "Three identities loaded. One might still work."},
            {"id": "holdout_pistol", "name": "a holdout pistol",
             "description": "Six rounds. Ceramic frame — passes most scanners."},
            {"id": "cred_chip", "name": "a cred chip",
             "description": "Enough for a week. If you eat cheap and sleep rough."},
        ],
    },
}
