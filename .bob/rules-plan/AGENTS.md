# AGENTS.md - Plan Mode Rules

This file provides planning-specific guidance for agents working in Plan mode.

## Purpose
Document non-obvious architectural constraints and design patterns discovered during development.
Focus on hidden coupling, undocumented decisions, and performance considerations.

## Template (Update as Project Develops)

### Hidden Coupling
```
# Document non-obvious dependencies between components
# Example: Providers MUST be stateless - caching layer assumes this
```

### Architectural Constraints
```
# Document undocumented architectural decisions
# Example: Webview and extension communicate through specific IPC patterns only
```

### Design Patterns
```
# Document mandatory patterns not obvious from code structure
# Example: Database migrations cannot be rolled back - forward-only by design
```

### Performance Considerations
```
# Document performance bottlenecks or requirements
# Example: Large file operations must use streaming (memory constraints)
```

### Technology Choices
```
# Document non-obvious technology decisions and their reasons
# Example: React hooks required because external state libraries break webview isolation
```

### Monorepo/Package Structure
```
# Document intentional but counterintuitive package relationships
# Example: Packages have circular dependency on types package (intentional)
```

## Guidelines
- ONLY include information discovered through investigation
- Focus on "why" decisions were made, not "what" the code does
- Document constraints that would affect future architectural decisions
- Remove this template once real patterns are documented