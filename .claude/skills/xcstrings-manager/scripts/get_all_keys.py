#!/usr/bin/env python3
"""
Retrieve all localization keys from an xcstrings file.

Usage: python3 get_keys.py <path-to-xcstrings>
"""

import json
import sys


def get_keys(filepath: str) -> list[str]:
    """Extract all keys from an xcstrings file."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    keys = sorted(data.get("strings", {}).keys())
    return keys


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 get_keys.py <path-to-xcstrings>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        keys = get_keys(filepath)
        for key in keys:
            print(key)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
