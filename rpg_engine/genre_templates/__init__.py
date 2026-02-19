"""
Genre Templates — World generation blueprints for different settings.

Each genre module exports a TEMPLATE dict that drives the world generator.
"""

GENRES = {}


def _load_genres():
    """Load all genre templates. Missing modules are silently skipped."""
    import importlib
    modules = [
        ("dark-fantasy", "rpg_engine.genre_templates.dark_fantasy"),
        ("modern-crime", "rpg_engine.genre_templates.modern_crime"),
        ("high-fantasy", "rpg_engine.genre_templates.high_fantasy"),
        ("space-opera", "rpg_engine.genre_templates.space_opera"),
        ("post-apocalyptic", "rpg_engine.genre_templates.post_apocalyptic"),
        ("cyberpunk", "rpg_engine.genre_templates.cyberpunk"),
        ("dnd", "rpg_engine.genre_templates.dnd"),
    ]
    for genre_id, module_path in modules:
        try:
            mod = importlib.import_module(module_path)
            GENRES[genre_id] = mod.TEMPLATE
        except (ImportError, AttributeError):
            pass


_load_genres()
