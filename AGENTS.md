# AGENTS.md

This file provides guidance to agents when working with code in this repository.

## Purpose
This is a template file for a new project. As the project develops, update this file with:
- Non-obvious build/test/lint commands (only if they differ from standard practices)
- Project-specific code patterns discovered through implementation
- Custom utilities or helpers that replace standard approaches
- Architectural decisions that aren't evident from file structure
- Critical gotchas or hidden requirements

## Guidelines for Updates
**ONLY include information that is:**
- Non-obvious (couldn't be guessed from standard practices)
- Project-specific (not generic to the framework/language)
- Discovered by reading files (config files, code patterns, custom utilities)
- Essential for avoiding mistakes or following project conventions

**DO NOT include:**
- Standard npm/yarn commands visible in package.json
- Framework defaults or common patterns
- Information derivable from file extensions or directory names
- Obvious best practices

## Template Sections (Remove/Update as Project Develops)

### Commands
```bash
# Add only non-standard commands here
# Example: npm run test:single -- path/to/test.spec.ts
```

### Code Style
- Document only project-specific conventions not enforced by linters
- Example: "Always use safeWriteJson() from src/utils/ instead of JSON.stringify"

### Architecture Notes
- Document hidden coupling or non-obvious dependencies
- Example: "Providers MUST be stateless - caching layer assumes this"

### Testing
- Document only non-standard testing requirements
- Example: "Test files must be in same directory as source (not separate test folder)"