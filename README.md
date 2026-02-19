# Text Adventures for Mortals

```
    _____         _
   |_   _|____  _| |_
     | |/ _ \ \/ / __|
     | |  __/>  <| |_
     |_|\___/_/\_\\__|
    ___      _                 _
   / _ \  __| |_   _____ _ __| |_ _   _ _ __ ___  ___
  / /_\ \/ _` \ \ / / _ \ '_ \ __| | | | '__/ _ \/ __|
 / /_\\ \ (_| |\ V /  __/ | | | |_| |_| | | |  __/\__ \
 \____/\__,_| \_/ \___|_| |_|\__|\__,_|_|  \___||___/
   __              __  __            _        _
  / _| ___  _ __  |  \/  | ___  _ __| |_ __ _| |___
 | |_ / _ \| '__| | |\/| |/ _ \| '__| __/ _` | / __|
 |  _| (_) | |    | |  | | (_) | |  | || (_| | \__ \
 |_|  \___/|_|    |_|  |_|\___/|_|   \__\__,_|_|___/
```

A procedural text adventure engine with Dwarf Fortress-level simulation depth. Generate entire worlds, then play them.

```
+------------------+     +------------------+     +------------------+
|* The Thornbound .| ----|? The Chapel of G.| ----|! Crimson Blackho.|
|  You are here    |     |  Something waits |     |  Danger ahead    |
+---------|--------+     +---------|--------+     +------------------+
          |                        |
+------------------+     +------------------+
|  Dunhaven's Rest | ----|  The Old Bridge  |
|  .               |     |                  |
+------------------+     +------------------+
```

## Genres

| Genre | Style | Vibe |
|-------|-------|------|
| `dark-fantasy` | The Witcher / folk horror | Mud, blood, and bad decisions |
| `high-fantasy` | Middle Earth / epic quest | Swords, thrones, ancient evil |
| `dnd` | Classic D&D / dungeon crawl | Taverns, dungeons, loot |
| `modern-crime` | GTA V / The Wire | Concrete, cash, and consequences |
| `cyberpunk` | Blade Runner / Neuromancer | Neon, chrome, and corporate rot |
| `space-opera` | Mass Effect / military sci-fi | Stars, aliens, hard choices |
| `post-apocalyptic` | Fallout / wasteland survival | Rust, rads, and scrounging |

Each genre ships with sensory detail pools, NPC archetypes with distinct voices, quest patterns, faction types, and world rules.

## Quick Start

```bash
pip install pyyaml

# List available genres
python3 cli.py genres

# Generate a world
python3 cli.py new dark-fantasy --name "The Hollow Throne"

# Play
python3 cli.py play hollow

# Show ASCII map
python3 cli.py map hollow

# World state summary
python3 cli.py status hollow

# List all games
python3 cli.py list

# Delete a game
python3 cli.py delete hollow
```

Seeds are supported for reproducible worlds:

```bash
python3 cli.py new space-opera --name "The Drift" --seed 42
```

## What Gets Generated

```
 ___________________________________
|          |          |              |
| 13 locs  |  7 NPCs |  3 quests    |
|__________|__________|______________|
|          |          |              |
| 11 items | 3 factions| 5 encounters|
|__________|__________|______________|
```

Each world creates 9 YAML files:

| File | Contents |
|------|----------|
| `locations.yaml` | Location graph with sensory details, connections, states |
| `npcs.yaml` | NPCs with personalities, knowledge, secrets, voice profiles |
| `quests.yaml` | Multi-stage quest chains with structured trigger conditions |
| `items.yaml` | Weapons, tools, consumables, clue items |
| `factions.yaml` | Faction goals, territory, player reputation |
| `encounters.yaml` | Combat, discovery, and dialogue encounters wired to quests |
| `world_rules.yaml` | Setting, tone, combat/exploration/dialogue rules |
| `player.yaml` | Starting stats, inventory, location |
| `simulation.yaml` | NPC schedules, relationships, faction dynamics |

## Quests

Quests activate through player actions, not just by walking into a room.

```
  [inactive]                    [active]                     [completed]
      |                            |                              |
      |   talk to quest giver      |   complete stage objectives  |
      +--------------------------->+----------------------------->+
                                   |                              |
                                   |   "Talk to Maren"            |
                                   |   "Investigate the ruins"    |
                                   |   "Search for the artifact"  |
                                   |   "Return to the tavern"     |
```

- **Stage 0** always requires talking to an NPC — the quest giver
- **Middle stages** require the right action at the right place: `talk`, `look`, or `take`
- **Final stages** of fetch/escort quests complete on arrival
- Dialogue and discovery encounters can advance quests automatically
- The trigger engine supports 17 condition types for rich quest logic

## Simulation

The engine runs a living world between turns:

```
  dawn     morning    afternoon    evening     night     late night
   |          |           |           |          |           |
   v          v           v           v          v           v
  NPCs move between locations based on schedules
  Relationships drift (ally, rival, mentor, debtor...)
  Factions raid, trade, negotiate, expand territory
  Weather shifts, rumors spread, strangers arrive
```

## Pathfinding

Players can travel to any location by name. The engine BFS-pathfinds through the map and moves one hop per turn:

```
> go to the chapel

  Heading toward The Chapel of Greypine (via The Old Bridge, 2 stops).
```

## In-Game Commands

```
  ,________________________________________________,
  |                                                |
  |  <action>    "talk to maren about thornwood"   |
  |  save        Save your game                    |
  |  status      Show game status                  |
  |  inventory   Check your pack                   |
  |  quests      Show active quests                |
  |  map         Show ASCII map                    |
  |  history     Review recent conversation        |
  |  help        Show commands                     |
  |  quit        End the game                      |
  |________________________________________________|
```

## Architecture

```
cli.py                  # Multi-game CLI (new, list, play, map, status, delete)
game_registry.py        # Game management (~/.rpg_engine/games.yaml)
world_generator.py      # Procedural world generation from genre templates
map_renderer.py         # ASCII map rendering (BFS placement)
simulation.py           # Living world (schedules, relationships, factions, events)
game_master.py          # Game loop orchestrator (14-step turn pipeline)
game_state.py           # YAML state management + BFS pathfinding
scene_engine.py         # Narrative prompt assembly
action_resolver.py      # Player input parsing, validation, and resolution
trigger_engine.py       # Structured condition evaluation (17 condition types)
session.py              # Turn tracking, conversation history, save/load
npc_voice.py            # Voice archetype system
world_validator.py      # Setting consistency checking
narrative_analyzer.py   # Prose quality analysis

genre_templates/        # World generation blueprints
  dark_fantasy.py       #   Witcher-style (folk horror, low magic)
  high_fantasy.py       #   Middle Earth-style (epic quest, multiple races)
  dnd.py                #   Classic D&D (dungeon crawl, taverns, loot)
  modern_crime.py       #   GTA-style (urban crime, gangs, corrupt cops)
  cyberpunk.py          #   Blade Runner-style (neon, megacorps, implants)
  space_opera.py        #   Mass Effect-style (military sci-fi, alien politics)
  post_apocalyptic.py   #   Fallout-style (wasteland, scavengers, radiation)
```

All modules except `game_master.py` are pure functions operating on data dicts. No global state, no side effects, fully composable.

## Adding a Genre

Create a new file in `genre_templates/` exporting a `TEMPLATE` dict. See `dark_fantasy.py` for the full structure. Register it in `genre_templates/__init__.py`.

A template defines:
- Location types with sensory detail pools (sight, sound, smell, touch)
- NPC archetypes with personalities, knowledge topics, and secrets
- Quest patterns with stage templates
- Item, faction, and encounter types
- World rules (setting, tone, combat/exploration/dialogue)
- Player defaults (stats, starting items)

## Requirements

- Python 3.10+
- PyYAML

## License

Do whatever you want with it.

```
    _____
   / ____|
  | |  __  ___
  | | |_ |/ _ \
  | |__| | (_) |
   \_____|\___/
         _                 _
   _ __ | | __ _ _   _    (_) __ _
  | '_ \| |/ _` | | | |  | |/ _` |
  | |_) | | (_| | |_| |  | | (_| |
  | .__/|_|\__,_|\__, |  |_|\__,_|
  |_|            |___/
```
