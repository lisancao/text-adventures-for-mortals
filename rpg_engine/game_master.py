#!/usr/bin/env python3
"""
The Game Master — Main orchestrator for the text-based RPG engine.

Full game loop with session persistence, trigger evaluation,
conversation history, and narrative prompt assembly.

Commands:
  play <game_dir>           Start an interactive game session
  resume <game_dir>         Resume a saved session
  test <game_dir>           Run a test action through the full pipeline
  scene <game_dir>          Generate a scene prompt from current state
  validate <file> --preset  Check narrative text against a world setting
  npc <archetype>           Show an NPC voice profile
  status <game_dir>         Show game state summary
  analyze <file>            Analyze narrative quality of a text file

Usage:
  python3 game_master.py play game_data/
  python3 game_master.py resume game_data/
  python3 game_master.py test game_data/ "talk to maren about thornwood"
  python3 game_master.py scene game_data/ --type exploration
  python3 game_master.py validate output.md --preset dark-fantasy
  python3 game_master.py status game_data/
"""

import argparse
import sys
import time
from pathlib import Path

from rpg_engine.game_state import (
    load_game_data, save_full_state, get_player, get_location,
    get_npcs_at_location, get_active_quests, get_quest_stage, get_npc,
    record_event, get_world_summary,
)
from rpg_engine.scene_engine import (
    resolve_scene_context, resolve_dialogue_context, resolve_combat_context,
    build_narrative_prompt,
)
from rpg_engine.action_resolver import (
    classify_action, validate_action, resolve_outcome, apply_consequences,
)
from rpg_engine.session import (
    new_session, start_turn, record_turn, save_session, load_session,
    list_saves, create_snapshot, get_conversation_context, get_action_summary,
    set_flag, get_flag, has_flag, set_active_scene, get_active_scene,
)
from rpg_engine.trigger_engine import (
    evaluate_all, apply_all_triggers, apply_encounter_effects, apply_quest_trigger,
)
from rpg_engine.npc_voice import (
    VOICE_ARCHETYPES, build_voice_instructions, format_voice_report,
)
from rpg_engine.world_validator import (
    PRESETS as WORLD_PRESETS, load_preset, validate_text,
    format_validation_report,
)
from rpg_engine.narrative_analyzer import (
    analyze_narrative, score_narrative, format_report as format_quality_report,
)
from rpg_engine.simulation import (
    advance_simulation, format_simulation_events,
    load_simulation_state, save_simulation_state,
)

ENGINE_DIR = Path(__file__).parent


# ---------------------------------------------------------------------------
# Game loop
# ---------------------------------------------------------------------------

def run_play(args):
    """Interactive game loop with full integration."""
    import random as _random

    game_dir = args.game_dir
    data = load_game_data(game_dir)
    player = get_player(data)

    if not player:
        print("Error: No player.yaml found in game data.")
        sys.exit(1)

    # Load simulation state.
    sim_state = load_simulation_state(game_dir) or {}
    sim_rng = _random.Random()

    # Create new session.
    session = new_session(game_dir, player_name=player.get("name", "unknown"))
    _print_banner(player, data, session)

    # Generate and display opening scene.
    _narrate_opening(data, session)

    # Main game loop.
    _game_loop(data, session, game_dir, sim_state, sim_rng)


def run_resume(args):
    """Resume a saved session."""
    import random as _random

    game_dir = args.game_dir
    saves = list_saves(game_dir)

    if not saves:
        print("No saved sessions found. Starting new game...")
        args.command = "play"
        run_play(args)
        return

    print("Saved sessions:")
    for i, save in enumerate(saves):
        print(f"  [{i + 1}] Turn {save['turn']:3d} — {save['last_played']} (id: {save['session_id']})")

    print(f"  [n] New game")

    try:
        choice = input("\nSelect session: ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    if choice.lower() == 'n':
        args.command = "play"
        run_play(args)
        return

    try:
        idx = int(choice) - 1
        if 0 <= idx < len(saves):
            session = load_session(saves[idx]["file"])
            data = load_game_data(game_dir)
            player = get_player(data)

            # Load simulation state.
            sim_state = load_simulation_state(game_dir) or {}
            sim_rng = _random.Random()

            print(f"\nResuming session {session['session_id']} at turn {session['turn']}.")
            _print_banner(player, data, session)

            # Show recent conversation context.
            ctx = get_conversation_context(session, max_turns=3)
            if ctx:
                print("\n  Previously...")
                for line in ctx.split('\n')[1:]:  # Skip header.
                    print(f"  {line}")
                print()

            _game_loop(data, session, game_dir, sim_state, sim_rng)
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid selection.")


def _game_loop(data: dict, session: dict, game_dir: str,
               sim_state: dict = None, sim_rng=None):
    """The core game loop."""
    if sim_state is None:
        sim_state = {}

    while True:
        try:
            player_input = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGame ended.")
            break

        if not player_input:
            continue

        # Meta commands.
        if player_input.lower() in ("quit", "exit", "q"):
            print("\nGame ended.")
            break

        if player_input.lower() == "save":
            _do_save(session, data, game_dir, sim_state)
            continue

        if player_input.lower() == "status":
            _show_status(data, session)
            continue

        if player_input.lower() in ("help", "?"):
            _show_help()
            continue

        if player_input.lower() == "history":
            ctx = get_conversation_context(session, max_turns=10)
            print(ctx if ctx else "  No conversation history yet.")
            print()
            continue

        if player_input.lower() == "inventory":
            _show_inventory(data)
            continue

        if player_input.lower() == "map":
            from rpg_engine.map_renderer import render_ascii_map
            player = get_player(data)
            print()
            print(render_ascii_map(data, player_location=player.get("location", "")))
            print()
            continue

        if player_input.lower() == "quests":
            _show_quests(data)
            continue

        # --- Process game action ---
        _process_turn(player_input, data, session, game_dir,
                      sim_state, sim_rng)


def _process_turn(player_input: str, data: dict, session: dict, game_dir: str,
                   sim_state: dict = None, sim_rng=None):
    """Process a single player turn through the full pipeline."""
    t0 = time.time()

    # 1. Start the turn.
    turn = start_turn(session)

    player = get_player(data)
    location_id = player.get("location", "")

    # 1b. Advance simulation (NPC schedules, faction dynamics, world events).
    sim_events_text = ""
    if sim_state:
        sim_result = advance_simulation(
            data, turn,
            schedules=sim_state.get("schedules"),
            relationships=sim_state.get("relationships"),
            faction_territories=sim_state.get("faction_territories"),
            faction_relations=sim_state.get("faction_relations"),
            rng=sim_rng,
        )
        sim_events_text = format_simulation_events(sim_result, location_id)
        if sim_events_text:
            print(f"\n  {sim_events_text.replace(chr(10), chr(10) + '  ')}")

    # 2. Classify the action (state-aware).
    action = classify_action(player_input, data)

    # 3. Validate against current state.
    validated = validate_action(action, data)
    if not validated["valid"]:
        print(f"\n  {validated['reason']}\n")
        # Still record the failed attempt.
        record_turn(session, {
            "player_input": player_input,
            "action": action,
            "outcome": {"result": "blocked", "consequences": []},
            "narrative": validated["reason"],
            "location": location_id,
        })
        return

    # 4. Resolve outcome.
    outcome = resolve_outcome(validated, data)

    # 5. Apply consequences to game state.
    consequence_log = []
    if outcome.get("consequences"):
        consequence_log = apply_consequences(outcome["consequences"], data)

    # 6. Evaluate triggers (encounters, quest advancement).
    fired = evaluate_all(data, action, session)
    trigger_log = apply_all_triggers(fired, data, session)

    # 7. Build triggered events for the narrative prompt.
    triggered_events = _build_triggered_events(fired, data)

    # 8. Determine scene type.
    scene_type = _determine_scene_type(action, fired)

    # 9. Build the full narrative prompt.
    context = resolve_scene_context(data, scene_type=scene_type, session=session)
    context["triggered_events"] = triggered_events
    if sim_events_text:
        context["simulation_events"] = sim_events_text

    # For dialogue, enrich with target NPC.
    if scene_type == "dialogue" and validated.get("resolved_target"):
        npc = get_npc(data, validated["resolved_target"])
        if npc:
            from rpg_engine.scene_engine import _resolve_npc_full
            context["dialogue_target"] = _resolve_npc_full(data, npc)

    prompt = build_narrative_prompt(context, action=player_input, outcome=outcome)

    # 10. Track the scene.
    set_active_scene(session, scene_type, {
        "location": player.get("location", location_id),
        "action_type": action.get("action_type", ""),
    })

    # 11. Display results.
    elapsed = time.time() - t0

    # Show what happened mechanically.
    _display_turn_result(action, outcome, consequence_log, trigger_log, elapsed, len(prompt))

    # 12. Record the turn (narrative would come from LLM in a full system).
    record_turn(session, {
        "player_input": player_input,
        "action": action,
        "outcome": outcome,
        "narrative": outcome.get("description", ""),
        "location": player.get("location", location_id),
        "prompt_size": len(prompt),
        "triggered": {
            "encounters": [e.get("id") for e in fired.get("encounters", [])],
            "quests": [qt["quest"].get("id") for qt in fired.get("quest_triggers", [])],
        },
    })

    # 13. Auto-save every 10 turns.
    if session["turn"] % 10 == 0:
        save_session(session)

    # 14. Print the prompt (for now — in a full system this goes to an LLM).
    print(f"\n  --- NARRATIVE PROMPT ({len(prompt)} chars) ---")
    _print_prompt_summary(prompt)
    print()


def _display_turn_result(action, outcome, consequence_log, trigger_log,
                         elapsed, prompt_size):
    """Display the mechanical results of a turn."""
    action_type = action.get("action_type", "?")
    target = action.get("target", "")
    topic = action.get("topic", "")
    result = outcome.get("result", "?")

    # Action summary.
    parts = [f"  [{action_type}]"]
    if target:
        parts.append(target)
    if topic:
        parts.append(f"(about: {topic})")
    parts.append(f"-> {result}")
    print("\n" + " ".join(parts))

    # Consequences.
    for entry in consequence_log:
        print(f"    * {entry}")

    # Triggered events.
    for entry in trigger_log:
        print(f"    ! {entry}")

    # Performance.
    print(f"    [{elapsed:.2f}s, prompt: {prompt_size} chars]")


def _build_triggered_events(fired: dict, data: dict) -> list[dict]:
    """Build triggered event descriptions for the narrative prompt."""
    events = []

    for encounter in fired.get("encounters", []):
        event = {
            "type": "encounter",
            "id": encounter.get("id", ""),
            "name": encounter.get("name", ""),
            "description": encounter.get("description", ""),
            "tone_direction": encounter.get("tone_direction", ""),
            "enemies": encounter.get("enemies", []),
        }
        events.append(event)

    for qt in fired.get("quest_triggers", []):
        quest = qt["quest"]
        stage_idx = qt["stage_idx"]
        stages = quest.get("stages", [])
        current_stage = stages[stage_idx] if stage_idx < len(stages) else {}

        if quest.get("status") == "inactive":
            events.append({
                "type": "quest_activated",
                "id": quest.get("id", ""),
                "name": quest.get("name", ""),
                "objective": current_stage.get("objective", ""),
            })
        else:
            # Get the NEW stage (one after current).
            next_idx = stage_idx + 1
            next_stage = stages[next_idx] if next_idx < len(stages) else {}
            events.append({
                "type": "quest_advanced",
                "id": quest.get("id", ""),
                "name": quest.get("name", ""),
                "objective": next_stage.get("objective", "Quest completed."),
            })

    return events


def _determine_scene_type(action: dict, fired: dict) -> str:
    """Determine the scene type based on action and triggered events."""
    # If a combat encounter fired, it's combat.
    for enc in fired.get("encounters", []):
        if enc.get("type") == "combat":
            return "combat"

    # If a discovery encounter fired, it's discovery.
    for enc in fired.get("encounters", []):
        if enc.get("type") == "discovery":
            return "discovery"

    # Otherwise, derive from action type.
    action_type = action.get("action_type", "")
    type_map = {
        "talk": "dialogue",
        "attack": "combat",
        "look": "discovery",
        "rest": "rest",
    }
    return type_map.get(action_type, "exploration")


def _narrate_opening(data: dict, session: dict):
    """Generate and display the opening scene."""
    player = get_player(data)
    location_id = player.get("location", "")
    location = get_location(data, location_id)

    context = resolve_scene_context(data, scene_type="exploration", session=session)
    prompt = build_narrative_prompt(context)

    print(f"\n  [Opening scene prompt: {len(prompt)} chars]")

    # Show location as basic narration.
    if location:
        print(f"\n  {location.get('name', 'Unknown')}")
        print(f"  {location.get('description', '').strip()}")
        sensory = location.get("sensory", {})
        if sensory:
            print()
            for sense, detail in sensory.items():
                print(f"    [{sense}] {detail}")

        npcs = get_npcs_at_location(data, location_id)
        if npcs:
            print()
            for npc in npcs:
                activity = npc.get("current_activity", "")
                if activity:
                    print(f"    {npc.get('name', '?')} — {activity}")
                else:
                    print(f"    {npc.get('name', '?')} ({npc.get('role', '')})")

    print()


def _print_prompt_summary(prompt: str):
    """Print a summary of the narrative prompt sections."""
    sections = prompt.split("\n\n")
    for section in sections[:3]:  # Show first 3 sections.
        lines = section.strip().split("\n")
        if lines:
            # Print section header.
            for line in lines[:2]:
                if line.strip("=").strip():
                    print(f"    {line.strip('=').strip()}")
                    break


# ---------------------------------------------------------------------------
# Meta commands
# ---------------------------------------------------------------------------

def _do_save(session: dict, data: dict, game_dir: str, sim_state: dict = None):
    """Save the current game."""
    session_path = save_session(session)
    snapshot_path = create_snapshot(session, data)
    save_full_state(game_dir, data)
    if sim_state:
        save_simulation_state(
            game_dir,
            sim_state.get("schedules", {}),
            sim_state.get("relationships", []),
            sim_state.get("faction_territories", {}),
            sim_state.get("faction_relations", []),
        )
    print(f"\n  Saved. (session: {session_path})")
    print(f"  Snapshot: {snapshot_path}\n")


def _show_status(data: dict, session: dict):
    """Show current game status."""
    summary = get_world_summary(data)
    player = summary["player"]

    print(f"\n  Turn {session.get('turn', 0)}")
    print(f"  {player['name']} at {player['location']}")
    print(f"  Health: {player['health']}  Items: {player['inventory_count']}  Knowledge: {player['knowledge_count']}")

    # Active quests.
    active = get_active_quests(data)
    if active:
        print(f"\n  Active quests:")
        for q in active:
            stage = get_quest_stage(q)
            print(f"    - {q.get('name', '?')}: {stage.get('objective', '?')}")

    # Session stats.
    stats = session.get("stats", {})
    if stats.get("total_actions"):
        print(f"\n  Actions: {stats['total_actions']}  Locations: {len(stats.get('locations_visited', []))}")

    print()


def _show_help():
    """Show available commands."""
    print("""
  Commands:
    <action>    Describe what you want to do (e.g., "talk to maren about thornwood")
    save        Save your game
    status      Show game status
    inventory   Check your pack
    quests      Show active quests
    map         Show ASCII map
    history     Review recent conversation
    help / ?    Show this help
    quit        End the game
""")


def _show_inventory(data: dict):
    """Show player inventory."""
    player = get_player(data)
    inventory = player.get("inventory", [])
    if not inventory:
        print("\n  You're carrying nothing.\n")
        return

    print(f"\n  Inventory ({len(inventory)} items):")
    for item in inventory:
        name = item.get("name", item.get("id", "?"))
        desc = item.get("description", "")
        print(f"    - {name}")
        if desc:
            print(f"      {desc.strip()[:80]}")
    print()


def _show_quests(data: dict):
    """Show quest information."""
    quests = data.get("quests", [])

    active = [q for q in quests if q.get("status") == "active"]
    completed = [q for q in quests if q.get("status") == "completed"]

    if not active and not completed:
        print("\n  No quests yet. Explore and talk to people.\n")
        return

    if active:
        print(f"\n  Active quests:")
        for q in active:
            stage = get_quest_stage(q)
            print(f"    [{q.get('id', '?')}] {q.get('name', '?')}")
            print(f"      Objective: {stage.get('objective', '?')}")
            for hint in stage.get("hints", [])[:2]:
                print(f"      Hint: {hint}")

    if completed:
        print(f"\n  Completed:")
        for q in completed:
            print(f"    [{q.get('id', '?')}] {q.get('name', '?')}")

    print()


def _print_banner(player: dict, data: dict, session: dict):
    """Print the game banner."""
    location_id = player.get("location", "")
    location = get_location(data, location_id)
    active_quests = get_active_quests(data)

    print("=" * 60)
    print("  THE GAME MASTER")
    print("=" * 60)
    print(f"\n  Player: {player.get('name', 'Unknown')}")
    print(f"  Location: {location.get('name', location_id) if location else 'Unknown'}")
    print(f"  Turn: {session.get('turn', 0)}")
    if active_quests:
        print(f"  Active quests: {len(active_quests)}")
    print(f"\n  Type 'help' for commands, 'quit' to exit.\n")
    print("-" * 60)


# ---------------------------------------------------------------------------
# Non-interactive commands
# ---------------------------------------------------------------------------

def run_test(args):
    """Test a single action through the full pipeline."""
    game_dir = args.game_dir
    player_input = args.action
    data = load_game_data(game_dir)

    # Create a mock session for trigger evaluation.
    mock_session = {"turn": 5, "flags": {}, "conversation": [], "history": []}

    print(f"Input: {player_input}\n")

    # 1. Classify.
    action = classify_action(player_input, data)
    print(f"Action: {action['action_type']} (confidence: {action['confidence']:.1f})")
    print(f"Target: {action['target']} (id={action['target_id']}, type={action['target_type']})")
    if action['topic']:
        print(f"Topic: {action['topic']}")
    if action['direction']:
        print(f"Direction: {action['direction']}")
    if action['social_disposition'] != 'neutral':
        print(f"Disposition: {action['social_disposition']}")
    if action['secondary_actions']:
        print(f"Secondary actions:")
        for s in action['secondary_actions']:
            print(f"  + {s['action_type']}: {s['raw']}")
    print()

    # 2. Validate.
    validated = validate_action(action, data)
    print(f"Valid: {validated['valid']}")
    if not validated["valid"]:
        print(f"Reason: {validated['reason']}")
        return
    print(f"Resolved: {validated['resolved_target']} ({validated['resolved_target_name']})")
    if validated['resolved_topic']:
        print(f"Topic: {validated['resolved_topic']}")
    print()

    # 3. Resolve outcome.
    outcome = resolve_outcome(validated, data)
    print(f"Result: {outcome['result']}")
    print(f"Description: {outcome['description']}")
    if outcome["narrative_hints"]:
        print("Narrative hints:")
        for h in outcome["narrative_hints"]:
            print(f"  - {h}")
    print()

    # 4. Check triggers.
    fired = evaluate_all(data, action, mock_session)
    if fired["encounters"] or fired["quest_triggers"]:
        print("Triggers fired:")
        for enc in fired["encounters"]:
            print(f"  ! Encounter: {enc.get('name', '?')}")
        for qt in fired["quest_triggers"]:
            print(f"  ! Quest: {qt['quest'].get('name', '?')} (stage {qt['stage_idx']})")
        print()

    # 5. Generate scene prompt.
    scene_type = _determine_scene_type(action, fired)
    context = resolve_scene_context(data, scene_type=scene_type, session=mock_session)
    triggered_events = _build_triggered_events(fired, data)
    context["triggered_events"] = triggered_events
    prompt = build_narrative_prompt(context, action=player_input, outcome=outcome)
    print(f"Scene type: {scene_type}")
    print(f"Prompt: {len(prompt)} characters")

    if args.show_prompt:
        print("\n" + "=" * 60)
        print(prompt)
        print("=" * 60)


def run_scene(args):
    """Generate a scene prompt from current game state."""
    game_dir = args.game_dir
    scene_type = args.type or "exploration"
    data = load_game_data(game_dir)

    context = resolve_scene_context(data, scene_type=scene_type)
    prompt = build_narrative_prompt(context)
    print(prompt)


def run_validate(args):
    """Validate narrative text against a world setting."""
    filepath = Path(args.file)
    if not filepath.exists():
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    text = filepath.read_text()
    preset = load_preset(args.preset)
    findings = validate_text(text, preset)
    print(format_validation_report(findings, preset))


def run_npc(args):
    """Show an NPC voice profile."""
    archetype = args.archetype

    if archetype == "list":
        print("Available voice archetypes:")
        for name in VOICE_ARCHETYPES:
            print(f"  - {name}")
        return

    if archetype not in VOICE_ARCHETYPES:
        print(f"Unknown archetype: {archetype}")
        print(f"Available: {', '.join(VOICE_ARCHETYPES.keys())}")
        return

    npc = {"name": archetype.capitalize(), "voice_profile": VOICE_ARCHETYPES[archetype]}
    print(build_voice_instructions(npc))


def run_status(args):
    """Show full game state summary."""
    game_dir = args.game_dir
    data = load_game_data(game_dir)

    print("=" * 60)
    print("  GAME STATE SUMMARY")
    print("=" * 60)

    summary = get_world_summary(data)

    print("\nPlayer:")
    for k, v in summary["player"].items():
        print(f"  {k}: {v}")

    print("\nLocations:")
    for loc_id, loc_info in summary["locations"].items():
        print(f"  {loc_id:25s} state={loc_info['state']:10s} items={loc_info['items']}")

    print("\nNPCs:")
    for npc_id, npc_info in summary["npcs"].items():
        print(f"  {npc_id:15s} at {npc_info['location']:20s} disposition={npc_info['disposition']}")

    print("\nQuests:")
    for q_id, q_info in summary["quests"].items():
        print(f"  {q_id:25s} status={q_info['status']:10s} stage={q_info['stage']}")

    print("\nFactions:")
    for f_id, f_info in summary["factions"].items():
        print(f"  {f_id:25s} reputation={f_info['reputation']:10s} value={f_info['value']}")

    # Saves.
    saves = list_saves(game_dir)
    if saves:
        print(f"\nSaves ({len(saves)}):")
        for s in saves[:5]:
            print(f"  [{s['session_id']}] Turn {s['turn']} — {s['last_played']}")

    # Modules.
    modules = [
        "game_state.py", "scene_engine.py", "action_resolver.py",
        "npc_voice.py", "world_validator.py", "narrative_analyzer.py",
        "session.py", "trigger_engine.py", "game_master.py",
    ]
    print("\nModules:")
    for filename in modules:
        path = ENGINE_DIR / filename
        status = "ok" if path.exists() else "MISSING"
        print(f"  [{status:7s}] {filename}")

    print()


def run_analyze(args):
    """Analyze narrative quality of a text file."""
    filepath = Path(args.file)
    if not filepath.exists():
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    text = filepath.read_text()
    profile = analyze_narrative(text, name=filepath.stem)
    score = score_narrative(profile)
    print(format_quality_report(profile, score))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="The Game Master — Text-based RPG engine orchestrator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    subparsers = parser.add_subparsers(dest="command")

    # play
    play_p = subparsers.add_parser("play", help="Start interactive game")
    play_p.add_argument("game_dir", help="Path to game data directory")

    # resume
    resume_p = subparsers.add_parser("resume", help="Resume a saved session")
    resume_p.add_argument("game_dir", help="Path to game data directory")

    # test
    test_p = subparsers.add_parser("test", help="Test a single action")
    test_p.add_argument("game_dir", help="Path to game data directory")
    test_p.add_argument("action", help="Player action text")
    test_p.add_argument("--show-prompt", action="store_true", help="Show full generated prompt")

    # scene
    scene_p = subparsers.add_parser("scene", help="Generate scene prompt")
    scene_p.add_argument("game_dir", help="Path to game data directory")
    scene_p.add_argument("--type", "-t", default="exploration",
                         choices=["exploration", "dialogue", "combat", "discovery", "rest"])

    # validate
    val_p = subparsers.add_parser("validate", help="Validate narrative text")
    val_p.add_argument("file", help="Text file to validate")
    val_p.add_argument("--preset", "-p", default="dark-fantasy", help="World setting preset")

    # npc
    npc_p = subparsers.add_parser("npc", help="Show NPC voice profile")
    npc_p.add_argument("archetype", help="Voice archetype name (or 'list')")

    # status
    stat_p = subparsers.add_parser("status", help="Show game state summary")
    stat_p.add_argument("game_dir", help="Path to game data directory")

    # analyze
    ana_p = subparsers.add_parser("analyze", help="Analyze narrative quality")
    ana_p.add_argument("file", help="Text file to analyze")

    args = parser.parse_args()

    commands = {
        "play": run_play,
        "resume": run_resume,
        "test": run_test,
        "scene": run_scene,
        "validate": run_validate,
        "npc": run_npc,
        "status": run_status,
        "analyze": run_analyze,
    }

    fn = commands.get(args.command)
    if fn:
        fn(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
