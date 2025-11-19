#!/usr/bin/env python3
import sys
import json
import subprocess
import urllib.parse
from pathlib import Path
from typing import Dict, Any

CONFIG_FILE = Path.home() / ".obsidian_opener_config.json"
DEFAULT_FALLBACK = "Visual Studio Code"

def load_config() -> Dict[str, Any]:
    """Load configuration from the JSON file."""
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def is_in_obsidian_vault(file_path: str) -> bool:
    """Check if the file is inside an Obsidian vault (directory with .obsidian)."""
    path = Path(file_path).resolve()
    # Check the directory of the file and all parents
    # If the file itself is passed, we start checking from its parent directory usually, 
    # but if it's a directory, we check it. 
    # Ideally, we check parents of the file.
    
    current = path
    if current.is_file():
        current = current.parent

    # Traverse up to root
    while True:
        if (current / ".obsidian").is_dir():
            return True
        if current.parent == current: # Root reached
            break
        current = current.parent
        
    return False

def open_with_obsidian(file_path: str) -> None:
    """Open the file with Obsidian using the obsidian:// URI scheme."""
    abs_path = Path(file_path).resolve()
    encoded_path = urllib.parse.quote(str(abs_path))
    uri = f"obsidian://open?path={encoded_path}"
    subprocess.run(["open", uri])

def open_with_fallback(file_path: str, app_name: str) -> None:
    """Open the file with the fallback application."""
    subprocess.run(["open", "-a", app_name, file_path])

def main() -> None:
    """Main entry point."""
    if len(sys.argv) < 2:
        # If no arguments, maybe just open the fallback app or exit
        print("Usage: python obsidian_opener.py <file_path> [file_path ...]")
        sys.exit(1)

    config = load_config()
    fallback_app = config.get("fallback_app", DEFAULT_FALLBACK)

    for file_path in sys.argv[1:]:
        if is_in_obsidian_vault(file_path):
            open_with_obsidian(file_path)
        else:
            open_with_fallback(file_path, fallback_app)

if __name__ == "__main__":
    main()
