# Text Adventures for Mortals

A procedural text adventure engine with Dwarf Fortress-level simulation depth across multiple genres. Generate entire worlds, then play them.

## Genres

| Genre | Style | Topology |
|-------|-------|----------|
| `dark-fantasy` | The Witcher / folk horror | Branching paths |
| `modern-crime` | GTA V / The Wire | Urban grid |
| `high-fantasy` | Middle Earth / epic quest | Hub and spoke |
| `space-opera` | Mass Effect / military sci-fi | Star cluster |
| `post-apocalyptic` | Fallout / wasteland survival | Branching paths |

Each genre has rich sensory detail pools, NPC archetypes with distinct voices, quest patterns, faction types, and world rules.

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
```

## What Gets Generated

Each world creates 9 files:

| File | Contents |
|------|----------|
| `locations.yaml` | Location graph with sensory details, connections, states |
| `npcs.yaml` | NPCs with personalities, knowledge, secrets, voice profiles |
| `quests.yaml` | Multi-stage quest chains referencing real locations and NPCs |
| `items.yaml` | Weapons, tools, consumables, clue items |
| `factions.yaml` | Faction goals, territory, player reputation |
| `encounters.yaml` | Combat, discovery, and dialogue encounters with triggers |
| `world_rules.yaml` | Setting, tone, combat/exploration/dialogue rules |
| `player.yaml` | Starting stats, inventory, location |
| `simulation.yaml` | NPC schedules, relationships, faction dynamics |

## Simulation

The engine runs a living world simulation between turns:

- **NPC Schedules** — NPCs move between locations based on time of day (dawn, morning, afternoon, evening, night, late night)
- **NPC Relationships** — 10 relationship types (ally, rival, mentor, debtor, etc.) that drift over time
- **Faction Dynamics** — Territory control, inter-faction relations, raids, diplomacy, trade negotiations
- **World Events** — Weather, arrivals, rumors, disturbances, opportunities

## Architecture

```
cli.py                  # Multi-game CLI (new, list, play, map, status, delete)
game_registry.py        # Game management (~/.rpg_engine/games.yaml)
world_generator.py      # Procedural world generation from genre templates
map_renderer.py         # ASCII map rendering (BFS placement)
simulation.py           # Living world simulation (schedules, relationships, factions, events)
game_master.py          # Game loop orchestrator (14-step turn pipeline)
game_state.py           # YAML state management (event-sourced)
scene_engine.py         # Narrative prompt assembly
action_resolver.py      # Player input parsing and resolution
trigger_engine.py       # Structured condition evaluation (17 condition types)
session.py              # Turn tracking, conversation history, save/load
npc_voice.py            # Voice archetype system
world_validator.py      # Setting consistency checking
narrative_analyzer.py   # Prose quality analysis

genre_templates/        # World generation blueprints
  dark_fantasy.py       # Witcher-style (folk horror, low magic)
  modern_crime.py       # GTA-style (urban crime, gangs, corrupt cops)
  high_fantasy.py       # Middle Earth-style (epic quest, multiple races)
  space_opera.py        # Mass Effect-style (military sci-fi, alien politics)
  post_apocalyptic.py   # Fallout-style (wasteland, scavengers, radiation)
```

All modules except `game_master.py` are pure functions operating on data dicts. No global state, no side effects, fully composable.

## In-Game Commands

```
<action>    Describe what you want to do ("talk to maren about thornwood")
save        Save your game
status      Show game status
inventory   Check your pack
quests      Show active quests
map         Show ASCII map
history     Review recent conversation
help        Show commands
quit        End the game
```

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
