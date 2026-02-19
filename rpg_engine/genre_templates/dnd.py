"""
D&D — Classic tabletop fantasy style.

Dungeons, taverns, dragons, adventuring parties, and the
satisfying clatter of dice. Epic quests with heart.
"""

TEMPLATE = {
    "genre": "dnd",
    "display_name": "D&D Classic",
    "description": "Classic tabletop fantasy. Dungeons, taverns, dragons, and the call to adventure.",
    "register_preset": "high-fantasy",
    "default_name": "The Dragon's Hoard",
    "topology": "hub_and_spoke",

    "location_count": {"min": 8, "max": 14},
    "location_types": [
        {
            "type": "tavern",
            "weight": 2,
            "tags": ["safe", "social", "rest"],
            "is_start": True,
            "name_patterns": ["The {adj} {noun}", "The {noun} and {noun2}", "{name}'s Alehouse"],
            "sensory": {
                "sight": [
                    "A roaring hearth. A board of bounties by the door. Adventurers nursing drinks and wounds in equal measure.",
                    "Carved wooden beams, a barkeep built like a blacksmith, and a bard tuning something with too many strings.",
                    "Long tables, bench seating, candlelight. A half-orc arm-wrestling a dwarf. Money changing hands.",
                ],
                "sound": [
                    "Laughter, the clatter of mugs, someone telling a story that's at least 40% true.",
                    "The bard playing. Dice on a table. An argument about whose turn it is to buy the next round.",
                    "Crackling fire, creaking chairs, the thud of a plate of food landing hard.",
                ],
                "smell": [
                    "Roasting meat, spilled mead, woodsmoke. The good kind of warm.",
                    "Fresh bread, old ale, pipe smoke. A stew that's been going for three days and getting better.",
                    "Wet cloaks drying by the fire. Tallow candles. Something sweet in the oven.",
                ],
                "touch": [
                    "The bench is worn smooth. The ale is cold. The fire is close enough to feel.",
                    "Sticky table. Warm mug. The bread is still hot from the oven.",
                    "The chair creaks but holds. The stew is thick enough to stand a spoon in.",
                ],
            },
            "atmosphere": [
                "Where every adventure begins. The job board, the rumors, the stranger in the corner.",
                "Loud, warm, alive. The only place in town where everyone's equal — as long as the coin holds.",
                "Home base. The place you come back to with stories, scars, and lighter pockets.",
            ],
        },
        {
            "type": "dungeon_entrance",
            "weight": 2,
            "tags": ["dangerous", "adventure"],
            "name_patterns": ["The {adj} Gate", "The Mouth of {name}", "{name}'s Descent"],
            "sensory": {
                "sight": [
                    "A carved archway half-buried in hillside. Steps descending into dark. Claw marks on the stone.",
                    "Iron doors rusted open. Beyond: darkness, and the faint glint of something reflective.",
                    "A cave mouth with worked stone edges. Someone built this. Someone else abandoned it.",
                ],
                "sound": [
                    "Dripping water echoing up from below. Wind moaning through the entrance. Your torch hissing.",
                    "Silence — too complete. The sound of your own heartbeat. Something shifting deeper in.",
                    "A distant clang. Metal on stone. Regular, rhythmic. Like a heartbeat or a hammer.",
                ],
                "smell": [
                    "Damp stone, old dust, and something animal. A breeze from below, cold and stale.",
                    "Mildew, iron, and the faint sweet rot of something long dead.",
                    "Torch smoke and mineral air. The underground has its own weather.",
                ],
                "touch": [
                    "The stone is slick. The air drops ten degrees at the threshold.",
                    "Rough-hewn walls narrow as you descend. The ceiling gets closer.",
                    "Cold seeps through your boots. The handholds in the wall are worn smooth by countless hands.",
                ],
            },
            "atmosphere": [
                "The threshold. Everything on this side is familiar. Everything below is earned.",
                "Somebody put treasure down there. Somebody else put something to guard it.",
                "The dungeon waits. It's been waiting a long time. It's patient.",
            ],
        },
        {
            "type": "throne_room",
            "weight": 1,
            "tags": ["social", "authority"],
            "name_patterns": ["The {adj} Throne", "The Court of {name}", "{name}'s Hall"],
            "sensory": {
                "sight": [
                    "A vaulted hall with banners hanging from the rafters. A throne on a dais. Guards with halberds.",
                    "Stained glass casting colored light on stone floor. Courtiers in finery. The throne is old, older than the kingdom.",
                    "Long red carpet. Pillars carved with the realm's history. The ruler watching from elevated stone.",
                ],
                "sound": [
                    "Hushed conversations. The clank of armored guards. A herald's voice echoing off stone.",
                    "Footsteps on marble. The rustle of court dress. Someone's whispered conspiracy.",
                    "The weight of silence when the ruler speaks. Every word lands like a decree.",
                ],
                "smell": [
                    "Polished wood, incense, candle wax. Old stone and older power.",
                    "Perfume and politics. The faint sourness of nervous sweat under silk.",
                    "Cold stone, warm braziers, the lingering scent of last night's feast.",
                ],
                "touch": [
                    "The floor is polished cold. The air is still. Your voice carries further than you'd like.",
                    "Your armor feels louder here. Every movement is noticed.",
                    "The throne's armrest is worn smooth. The crown sits heavier than it looks.",
                ],
            },
            "atmosphere": [
                "Power and ceremony. Every word is a chess move. Bow correctly.",
                "History watching from the walls. What happens here shapes the realm.",
                "The seat of power. Just don't look too closely at what holds it up.",
            ],
        },
        {
            "type": "guild_hall",
            "weight": 2,
            "tags": ["social", "commerce", "safe"],
            "name_patterns": ["The Adventurers' Guild", "The {adj} Hall", "The {noun} Company"],
            "sensory": {
                "sight": [
                    "A converted warehouse. Quest board, trophy wall, training dummies. Maps everywhere.",
                    "Long tables with contract papers. A weapons rack by the door. Scars on every surface.",
                    "Adventurers comparing loot, arguing tactics, marking maps. A clerk behind a desk, unimpressed by all of it.",
                ],
                "sound": [
                    "The thwack of practice weapons. Arguments about strategy. Someone bragging, someone calling BS.",
                    "Quill on parchment. Coin counting. The creak of armor being removed with relief.",
                    "Laughter, the clink of reward purses, the groan of someone reading their next contract.",
                ],
                "smell": [
                    "Leather, ink, weapon oil. The particular musk of people who fight for a living.",
                    "Sweat, parchment, cheap wine. Adventure smells like work.",
                    "Metal polish, old maps, the sawdust on the training floor.",
                ],
                "touch": [
                    "The quest board is crowded. Pins fall out. The paper is rough.",
                    "Contract ink is still wet. The reward pouch is satisfyingly heavy.",
                    "Splinters from the training weapons. The bench groans under armor weight.",
                ],
            },
            "atmosphere": [
                "The business of adventure. Glory is the pitch, coin is the reality.",
                "Where strangers become parties and parties become legends. Or cautionary tales.",
                "Organized chaos. The only institution that makes dungeon-crawling feel like a career.",
            ],
        },
        {
            "type": "marketplace",
            "weight": 1,
            "tags": ["commerce", "social"],
            "name_patterns": ["{name} Market", "The Grand Bazaar", "The {adj} Square"],
            "sensory": {
                "sight": [
                    "Colorful awnings over stacked wares. A potion seller next to a fruit cart. A gnome selling clockwork toys.",
                    "Crowded stalls, exotic goods from distant lands. A cage of gryphon hatchlings. Real or illusory, hard to tell.",
                    "Merchants hawking enchanted trinkets, common tools, and everything between. A juggler entertains for coppers.",
                ],
                "sound": [
                    "Haggling in three languages. A merchant demonstrating a 'definitely not cursed' music box.",
                    "Cart wheels on cobblestone. A chicken escaping. Someone testing a horn.",
                    "The clink of coins, the thud of goods, the eternal argument about the price of healing potions.",
                ],
                "smell": [
                    "Spices, fresh fruit, tanned leather. The exotic sweetness of imported incense.",
                    "Hot pastries, ironwork from the smith, the herbal tang of a potion vendor's wares.",
                    "Everything, all at once. The marketplace is an olfactory assault in the best way.",
                ],
                "touch": [
                    "The crowd jostles. Fabrics are silky, rough, enchanted-tingling. Coins warm in your palm.",
                    "A weapon's balance in your hand. The weight of a full pack. The smoothness of a potion vial.",
                    "Rough sacking, polished gemstones, the furred hide of something exotic draped over a rail.",
                ],
            },
            "atmosphere": [
                "If you can't find it here, it doesn't exist. Or it's in the black market alley.",
                "The economy of adventure. Where loot becomes gear and gear becomes survival.",
                "Loud, colorful, and slightly magical. Never buy the first thing you're offered.",
            ],
        },
        {
            "type": "enchanted_forest",
            "weight": 2,
            "tags": ["dangerous", "magical", "wilderness"],
            "name_patterns": ["The {adj} Wood", "{name} Forest", "The Feywild {noun}"],
            "sensory": {
                "sight": [
                    "Trees that glow faintly from within. Mushrooms the size of chairs. Paths that weren't there a moment ago.",
                    "Impossibly green. Flowers that turn to watch you pass. A stream running uphill.",
                    "Ancient oaks with faces that might be carvings or might be expressions. Fireflies in daylight.",
                ],
                "sound": [
                    "Birdsong in harmonies too complex for birds. Laughter from nowhere. Your name on the wind.",
                    "Running water that sounds like a melody. Leaves rustling in patterns. Silence that feels sentient.",
                    "Everything is slightly musical. The forest hums. It's beautiful and deeply wrong.",
                ],
                "smell": [
                    "Flowers you can't identify, sweet and intoxicating. Moss, honey, something wild.",
                    "The air tastes green. Rich earth, nectar, the ozone snap of ambient magic.",
                    "Like spring compressed into a single breath. Too perfect. Enchanted.",
                ],
                "touch": [
                    "The bark is warm. The moss is soft as velvet. The air tingles on your skin.",
                    "Magic prickles. Your hair stands up. Every surface feels alive.",
                    "Warm and cool at once. The path feels intentional under your feet, guiding you.",
                ],
            },
            "atmosphere": [
                "Beautiful and treacherous. The forest gives gifts and takes prices. Stay on the path.",
                "Fey territory. The rules are different here. Iron and cold iron and knowing your true name.",
                "Enchantment as environment. Wonderful, dangerous, and entirely indifferent to mortal concerns.",
            ],
        },
        {
            "type": "dragon_lair",
            "weight": 1,
            "tags": ["dangerous", "treasure"],
            "name_patterns": ["The {adj} Lair", "{name}'s Hoard", "The Dragon's {noun}"],
            "sensory": {
                "sight": [
                    "Gold. Mountains of it. Coins, chalices, armor, jewelry — a kingdom's ransom piled carelessly. And in the middle, scales.",
                    "A vast cavern, heat-shimmer in the air. Treasure scattered like an afterthought. Claw marks in solid stone.",
                    "Bones of previous visitors. Scorched walls. Gold coins fused together by dragonfire.",
                ],
                "sound": [
                    "Your heartbeat. The clink of coins shifting under enormous weight. Deep, slow breathing.",
                    "A rumble that might be a growl or just the dragon turning over. Echo of your footsteps on gold.",
                    "The scrape of scales on treasure. A sound like a furnace building pressure.",
                ],
                "smell": [
                    "Sulfur, hot metal, and the dry-paper smell of old magic. Smoke without fire.",
                    "Brimstone and gold-dust. The air itself feels singed.",
                    "The copper tang of treasure and the heat-distorted air of something that breathes fire.",
                ],
                "touch": [
                    "The floor is coins. Uneven, shifting. The heat presses against you like a wall.",
                    "Gold under your hands, warm from proximity to the dragon. Sweat on your palms.",
                    "The air burns your lungs slightly. Every surface radiates heat.",
                ],
            },
            "atmosphere": [
                "The ultimate risk-reward. The treasure is real. So is the dragon.",
                "Greed brought you here. Something else will determine if you leave.",
                "Awe, terror, and the impossible math of how much gold you can carry while running.",
            ],
        },
        {
            "type": "temple",
            "weight": 1,
            "tags": ["sacred", "safe"],
            "name_patterns": ["The Temple of {name}", "The {adj} Shrine", "The Sacred {noun}"],
            "sensory": {
                "sight": [
                    "Marble columns, eternal flames, and clerics in embroidered vestments. Stained glass tells old stories.",
                    "An altar glowing with divine light. Offering bowls. A healing font in the center.",
                    "Simple stone and honest craftsmanship. Not grand — genuine. The divine is quiet here.",
                ],
                "sound": [
                    "Chanting, soft and rhythmic. The crackle of holy flames. Peace as a sound.",
                    "Bells at intervals. Prayers murmured. The particular silence of a place that listens.",
                    "Holy water flowing. Sandals on stone. A hymn you almost remember from childhood.",
                ],
                "smell": [
                    "Incense, beeswax, dried flowers. The clean scent of magic used for healing.",
                    "Frankincense and myrrh. Stone and starlight. Sanctity has a smell.",
                    "Candle smoke, sacred herbs, the warm-bread smell of divine magic.",
                ],
                "touch": [
                    "Cool stone floor. The healing font water is warm. The air feels lighter here.",
                    "The altar stone hums under your fingertips. Something responds to your presence.",
                    "Clean air. The aches fade slightly. This place wants you well.",
                ],
            },
            "atmosphere": [
                "Sanctuary in the truest sense. Even monsters hesitate at the threshold.",
                "Healing, guidance, and a place to rest that doesn't charge by the night.",
                "The divine is present and paying attention. Whether that's comforting depends on your deeds.",
            ],
        },
        {
            "type": "crypt",
            "weight": 1,
            "tags": ["dangerous", "undead", "adventure"],
            "name_patterns": ["The {adj} Crypt", "The Tomb of {name}", "{name}'s Rest"],
            "sensory": {
                "sight": [
                    "Stone sarcophagi in rows. Cobwebs thick as curtains. Something moved — or the torchlight made it look like it did.",
                    "Carved walls depicting the honored dead. Floor tiles with pressure-plate edges. A door that shouldn't be open.",
                    "Bones arranged with unsettling care. Faded murals of death and judgment. Your light doesn't reach the ceiling.",
                ],
                "sound": [
                    "Dripping. The scrape of stone on stone. Your breathing, the loudest thing here.",
                    "The rattle of something that should be still. Wind from a passage you can't see.",
                    "Silence, then a click. Then silence again. The crypt is testing you.",
                ],
                "smell": [
                    "Dust, old stone, and the dry cold of deep underground. Something sweet and wrong.",
                    "Embalming herbs, centuries old. Mold. The absence of living air.",
                    "Death, but old death. Dried and settled. Unless something is fresher than it should be.",
                ],
                "touch": [
                    "The walls are damp. The floor tiles shift underfoot. The cold is bone-deep.",
                    "Spider silk across your face. The stone lid of a coffin is warm. That's wrong.",
                    "Every surface is gritty with age. Your torch keeps guttering from a draft you can't find.",
                ],
            },
            "atmosphere": [
                "The dead are supposed to stay dead. These might not have gotten the message.",
                "Treasure and traps, as promised. Plus the existential dread of being underground in a graveyard.",
                "Respect the dead. They might be watching. They might be hungry.",
            ],
        },
        {
            "type": "wizard_academy",
            "weight": 1,
            "tags": ["magical", "social", "safe"],
            "name_patterns": ["The {adj} Academy", "The Tower of {name}", "{name}'s Spire"],
            "sensory": {
                "sight": [
                    "A tower that's bigger inside than out. Books floating to reshelve themselves. A student accidentally on the ceiling.",
                    "Spiraling staircases, crystal orbs, star charts on every wall. Controlled chaos in academic form.",
                    "Chalk diagrams on everything — floors, walls, one student's face. Potions bubbling. Something is on fire. Nobody's concerned.",
                ],
                "sound": [
                    "Explosions (minor). Recitation of spell components. A familiar screeching. Chalk on slate.",
                    "The hum of active enchantments. Pages turning themselves. An argument about the correct pronunciation of 'fireball.'",
                    "Bubbling, crackling, the particular sigh of a spell that almost worked.",
                ],
                "smell": [
                    "Old books, new smoke, reagent herbs, and the ozone crackle of active magic.",
                    "Sulfur, lavender, iron filings, and burnt toast. The breakfast of wizards.",
                    "Ink, candle wax, potion fumes. Every floor smells different.",
                ],
                "touch": [
                    "The air vibrates faintly. Static in your hair. The books are warm.",
                    "The staircase railing moves. The walls pulse. This building is alive, or close to it.",
                    "Magical residue on every surface — a tingle, like touching your tongue to a battery.",
                ],
            },
            "atmosphere": [
                "Knowledge hoarded and shared in equal measure. Don't touch anything glowing.",
                "Where magic is mundane and mundane things are magical. Academia with fireballs.",
                "Brilliant, dangerous, slightly disorganized. Just like the wizards.",
            ],
        },
    ],

    "name_pools": {
        "adj": ["Golden", "Silver", "Ancient", "Crimson", "Emerald", "Iron",
                "Enchanted", "Burning", "Frozen", "Shadowed", "Crystal",
                "Stormborn", "Blessed", "Cursed", "Wandering"],
        "noun": ["Shield", "Crown", "Blade", "Dragon", "Phoenix", "Tower",
                 "Chalice", "Staff", "Gate", "Hammer", "Throne", "Ring"],
        "noun2": ["Griffin", "Serpent", "Eagle", "Lion", "Wolf", "Stag",
                  "Unicorn", "Basilisk", "Kraken", "Pegasus"],
        "name": ["Highcrest", "Thornwall", "Silverpeak", "Dragonmere",
                 "Oakenshire", "Ironhold", "Ravensreach", "Goldenvale",
                 "Stormhaven", "Crystalbrook", "Flamekeep", "Dawnspire",
                 "Moonwell", "Deepdelve", "Eldergrove"],
    },

    "npc_count": {"min": 5, "max": 10},
    "npc_archetypes": [
        {
            "role": "innkeeper",
            "voice": "innkeeper",
            "weight": 2,
            "location_type": "tavern",
            "names": ["Greta Barrelborn", "Old Tom", "Mirabel", "Gundar Kegfoot",
                      "Pip", "Rosalind", "Boffo", "Yenni", "Aldric", "Martha"],
            "personalities": [
                "Big laugh, bigger heart, biggest bar tab enforcement. Knows every rumor worth knowing.",
                "Retired adventurer. One eye, one story for every scar. Pours generous and judges silently.",
                "Cheerful, shrewd, motherly in a way that includes shoving you toward danger for your own good.",
            ],
            "knowledge_topics": ["local quests", "adventurer gossip", "bounty board updates", "directions"],
            "secret_types": ["retired hero", "hidden treasure map", "knows the dragon's weakness"],
            "default_disposition": "friendly",
        },
        {
            "role": "questgiver",
            "voice": "merchant",
            "weight": 2,
            "location_type": "guild_hall",
            "names": ["Aldric Quill", "The Guildmaster", "Selene Vex",
                      "Captain Harrow", "Dame Elspeth", "Magister Thorpe"],
            "personalities": [
                "All business, fair pay. Has seen too many adventurers die to get attached. Still does, every time.",
                "Enthusiastic about terrible jobs. Makes death traps sound like weekend getaways. Sincerely means well.",
                "Gruff, tested, reliable. If they say it pays well, it does. If they say it's dangerous, run.",
            ],
            "knowledge_topics": ["available quests", "monster weaknesses", "dungeon layouts", "ancient lore"],
            "secret_types": ["cursed by a quest gone wrong", "knows the real threat", "former villain"],
            "default_disposition": "neutral",
        },
        {
            "role": "blacksmith",
            "voice": "soldier",
            "weight": 1,
            "location_type": "marketplace",
            "names": ["Torgan", "Hilde Ironheart", "Emberhands", "Cole",
                      "Ferrit", "Red Marta"],
            "personalities": [
                "Few words, strong opinions about weapon maintenance. Respects anyone who takes care of their gear.",
                "Loud, proud, competitive. Every piece is their best work. Also, everything is on fire.",
                "Patient, precise. Treats metalwork like meditation. Will fix your sword but lecture you about the nick.",
            ],
            "knowledge_topics": ["weapons", "armor", "special materials", "old forging techniques"],
            "secret_types": ["can forge magical items", "hides a legendary weapon", "knows the ore's origin"],
            "default_disposition": "neutral",
        },
        {
            "role": "mysterious_stranger",
            "voice": "mystic",
            "weight": 1,
            "location_type": "tavern",
            "names": ["The Hooded Figure", "Zara", "Nobody", "Whisper",
                      "The Traveler", "Elowen"],
            "personalities": [
                "Speaks in riddles but they all turn out to be true. Knows your name without being told.",
                "Quiet, watchful, slightly amused. Drops hints like breadcrumbs. Vanishes between blinks.",
                "Appears when needed. Knows too much. The cloak never moves, even in wind.",
            ],
            "knowledge_topics": ["prophecy", "hidden paths", "ancient threats", "the player's destiny"],
            "secret_types": ["a god in disguise", "time traveler", "the last of an ancient order", "the villain's sibling"],
            "default_disposition": "open",
        },
        {
            "role": "guild_master",
            "voice": "soldier",
            "weight": 1,
            "location_type": "guild_hall",
            "names": ["Marshal Thane", "Grandmaster Vex", "Warden Ashfall",
                      "Commander Bright", "Lady Stormward", "Sir Galen"],
            "personalities": [
                "Scarred, steady, respected. Leads from experience. The rank was earned in blood.",
                "Strategic mind, warm demeanor. Remembers every adventurer's name. Writes letters to their families when needed.",
                "Tough, fair, exhausted. Runs the guild on willpower and coffee. Would die for any of them.",
            ],
            "knowledge_topics": ["guild operations", "major threats", "political situation", "old alliances"],
            "secret_types": ["failing health", "a debt to a dragon", "lost something in the dungeon", "knows the prophecy"],
            "default_disposition": "friendly",
        },
        {
            "role": "oracle",
            "voice": "mystic",
            "weight": 1,
            "location_type": "temple",
            "names": ["The Seer", "Pythia", "Brother Sight", "Grandmother Moon",
                      "Eld", "The Flame-Reader"],
            "personalities": [
                "Speaks in visions. Half of what they say is beautiful. Half is terrifying. All of it is true.",
                "Gentle, distant, sad. Sees what's coming and can't always stop it. The gift is also the curse.",
                "Eccentric, surprisingly funny. Delivers doom prophecies while making tea.",
            ],
            "knowledge_topics": ["the future", "divine will", "ancient evil", "the hero's path"],
            "secret_types": ["blind but sees everything", "slowly dying from the visions", "was the villain in a past life"],
            "default_disposition": "open",
        },
    ],

    "quest_patterns": [
        {
            "type": "investigation",
            "name_templates": ["The {adj} Mystery", "The {noun} of {name}", "What Lies Beneath"],
            "stages": 4,
            "stage_templates": [
                {"objective": "Hear the rumors at the {location}.", "location_type": "tavern"},
                {"objective": "Investigate the {location}.", "location_type": "enchanted_forest"},
                {"objective": "Explore the {destination}.", "location_type": "crypt"},
                {"objective": "Report your findings.", "location_type": "guild_hall"},
            ],
        },
        {
            "type": "fetch",
            "name_templates": ["The {adj} Quest", "Retrieve the {noun}", "{name}'s Commission"],
            "stages": 3,
            "stage_templates": [
                {"objective": "Accept the quest from {npc}.", "location_type": "guild_hall"},
                {"objective": "Find the {item} in the {location}.", "location_type": "dungeon_entrance"},
                {"objective": "Return to {npc} with the prize.", "location_type": "guild_hall"},
            ],
        },
        {
            "type": "faction_conflict",
            "name_templates": ["The {adj} Alliance", "Crown vs. Guild", "Choosing Your Oath"],
            "stages": 3,
            "stage_templates": [
                {"objective": "Hear both sides of the conflict.", "location_type": "tavern"},
                {"objective": "Investigate {npc}'s claims.", "location_type": "throne_room"},
                {"objective": "Make your stand.", "location_type": "any"},
            ],
        },
    ],

    "item_types": [
        {"category": "weapon", "tags": ["weapon"],
         "items": [
             {"name": "a longsword", "desc": "Good steel, leather grip. Reliable, unenchanted."},
             {"name": "a shortbow", "desc": "Elven design, smooth draw. Comes with a quiver of 20 arrows."},
             {"name": "a battleaxe", "desc": "Dwarven make. Heavy, balanced, slightly hungry-looking."},
             {"name": "a staff of oak", "desc": "Gnarled, ancient, warm to the touch. Maybe just wood. Maybe not."},
         ]},
        {"category": "tool", "tags": ["tool"],
         "items": [
             {"name": "a rope of climbing", "desc": "50 feet, silk-strong. Ties and unties on command."},
             {"name": "thieves' tools", "desc": "Picks, tension wrench, mirror on a stick. Professional grade."},
             {"name": "a healer's kit", "desc": "Bandages, salves, needle and thread. Ten uses, more or less."},
             {"name": "a torch bundle", "desc": "Six torches. One hour each. The first one's already lit."},
         ]},
        {"category": "consumable", "tags": ["consumable", "medical"],
         "items": [
             {"name": "a healing potion", "desc": "Red liquid, warm to the touch. Tastes like cinnamon and hope."},
             {"name": "a scroll of identify", "desc": "Single use. The runes glow when you need them."},
             {"name": "trail rations", "desc": "Hardtack, jerky, dried fruit. Five days' worth. Not exciting."},
         ]},
        {"category": "clue", "tags": ["clue", "quest_item"],
         "items": [
             {"name": "a treasure map", "desc": "Faded parchment, X marks the spot. The ink shimmers in moonlight."},
             {"name": "an ancient rune stone", "desc": "Palm-sized, warm, covered in symbols that shift when you're not looking."},
             {"name": "a quest notice", "desc": "Parchment from the guild board. Official seal, decent reward, ominous wording."},
             {"name": "a mysterious key", "desc": "Black iron, ornate. It hums near dungeon doors."},
         ]},
    ],

    "faction_types": [
        {
            "type": "kingdom",
            "name_templates": ["The Kingdom of {name}", "The {adj} Crown", "The {name} Realm"],
            "goals": ["Maintain order.", "Defend the borders.", "Keep the throne."],
            "default_reputation": "neutral",
        },
        {
            "type": "guild",
            "name_templates": ["The Adventurers' Guild", "The {adj} Order", "The {noun} Company"],
            "goals": ["Complete contracts.", "Protect members.", "Grow influence."],
            "default_reputation": "friendly",
        },
        {
            "type": "cult",
            "name_templates": ["The Cult of {name}", "The {adj} Circle", "The {noun} Devoted"],
            "goals": ["Awaken the ancient one.", "Gather artifacts.", "Convert or destroy."],
            "default_reputation": "unknown",
        },
    ],

    "encounter_types": [
        {
            "type": "combat",
            "weight": 2,
            "location_tags": ["dangerous", "adventure", "undead"],
            "enemy_templates": [
                {"name": "a goblin raiding party", "desc": "Three goblins with rusty swords and bad attitudes. One has a shield.",
                 "stats": {"health": 4, "damage": 2, "speed": "fast"},
                 "behavior": "Ambush, swarm, retreat if two fall."},
                {"name": "a skeletal guardian", "desc": "Animated bones in ancient armor. Blue light in the eye sockets.",
                 "stats": {"health": 6, "damage": 3, "speed": "slow"},
                 "behavior": "Guards the door. Fights until destroyed. Reassembles once."},
                {"name": "a young dragon", "desc": "Scales like hammered bronze. The size of a horse. It's annoyed you're here.",
                 "stats": {"health": 15, "damage": 6, "speed": "fast"},
                 "behavior": "Breath weapon first, then claw and bite. Takes flight if badly wounded."},
            ],
            "tone_templates": [
                "Tactical, exciting, consequential. Every action matters. Roll initiative.",
                "Cinematic combat with real stakes. Describe the hits, feel the misses.",
            ],
        },
        {
            "type": "discovery",
            "weight": 3,
            "location_tags": ["magical", "treasure", "sacred"],
            "tone_templates": [
                "Wonder and mystery. The world is bigger than the party knew. Let the reveal breathe.",
                "Gradual unveiling. Clues snap into place. The map makes sense now.",
            ],
        },
        {
            "type": "dialogue",
            "weight": 2,
            "location_tags": ["social", "authority"],
            "tone_templates": [
                "Roleplay-rich. NPCs have wants, fears, and angles. Let the party charm, intimidate, or persuade.",
                "The conversation is the encounter. What's said here changes the quest.",
            ],
        },
    ],

    "world_rules_template": {
        "setting": "High-fantasy medieval. Magic is real, common enough to be useful, rare enough to be special. Gods exist and occasionally pay attention. Monsters are a fact of life — that's why there are adventurers.",
        "tone": "Adventurous, warm, dangerous. The world is worth saving. The party is worth believing in. Dark moments earn the triumphant ones.",
        "era": "Generic medieval fantasy. Swords, shields, castles, and dungeons. Magic replaces technology where needed. The printing press exists (for quest notices).",
        "magic_system": "Vancian-adjacent. Wizards study spells, clerics pray for them, sorcerers just do it. Magic has rules but those rules are bendable. Wild magic exists and is as fun as it sounds.",
        "combat_rules": {
            "style": "Turn-based feel with narrative flair. Positioning, teamwork, and creative use of abilities.",
            "lethality": "moderate — adventurers are tough but not invincible",
            "healing": "potions, cleric spells, rest. A good healer changes everything.",
            "note": "Combat should feel like a tabletop encounter — tactical, dramatic, and occasionally hilarious.",
        },
        "exploration_rules": {
            "style": "Dungeon-crawling, overland travel, and urban investigation. Check for traps. Always check for traps.",
            "discovery": "Reward curiosity, perception, and creative problem-solving.",
            "danger": "The dungeon is lethal. The wilderness is unpredictable. Towns are safe-ish.",
        },
        "dialogue_rules": {
            "style": "NPCs are characters, not quest dispensers. They have lives, opinions, and bad days.",
            "trust": "Reputation matters. The bard's charisma check matters more.",
            "information": "Lore rewards the curious. Not everything is a quest hook — some things are just worldbuilding.",
        },
    },

    "player_defaults": {
        "name": "the adventurer",
        "stats": {"health": 12, "strength": 6, "dexterity": 6, "wisdom": 5},
        "starting_items": [
            {"id": "adventurer_pack", "name": "an adventurer's pack",
             "description": "Bedroll, rations, tinderbox, rope, and a waterskin. The essentials."},
            {"id": "short_sword", "name": "a short sword",
             "description": "Good steel. Nothing fancy. Gets the job done."},
            {"id": "wooden_shield", "name": "a wooden shield",
             "description": "Oak, iron-rimmed. One good hit away from character."},
            {"id": "gold_pouch", "name": "a pouch of gold coins",
             "description": "Fifty gold pieces. Enough to start. Not enough to retire."},
        ],
    },
}
