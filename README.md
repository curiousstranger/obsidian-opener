# Obsidian Opener

This script automatically opens Markdown (`.md`) files in **Obsidian** if they are located inside an Obsidian vault (detected by the presence of a `.obsidian` folder). Otherwise, it opens them in a configurable fallback application (default: **Visual Studio Code**).

## Setup

### 1. Create the Automator Application

To make this script the default handler for `.md` files on macOS, you need to wrap it in an Automator Application.

1.  Open **Automator** on your Mac.
2.  Choose **Application** as the document type.
3.  Search for **Run Shell Script** in the actions library and drag it to the workflow area.
4.  Configure the "Run Shell Script" action:
    *   **Shell**: `/bin/zsh` (or `/bin/bash`)
    *   **Pass input**: `as arguments`
    *   **Script**:
        ```bash
        # Adjust the path to python3 and the script location if necessary
        /usr/bin/env python3 ~/bin/obsidian_opener.py "$@"
        ```

5.  Save the application (File > Save) as `Obsidian Opener.app` in your `/Applications` folder or wherever you prefer.

### 2. Set as Default Application

1.  Locate any `.md` file in Finder.
2.  Right-click (or Control-click) the file and select **Get Info**.
3.  In the **Open with:** section, select your newly created `Obsidian Opener.app`.
4.  Click **Change All...** to apply this to all `.md` files.

## Configuration

You can configure the fallback application by creating a JSON file at `~/.obsidian_opener_config.json`.

**Example `~/.obsidian_opener_config.json`:**

```json
{
  "fallback_app": "Sublime Text"
}
```

If the file does not exist, it defaults to "Visual Studio Code".
