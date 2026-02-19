# RPG Engine — Text-Based RPG Framework Architecture

## Core Concept

**Narrative on action, not narrative on read.** World rules, NPC voices, and setting tone are front-loaded into generation prompts. The game world is decomposed into queryable YAML data. The LLM generates narrative with full context assembled from flat files. Session state (conversation history, turn tracking) is maintained separately and injected into prompts for continuity.

Repurposed from the Writer's Hand fiction writing pipeline. Same philosophy: event-sourced state, YAML-driven data, parallel-safe context resolution.

## The Context Problem (Solved)

RPG narrative agents hit context limits. The data model solves this: each scene gets a **game context** that resolves all references from YAML files. An agent narrating a tavern encounter doesn't need the full world history. It gets exactly what it needs — location sensory profile, NPC states, active quests, player inventory, world rules, conversation history — assembled programmatically.

## Data Model

### Core Entities (stored as YAML)

| Entity | File | Tracks | Changes by |
|--------|------|--------|------------|
| **Locations** | `locations.yaml` | Places with sensory profiles, connections, state | Discovery + events |
| **NPCs** | `npcs.yaml` | Characters with personality, voice, knowledge, disposition | Player interaction |
| **Quests** | `quests.yaml` | Quest arcs (stages, triggers, conditions, outcomes) | Stage progression |
| **Items** | `items.yaml` | Objects with properties, lore, mechanical effects | Acquisition + use |
| **Factions** | `factions.yaml` | Groups with goals, relationships, reputation tracks | Player actions |
| **Encounters** | `encounters.yaml` | Pre-built or procedural event templates with conditions | Trigger conditions |
| **World Rules** | `world_rules.yaml` | Setting physics, magic system, social norms | Mostly static |
| **Player State** | `player.yaml` | Stats, inventory, relationships, knowledge, history | Every action |

### Session State (per-session, not in game data)

| Data | Stored In | Purpose |
|------|-----------|---------|
| **Turn counter** | `session.py` | Track game progress |
| **Conversation history** | `session.py` | LLM continuity (sliding window) |
| **Session flags** | `session.py` | Track fired encounters, visited areas |
| **Session stats** | `session.py` | Analytics (actions by type, NPCs met, etc.) |
| **Active scene** | `session.py` | Current scene type and context |

### Embedded Fields (on encounter/scene contexts, not separate files)

- **`tone_direction`** — atmosphere, pacing, tension level, humor allowance
- **`information_state`** — what the player knows/doesn't, NPC knowledge gaps, dramatic irony

## How It Works

```
1. Author creates world data (locations, NPCs, quests, items, factions, rules)
2. Engine loads world state from YAML + session state
3. Player issues action (free text)
4. Action resolver (STATE-AWARE):
   a. Match entity names from game state (NPCs, items, locations)
   b. Split compound actions ("sit down and order food")
   c. Extract topic, direction, social disposition
   d. Validate against current state (is the NPC here? is the path blocked?)
   e. Determine outcome (success/partial/fail + consequences)
5. Trigger engine:
   a. Evaluate encounter conditions (structured + fuzzy fallback)
   b. Evaluate quest stage triggers
   c. Apply consequences (learn facts, change dispositions, advance quests)
6. Scene engine:
   a. Resolve all references (location, NPC states, quest context,
      player state, world rules, tone direction)
   b. Inject conversation history from session
   c. Inject triggered events (encounters, quest advances)
   d. Assemble narrative prompt
   e. Send to LLM for prose generation
7. State updater:
   a. Apply action consequences to game state
   b. Record turn in session history
   c. Auto-save periodically
8. Output narrative to player
9. Loop back to step 3
```

## Key Design Decisions

- **YAML over JSON** — human-readable, author-editable, parseable by pipeline
- **Event-sourced state** — NPC dispositions, quest stages, faction standings track transitions, not snapshots. Current state = latest transition before current game time.
- **State-aware action parsing** — the action resolver knows about NPCs, items, and locations in the current game state. "Talk to maren about drinks" correctly splits into target=maren, topic=drinks by matching entity names before generic extraction.
- **Dual trigger system** — encounters and quests support both structured conditions (machine-parseable: `at_location`, `has_item`, `npc_disposition`, etc.) and fuzzy text matching (fallback for human-readable trigger strings). Structured conditions are evaluated first.
- **Session persistence** — full session state (turns, conversation, flags, stats) saves to YAML. Snapshots capture session + game state together for exact restoration.
- **NPC voice profiles** — each NPC has speech patterns, vocabulary constraints, knowledge boundaries. Generated dialogue must pass voice consistency checks.
- **World register validation** — setting-appropriate vocabulary is enforced. A medieval fantasy RPG shouldn't generate "the NPC updated his database."
- **Tone direction per scene** — controls whether a scene is tense, comedic, solemn, etc. Prevents tonal whiplash.
- **Player knowledge tracking** — the engine knows what the player has learned. NPCs can reference shared knowledge, avoid spoilers, or lie convincingly.
- **Separation of mechanics and narrative** — action resolution (did the lockpick work?) is separate from narration (how is the success/failure described?). Mechanics first, prose second.
- **Procedural scalability** — every entity has generic state tracking (`set_entity_state`). Region states, NPC states, item states all trackable by ID. New entities just need to follow the same YAML format.

## Module Map

| Module | Role | Adapted From |
|--------|------|-------------|
| `game_master.py` | Main orchestrator, game loop, CLI | `writers_hand.py` |
| `game_state.py` | World/player/quest state management + persistence | NEW |
| `session.py` | Turn tracking, conversation history, session persistence | NEW |
| `trigger_engine.py` | Encounter + quest trigger evaluation | NEW |
| `scene_engine.py` | Resolve state → narrative prompt | `scene_writer.py` |
| `action_resolver.py` | Player action → outcome (state-aware) | `revision_agent.py` |
| `npc_voice.py` | NPC voice profiles + consistency | `voice_checker.py` |
| `world_validator.py` | Setting register enforcement | `register_validator.py` |
| `narrative_analyzer.py` | Output quality checking | `analyze_prose.py` |

## Trigger Condition Types

The trigger engine supports these condition evaluators:

| Condition | Params | Checks |
|-----------|--------|--------|
| `at_location` | `location` | Player is at a specific location |
| `action_type` | `type` | Last action was of a specific type |
| `action_target` | `target` | Last action targeted a specific entity |
| `action_topic` | `topic` | Last action topic contains keyword |
| `has_item` | `item_id` | Player has a specific item |
| `missing_item` | `item_id` | Player does NOT have an item |
| `knows_fact` | `fact_id` | Player knows a specific fact |
| `not_knows_fact` | `fact_id` | Player doesn't know a fact |
| `npc_disposition` | `npc_id`, `state` | NPC has specific disposition |
| `quest_status` | `quest_id`, `status` | Quest is in specific status |
| `quest_stage` | `quest_id`, `stage` | Quest is at specific stage |
| `faction_reputation` | `faction_id`, `min_level` | Faction rep meets threshold |
| `session_flag` | `flag` | Session has a flag set |
| `not_session_flag` | `flag` | Session doesn't have a flag |
| `turn_count` | `min` | Turn count meets threshold |
| `location_state` | `location_id`, `state` | Location is in specific state |
| `text_contains` | `keywords` (list) | Player input contains keyword |

## File Locations

- Architecture doc: `rpg_engine/ARCHITECTURE.md` (this file)
- Game data: `rpg_engine/game_data/` (per-game YAML files)
- Session saves: `rpg_engine/game_data/saves/` (auto-created)
- World presets: Built into `world_validator.py`

## CLI Commands

```
python3 game_master.py play game_data/         # Start new game
python3 game_master.py resume game_data/       # Resume saved session
python3 game_master.py test game_data/ "..."   # Test action pipeline
python3 game_master.py scene game_data/        # Generate scene prompt
python3 game_master.py status game_data/       # World state summary
python3 game_master.py validate file --preset  # Register validation
python3 game_master.py npc <archetype>         # Voice profile
python3 game_master.py analyze file            # Narrative quality
```
