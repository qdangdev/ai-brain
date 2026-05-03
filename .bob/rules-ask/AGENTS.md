# AGENTS.md - Ask Mode Rules

This file provides documentation-specific guidance for agents working in Ask mode.

## Purpose
Document non-obvious aspects of the codebase that affect how to explain or document it.
Focus on counterintuitive structures, hidden context, and misleading patterns.

## Template (Update as Project Develops)

### Counterintuitive Structure
```
# Document misleading directory or file names
# Example: "src/" contains VSCode extension code, not web app source
```

### Hidden Documentation
```
# Document where actual documentation lives vs. where it appears to be
# Example: Provider examples in src/api/ are canonical (docs are outdated)
```

### Architectural Context
```
# Document non-obvious architectural constraints
# Example: UI runs in VSCode webview with restrictions (no localStorage)
```

### Execution Context
```
# Document non-obvious runtime requirements
# Example: Package.json scripts must run from specific directories, not root
```

### Multiple Systems
```
# Document when similar-looking things are actually separate systems
# Example: Root locales for extension, src/i18n for UI (two separate i18n systems)
```

## Guidelines
- ONLY include information that would confuse someone reading the code
- Focus on things that look like X but are actually Y
- Document hidden context not evident from file structure
- Remove this template once real patterns are documented