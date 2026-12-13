#!/usr/bin/env python3
"""
List all known localizations from an xcstrings file.

Usage: python3 get_languages.py <path-to-xcstrings>
"""

import json
import sys


def get_languages(filepath: str) -> list[str]:
    """Extract all unique language codes from an xcstrings file."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    languages = set()

    for key_data in data.get("strings", {}).values():
        localizations = key_data.get("localizations", {})
        languages.update(localizations.keys())

    return sorted(languages)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 get_languages.py <path-to-xcstrings>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        languages = get_languages(filepath)
        for language in languages:
            print(language)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
