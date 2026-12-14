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

Committet wird über den Skill `commit-workflow`. Er gilt ab der ersten Änderung, nicht erst beim
Commit: Steht in `.claude/commit.json` unter `branching` `"work": "feature"`, legt die Session
ihren Branch an, bevor sie die erste Datei ändert. Wie ein Branch heißt, wie er zurückkommt und wie
ein Issue endet, steht dort unter `branching` und im Skill `commit-workflow`.
