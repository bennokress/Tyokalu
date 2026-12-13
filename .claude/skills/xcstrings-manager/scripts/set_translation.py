#!/usr/bin/env python3
"""
Set a translation for a specific key and language in an xcstrings file.

Usage: python3 set_translation.py <path-to-xcstrings> <key> <language-code> <translation>
"""

import json
import sys


def set_translation(filepath: str, key: str, language: str, translation: str) -> bool:
    """Set translation for a specific key and language."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    strings = data.get("strings", {})

    if key not in strings:
        print(f"Error: Key '{key}' does not exist in the catalog", file=sys.stderr)
        return False

    # Ensure localizations dict exists
    if "localizations" not in strings[key]:
        strings[key]["localizations"] = {}

    # Set or update the translation
    strings[key]["localizations"][language] = {
        "stringUnit": {
            "state": "translated",
            "value": translation
        }
    }

    # Write back with consistent formatting (matching Xcode's output)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")  # Xcode adds trailing newline

    return True


def main():
    if len(sys.argv) != 5:
        print("Usage: python3 set_translation.py <path-to-xcstrings> <key> <language-code> <translation>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    key = sys.argv[2]
    language = sys.argv[3]
    translation = sys.argv[4]

    try:
        success = set_translation(filepath, key, language, translation)

        if success:
            print(f"Successfully set '{language}' translation for key '{key}'")
        else:
            sys.exit(1)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
