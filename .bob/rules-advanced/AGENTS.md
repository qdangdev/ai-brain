# AGENTS.md - Advanced Mode Rules

This file provides coding-specific guidance for agents working in Advanced mode.

## Purpose
Document non-obvious coding patterns and conventions discovered during development.
Advanced mode HAS access to MCP and Browser tools for enhanced capabilities.

## Template (Update as Project Develops)

### Custom Utilities
```
# Document project-specific utilities that replace standard approaches
# Example: Always use safeWriteJson() from src/utils/ instead of JSON.stringify
```

### Required Patterns
```
# Document mandatory patterns not enforced by linters
# Example: API calls MUST use retry mechanism in src/api/utils/
```

### Import Conventions
```
# Document non-standard import requirements
# Example: Database queries MUST use query builder in src/db/queries/
```

### Hidden Dependencies
```
# Document coupling or dependencies not obvious from code structure
# Example: Provider interface has undocumented required methods in src/types/
```

### Testing Requirements
```
# Document non-standard testing patterns
# Example: Test files must be co-located with source (not in separate test folder)
```

### MCP/Browser Tool Usage
```
# Document project-specific patterns for using MCP or Browser tools
# Example: Use MCP filesystem server for large file operations
```

## Guidelines
- ONLY include information discovered by reading actual code
- Remove this template once real patterns are documented
- Keep entries concise and actionable
- Include specific file paths for utilities/patterns