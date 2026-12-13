# AGENTS.md

This file provides guidance to coding agents such as Claude Code when working with code in this repository.

## Project Overview

Työkalu is a utility iOS app built with SwiftUI that provides reusable Siri Shortcuts intents for date/time checking and notifications.

## Workshop Context

This project is part of a Shortcuts workshop in Oulu. The workshop covers beginner to intermediate levels with material for those wanting to reach expert level.

**Skill Levels:**
- **Level 1: Starting Easy** - Little helpers for often used interactions
- **Level 2: Getting Lazy** - Automations to replace often used interactions
- **Level 3: Adding Complexity** - Multi-App Workflows & Web Services
- **Level 4: Being Nerdy** - Focus Modes and a complex Action Button Setup
- **Level 5: Boss Level** - Reducing Complexity using your own Utility App

The Työkalu app serves as a starter project for Level 5, giving attendees a head start on building their own utility app.

**Workshop Material Structure:**
```
Workshop Material/
├── Exercises/        # Shortcut ideas for every level
├── Links/            # Tutorials, communities, creators, utility apps
└── Tips and Tricks/  # Collection of tips for shortcuts creators
```

These materials are Markdown files browsable on GitHub, providing extra guidance for attendees who get stuck or need inspiration.

**GitHub Repository:** The repo is named `Tyokalu` (without umlaut) because GitHub doesn't allow special characters in repository names. Use `https://raw.githubusercontent.com/bennokress/Tyokalu/main/...` for raw asset links.

## Build & Run

Open `Työkalu.xcodeproj` in Xcode and build with ⌘B. The scheme is "Työkalu".

SwiftFormat runs automatically as a build phase before compilation.

## Architecture

```
Työkalu/
├── Configuration/        # App singleton with bundle metadata
├── Screens/              # SwiftUI views
├── Intents/              # Siri Shortcuts (AppIntents framework)
│   ├── Date & Time/      # Hour checking, day type checking
│   └── General Tools/    # Notifications with tap actions
├── Services/             # Business logic (logging)
├── Tools/                # Type extensions
└── Resources/            # Assets, app icon
```

**Entry Point**: `Työkalu.swift` - SwiftUI App with @UIApplicationDelegateAdaptor for lifecycle handling.

**Pattern**: SwiftUI + Service Layer with AppIntent integrations. Views in Screens/, business logic in Services/, Siri Shortcuts via AppIntents in Intents/.

## Dependencies

- **PrettyLog** (github.com/bennokress/PrettyLog) - Logging with levels and categories
  - Functions: `logD`, `logV`, `logI`, `logW`, `logE`, `log`
  - Categories: `.general`, `.service`, `.intent`, or custom

## Code Style

SwiftFormat enforced via build phase. Key rules from `Utils/Code Style/SwiftFormat Rules`:

- 4-space indentation, LF line endings
- File header format: `📄 {file}` + `👨🏼‍💻 Author: Benno Kress`
- Extension access control on the extension itself
- Imports sorted alphabetically
- Self only required in initializers
- Trailing commas disabled
- No line wrapping (widescreen preference)

## Key Implementation Details

**Intents**: Each intent conforms to `AppIntent` protocol. Use `@Parameter` for user-configurable inputs. Provide `parameterSummary` for Shortcuts UI display.

**Notifications**: `LocalNotification` struct handles notification configuration with tap actions (run shortcut, open URL, or nothing). Uses `UNUserNotificationCenter` with custom action categories.

**Logging**: Re-export PrettyLog in `Services/Logging/PrettyLog.swift` and configure targets in `Targets/Console.swift`.

## Committen und pushen

Code-Änderungen werden über den Skill `commit-workflow` committet. Nicht von Hand, damit Bauen, Testen,
Linten und die Form des Titels bei jedem Commit gleich ablaufen. Die Regel für Branches steht
maschinenlesbar in `.claude/commit.json` unter `branching`. `commit.sh` und `finish.py` aus
`commit-workflow` setzen sie durch.

**Gearbeitet wird auf Feature-Branches, nie direkt auf `main`.** Ein Branch heißt
`feature/<kurzer-name>` und zweigt vom letzten Merge-Commit seiner Basis ab, solange es
keinen gibt vom Initial Commit. Vor dem Merge wird er auf den aktuellen Stand seiner Basis
rebased und danach noch einmal gebaut und getestet. Er kommt mit Merge-Commit zurück, ohne Squash
und ohne Rebase-Merge. So bleibt die Historie eine Fischgräte.

**Ein Issue endet mit dem Merge.** Die Session pusht ihren Branch, öffnet den Pull Request und
merged ihn ohne Rückfrage, sobald Bauen, Testen und Linten grün sind. Danach zieht sie `main`
nach, löscht den Branch lokal und auf GitHub und schließt erst dann das Issue.
Ein Pull Request entsteht nur für ein Issue im Tracker, das diese Arbeit löst, oder auf
ausdrückliche Anweisung. Ohne beides endet die Arbeit mit dem Commit auf dem Feature-Branch.

**Nie ohne ausdrückliche Genehmigung auf einen geschützten Branch.** Geschützt sind `main`,
`master`, `develop` und `release/*`. Weder ein Push noch ein `--force-with-lease` geht dorthin ohne
Genehmigung, und die gilt nur für diesen einen Fall. Eine Basis wechselt ein Branch nur mit Ja
des Betreuers, auch wenn die Erkennung sicher wirkt. Ausgenommen ist sein Ziel, wohin der Pull
Request am Ende geht: Ist die Basis dort gemergt, zieht `finish.py follow` ihn ohne Rückfrage
dorthin nach. Für das Wiki gilt das nicht, dort wird am
selben Tag direkt gepusht.
