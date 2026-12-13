---
name: translator
description: Use when adding a new language/localization to the Työkalu project. Load for translation tasks, adding new languages, or when the user wants to localize the app into a new language. Uses the xcstrings-manager skill for translation operations. CRITICAL - Never read Localizable.xcstrings directly.
keywords: localization, translation, language, i18n, l10n, add language, new language, translate
---

# Translator

Add a new language localization to the Työkalu project.

## Critical Rules

1. **NEVER read Localizable.xcstrings directly** - it's too large for context
2. **NEVER translate the app name "Työkalu"** - keep it as-is in all languages
3. **Use the xcstrings-manager skill** for all translation operations

## Workflow

### Step 1: Check Language Status

First, check if the language already exists:

```bash
python3 .claude/skills/xcstrings-manager/scripts/get_languages.py "Työkalu/Resources/Localizable.xcstrings"
```

**If the language is NOT in the list**, add it to the Xcode project:

Edit `Työkalu.xcodeproj/project.pbxproj` and add the language code to `knownRegions`:

```
knownRegions = (
    en,
    ...
    <new-language-code>,  // Add alphabetically
    ...
    Base,
);
```

**Format notes:**
- Simple codes: `nb`, `de`, `fr`
- Regional codes: `"en-GB"`, `"zh-Hans"` (quoted)
- Keep `Base` at the end
- Maintain alphabetical order

### Step 2: Get Keys to Translate

Use `get_missing_keys.py` to find what needs translation:

```bash
python3 .claude/skills/xcstrings-manager/scripts/get_missing_keys.py "Työkalu/Resources/Localizable.xcstrings" "<lang-code>"
```

This returns:
- **All keys** for a new language (no translations exist)
- **Only missing keys** for a language with partial translations

### Step 3: Get Apple's Official Terminology

Visit the Apple Shortcuts guide in the target language to find official translations:

| Language | URL |
|----------|-----|
| German | https://support.apple.com/de-de/guide/shortcuts/welcome/ios |
| French | https://support.apple.com/fr-fr/guide/shortcuts/welcome/ios |
| Spanish | https://support.apple.com/es-es/guide/shortcuts/welcome/ios |
| Italian | https://support.apple.com/it-it/guide/shortcuts/welcome/ios |
| Japanese | https://support.apple.com/ja-jp/guide/shortcuts/welcome/ios |
| Other | https://support.apple.com/{lang-code}/guide/shortcuts/welcome/ios |

**Extract from the page:**
1. **Page title** (e.g., "Kurzbefehle – Benutzerhandbuch") → Extract app name ("Kurzbefehle")
2. **"What is a shortcut?"** heading → Extract word for "shortcut"
3. **"What is an action?"** heading → Extract word for "action"

### Step 4: Translate Each Key

For each localization key:

1. **Get the English value:**
   ```bash
   python3 .claude/skills/xcstrings-manager/scripts/get_translation.py "Työkalu/Resources/Localizable.xcstrings" "<key>" "en"
   ```

2. **Get German reference:**
   ```bash
   python3 .claude/skills/xcstrings-manager/scripts/get_translation.py "Työkalu/Resources/Localizable.xcstrings" "<key>" "de"
   ```

3. **Get Norwegian Bokmål reference:**
   ```bash
   python3 .claude/skills/xcstrings-manager/scripts/get_translation.py "Työkalu/Resources/Localizable.xcstrings" "<key>" "nb"
   ```

4. **Create translation** using:
   - English as primary reference
   - German and Norwegian Bokmål for context on phrasing choices
   - Apple's official terminology from Step 3

5. **Set the translation:**
   ```bash
   python3 .claude/skills/xcstrings-manager/scripts/set_translation.py "Työkalu/Resources/Localizable.xcstrings" "<key>" "<lang-code>" "<translation>"
   ```

### Step 5: Add SwiftUI Preview

Add a preview to `Työkalu/Screens/Main Screen.swift`:

```swift
#Preview("<flag-emoji> <Language Name>") {
    MainScreen()
        .environment(\.locale, Locale(identifier: "<lang-code>"))
}
```

**Examples:**
- `#Preview("🇳🇴 Norwegian Bokmål")` with `Locale(identifier: "nb")`
- `#Preview("🇬🇧 British English")` with `Locale(identifier: "en-GB")`
- `#Preview("🇨🇳 Chinese Simplified")` with `Locale(identifier: "zh-Hans")`

### Step 6: Commit Changes

```bash
git add -A
git commit -m "Add <Language Name> Translations"
```

## Common Language Codes

| Language | Code | Flag |
|----------|------|------|
| Norwegian Bokmål | nb | 🇳🇴 |
| Norwegian Nynorsk | nn | 🇳🇴 |
| German | de | 🇩🇪 |
| French | fr | 🇫🇷 |
| Spanish | es | 🇪🇸 |
| Italian | it | 🇮🇹 |
| Dutch | nl | 🇳🇱 |
| Swedish | sv | 🇸🇪 |
| Finnish | fi | 🇫🇮 |
| Polish | pl | 🇵🇱 |
| Czech | cs | 🇨🇿 |
| Japanese | ja | 🇯🇵 |
| Chinese Simplified | zh-Hans | 🇨🇳 |
| Chinese Traditional | zh-Hant | 🇹🇼 |
| Korean | ko | 🇰🇷 |
| Portuguese | pt | 🇵🇹 |
| Portuguese (Brazil) | pt-BR | 🇧🇷 |
| Russian | ru | 🇷🇺 |
| Turkish | tr | 🇹🇷 |
| Arabic | ar | 🇸🇦 |
| Hindi | hi | 🇮🇳 |

## Translation Guidelines

1. **Use Apple's terminology** for Shortcuts, Shortcut, and Action
2. **Keep "Työkalu" untranslated** - it's the app name
3. **Maintain consistent tone** - professional but approachable
4. **Preserve placeholders** like `%@`, `%d`, `%lld` in their exact positions
5. **Check context** from German and Norwegian translations for phrasing decisions
