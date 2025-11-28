# Animal, Vegetable, Mineral Constitution

> Guiding principles for recreating the classic Amstrad CPC 464 game using the AURORA-IA methodology

## Core Principles

### I. Simplicity First
Code must be clean, simple, and easy to understand. We prioritize straightforward solutions over complex architectures. YAGNI (You Aren't Gonna Need It) is our guide: we do not implement features until they are needed.

### II. Nostalgic Experience
The interface must evoke the Amstrad CPC 464 experience from the 1980s. Uppercase text, Y/N responses, and characteristic messages from that era. Nostalgia is a fundamental part of the user experience.

### III. Test-First (NON-NEGOTIABLE)
TDD is mandatory following the Red-Green-Refactor cycle:
1. Write failing tests
2. Implement minimal code to pass
3. Refactor while keeping tests green

Gherkin contracts define expected behavior before writing code.

### IV. Clear Documentation
All code must be well documented. Comments explain the "why", not the "what". The README and specifications are sources of truth.

### V. Knowledge Persistence
The knowledge tree must be persistent across sessions. The game learns and remembers. Data is stored in local JSON format, simple and readable.

## Technical Constraints

### Technology Stack
- **Language**: Python 3.11+
- **Dependencies**: Minimal (only `rich` for retro UI)
- **Storage**: Local JSON (`data/knowledge.json`)
- **Interface**: Terminal/Console only

### Architecture
- Clear separation: game logic, knowledge tree, UI
- No heavy external dependencies
- Compatible with Linux, macOS, and Windows

## Quality Gates

### Test Coverage
- Unit tests: > 80% coverage
- Contract tests (Gherkin): > 95% scenarios passing
- Spec-to-Code drift: < 2%

### Review Process
1. All PRs must pass contract tests
2. Verify compliance with this constitution
3. The CI/CD pipeline is the final guardian

## Governance

This constitution takes precedence over all other project practices. Any modification requires:
1. Documentation of the proposed change
2. Justification aligned with AURORA-IA principles
3. Version and date update

**Version**: 1.0.0 | **Ratified**: 2025-11-28 | **Last Amended**: 2025-11-28
