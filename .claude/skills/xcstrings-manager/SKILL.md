---
name: xcstrings-manager
description: Use when working with Localizable.xcstrings files for iOS/macOS localization. Load for translation tasks, adding or retrieving translations, checking localization keys, or any xcstrings file operations. CRITICAL - Never read the full xcstrings file (too large). Use the provided scripts instead.
keywords: xcstrings, localization, translation, i18n, iOS, macOS, strings
---

# XCStrings Manager

Manage iOS/macOS Localizable.xcstrings files without loading the entire file into context.

## Critical Rule

**NEVER read the Localizable.xcstrings file directly** - it's too large for context. Always use the scripts below.

## File Location

```
Työkalu/Resources/Localizable.xcstrings
```

## Scripts

All scripts are in `.claude/skills/xcstrings-manager/scripts/`.

### 1. List Known Languages

```bash
python3 .claude/skills/xcstrings-manager/scripts/get_languages.py <xcstrings-file>
```

Returns a sorted list of language codes that have translations in the file.

### 2. Get Keys Needing Translation

```bash
python3 .claude/skills/xcstrings-manager/scripts/get_missing_keys.py <xcstrings-file> <language-code>
```

Returns keys that need translation for the specified language:
- **New language** (no translations exist): Returns ALL keys
- **Existing language** (some translations exist): Returns only missing keys

### 3. Get Translation

```bash
python3 .claude/skills/xcstrings-manager/scripts/get_translation.py <xcstrings-file> <key> <language-code>
```

Returns the translation or an error if the key or language doesn't exist.

### 4. Set Translation

```bash
python3 .claude/skills/xcstrings-manager/scripts/set_translation.py <xcstrings-file> <key> <language-code> <translation>
```

Sets the translation for an existing key. Returns an error if the key doesn't exist.

## Workflow: Adding Translations

1. **Check language status** with `get_languages.py`
2. **Get keys to translate** with `get_missing_keys.py`
3. **Get English translation** as reference (use `en` language code)
4. **Set translation** for target language

## Workflow: Checking Translations

1. **Get translation** for specific key and language
2. Compare with English original if needed
