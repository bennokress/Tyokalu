#!/usr/bin/env python3
"""
Get localization keys that need translation for a specific language.

Usage: python3 get_missing_keys.py <path-to-xcstrings> <language-code>

Returns all keys if the language has no translations (new language),
or only keys missing that language if some translations exist.
"""

import json
import sys


def get_missing_keys(filepath: str, language: str) -> list[str]:
    """Get keys that need translation for a specific language."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    strings = data.get("strings", {})
    all_keys = set(strings.keys())
    translated_keys = set()

    for key, key_data in strings.items():
        localizations = key_data.get("localizations", {})
        if language in localizations:
            translated_keys.add(key)

    missing_keys = all_keys - translated_keys
    return sorted(missing_keys)


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 get_missing_keys.py <path-to-xcstrings> <language-code>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    language = sys.argv[2]

    try:
        missing_keys = get_missing_keys(filepath, language)
        for key in missing_keys:
            print(key)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
