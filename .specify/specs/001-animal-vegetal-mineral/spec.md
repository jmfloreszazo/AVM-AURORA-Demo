# Specification: Animal, Vegetable or Mineral Game

> Living specification for the classic Amstrad CPC 464 guessing game

## Overview

**Animal, Vegetable or Mineral** is an interactive guessing game where the computer attempts to guess what the user is thinking by asking a series of Yes/No questions. When the computer fails to guess correctly, it learns from the user, expanding its knowledge base for future games.

## Functional Requirements

### FR-001: Game Initialization
The game must start with a welcome screen displaying:
- Title: "ANIMAL, VEGETABLE OR MINERAL"
- Version information: "AURORA-IA VERSION"
- Prompt to begin: "THINK OF AN ANIMAL, VEGETABLE OR MINERAL. PRESS ENTER WHEN READY..."

### FR-002: Question Navigation
The system navigates a binary decision tree:
- Each internal node contains a Yes/No question
- Each leaf node contains a guess (object name)
- User responds with Y/N to each question
- Navigation follows the appropriate branch based on response

### FR-003: Correct Guess
When the system reaches a leaf node:
- Display: "IS IT A [OBJECT]? (Y/N)"
- If user confirms (Y): Display victory message
- If user denies (N): Initiate learning sequence

### FR-004: Learning Sequence
When the system guesses incorrectly:
1. Ask: "I DO NOT KNOW! WHAT WAS IT?"
2. User enters the correct object name
3. Ask: "WHAT QUESTION WOULD DISTINGUISH A [NEW] FROM A [OLD]?"
4. User enters a distinguishing question
5. Ask: "AND WOULD THE ANSWER BE? (Y/N)"
6. Update the knowledge tree with new node

### FR-005: Knowledge Persistence
- Save knowledge tree to `data/knowledge.json` after each learning
- Load knowledge tree from file on game start
- Handle missing file gracefully (start with empty/default tree)

### FR-006: Game Loop
After each round:
- Ask: "DO YOU WANT TO PLAY AGAIN? (Y/N)"
- Y: Start new round
- N: Display farewell message and exit

## Non-Functional Requirements

### NFR-001: Retro Aesthetic
- All text displayed in UPPERCASE
- Simple Y/N input validation
- Colored text using `rich` library (optional green/amber tones)
- Clear screen between rounds (optional)

### NFR-002: Performance
- Game must start in < 2 seconds
- Response to user input must be immediate (< 100ms)
- Knowledge file must load/save in < 500ms for trees up to 1000 nodes

### NFR-003: Compatibility
- Python 3.11+
- Cross-platform: Linux, macOS, Windows
- No external services required

## Data Model

### Knowledge Tree Node
```python
@dataclass
class TreeNode:
    # For question nodes
    question: str | None = None
    yes_branch: TreeNode | None = None
    no_branch: TreeNode | None = None
    
    # For leaf nodes (guesses)
    object_name: str | None = None
    
    def is_leaf(self) -> bool:
        return self.object_name is not None
```

### JSON Structure
```json
{
  "question": "DOES IT LIVE IN WATER?",
  "yes": {
    "question": "DOES IT HAVE SCALES?",
    "yes": { "object": "FISH" },
    "no": { "object": "DOLPHIN" }
  },
  "no": {
    "object": "DOG"
  }
}
```

## User Interface Flow

```
┌─────────────────────────────────────────┐
│     ANIMAL, VEGETABLE OR MINERAL        │
│         AURORA-IA VERSION               │
│                                         │
│ THINK OF AN ANIMAL, VEGETABLE OR MINERAL│
│ PRESS ENTER WHEN READY...               │
└─────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────┐
│ DOES IT LIVE IN WATER? (Y/N): _         │
└─────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        Y                       N
        ▼                       ▼
   [More questions]      [More questions]
        │                       │
        ▼                       ▼
┌─────────────────────────────────────────┐
│ IS IT A DOLPHIN? (Y/N): _               │
└─────────────────────────────────────────┘
        │
    ┌───┴───┐
    Y       N
    ▼       ▼
 [WIN]   [LEARN]
```

## Acceptance Criteria

- [ ] AC-001: Game displays welcome screen on start
- [ ] AC-002: Game asks Y/N questions from knowledge tree
- [ ] AC-003: Game celebrates correct guesses
- [ ] AC-004: Game learns from incorrect guesses
- [ ] AC-005: Knowledge persists between sessions
- [ ] AC-006: All Gherkin scenarios pass
- [ ] AC-007: Test coverage > 80%

## Related Documents

- [Intent](../../intent.md)
- [Technical Plan](./plan.md)
- [Contracts](./contracts/)
- [Constitution](../../memory/constitution.md)
