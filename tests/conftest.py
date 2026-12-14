import os
from pathlib import Path

# Set these before importing the plugin. Pioreactor reads its config on import.
root = Path(__file__).resolve().parents[1]
sandbox = root / "scratch"
sandbox.mkdir(exist_ok=True)
os.environ.update(
    TESTING="1",
    GLOBAL_CONFIG=str(root / "tests" / "config.ini"),
    DOT_PIOREACTOR=str(sandbox),
    RUN_PIOREACTOR=str(sandbox),
    PLUGINS_DEV=str(sandbox / "plugins"),
)
os.environ.pop("SKIP_PLUGINS", None)
