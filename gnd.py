import asyncio
import json
import sys
from pathlib import Path

import ezkl

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


async def generate_srs():
    """Asynchronously generates an SRS (structured reference string) file using ezkl.

    The function takes no arguments and returns None. It performs the following operations:
    - Ensures the "ezkl_artifacts" directory exists, creating it if necessary.
    - Determines the path to "settings.json" by checking "ezkl_artifacts/settings.json", falling back to "settings.json" in the current directory if not found.
    - Reads the settings file to extract the "logrows" configuration value.
    - Prints status messages to standard output.
    - Calls `ezkl.get_srs` asynchronously with the target path "ezkl_artifacts/kzg.srs" and the resolved settings path.
    """
    artifact_dir = Path("ezkl_artifacts")
    artifact_dir.mkdir(exist_ok=True)

    settings_path = artifact_dir / "settings.json"
    if not settings_path.exists():
        settings_path = Path("settings.json")

    srs_path = artifact_dir / "kzg.srs"

    with open(settings_path, "r") as f:
        settings = json.load(f)
    logrows = settings["run_args"]["logrows"]

    print(f"Generating SRS for logrows {logrows}... This might take a moment to download/compute.")
    await ezkl.get_srs(srs_path=str(srs_path), settings_path=str(settings_path))
    print(f"✓ SRS Generated: {srs_path}")


if __name__ == "__main__":
    asyncio.run(generate_srs())
