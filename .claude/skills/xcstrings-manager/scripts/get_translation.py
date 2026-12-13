#!/usr/bin/env python3
"""
Retrieve a translation for a specific key and language from an xcstrings file.

Usage: python3 get_translation.py <path-to-xcstrings> <key> <language-code>
"""

import json
import sys


def get_translation(filepath: str, key: str, language: str) -> str | None:
    """Get translation for a specific key and language."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    strings = data.get("strings", {})

    if key not in strings:
        return None

    localizations = strings[key].get("localizations", {})

    if language not in localizations:
        return None

    string_unit = localizations[language].get("stringUnit", {})
    return string_unit.get("value")


def main():
    if len(sys.argv) != 4:
        print("Usage: python3 get_translation.py <path-to-xcstrings> <key> <language-code>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    key = sys.argv[2]
    language = sys.argv[3]

    try:
        translation = get_translation(filepath, key, language)

        if translation is None:
            print(f"No translation found for key '{key}' in language '{language}'", file=sys.stderr)
            sys.exit(1)

        print(translation)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
