# Technical Plan: Animal, Vegetable or Mineral

> Implementation plan following AURORA-IA methodology

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        main.py                               │
│                     (Entry Point)                            │
└─────────────────────────┬───────────────────────────────────┘
                          │
┌─────────────────────────▼───────────────────────────────────┐
│                        game.py                               │
│                   (Game Controller)                          │
│  - Orchestrates game flow                                    │
│  - Manages rounds                                            │
│  - Coordinates UI and Knowledge Tree                         │
└────────────┬────────────────────────────────┬───────────────┘
             │                                │
┌────────────▼────────────┐    ┌──────────────▼──────────────┐
│         ui.py           │    │     knowledge_tree.py       │
│    (User Interface)     │    │    (Decision Tree Logic)    │
│  - Display messages     │    │  - Navigate tree            │
│  - Capture input        │    │  - Add nodes                │
│  - Retro styling        │    │  - Serialize/deserialize    │
└─────────────────────────┘    └──────────────┬──────────────┘
                                              │
                               ┌──────────────▼──────────────┐
                               │        storage.py           │
                               │    (JSON Persistence)       │
                               │  - Save to file             │
                               │  - Load from file           │
                               └─────────────────────────────┘
```

## Module Specifications

### 1. `src/main.py` - Entry Point
```python
"""
Entry point for the Animal, Vegetable or Mineral game.
Initializes the game and starts the main loop.
"""
def main() -> None:
    """Initialize and run the game."""
    pass

if __name__ == "__main__":
    main()
```

### 2. `src/game.py` - Game Controller
```python
"""
Main game logic and flow controller.
"""
class Game:
    def __init__(self, ui: UI, tree: KnowledgeTree):
        """Initialize game with UI and knowledge tree."""
        
    def start(self) -> None:
        """Start the game, showing welcome screen."""
        
    def play_round(self) -> bool:
        """Play one round. Returns True if user wants to continue."""
        
    def run(self) -> None:
        """Main game loop."""
```

### 3. `src/knowledge_tree.py` - Decision Tree
```python
"""
Binary decision tree for knowledge storage and navigation.
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class TreeNode:
    question: Optional[str] = None
    yes_branch: Optional['TreeNode'] = None
    no_branch: Optional['TreeNode'] = None
    object_name: Optional[str] = None
    
    def is_leaf(self) -> bool:
        """Check if this node is a leaf (guess) node."""

class KnowledgeTree:
    def __init__(self):
        """Initialize with empty or default tree."""
        
    def navigate(self, answer: bool) -> 'TreeNode':
        """Navigate to next node based on yes/no answer."""
        
    def add_knowledge(self, old_guess: str, new_object: str, 
                      question: str, answer_for_new: bool) -> None:
        """Add new knowledge by splitting a leaf node."""
        
    def to_dict(self) -> dict:
        """Serialize tree to dictionary for JSON storage."""
        
    @classmethod
    def from_dict(cls, data: dict) -> 'KnowledgeTree':
        """Deserialize tree from dictionary."""
```

### 4. `src/ui.py` - User Interface
```python
"""
Terminal user interface with retro Amstrad CPC 464 styling.
"""
from rich.console import Console

class UI:
    def __init__(self):
        """Initialize console with retro styling."""
        self.console = Console()
        
    def show_welcome(self) -> None:
        """Display welcome screen."""
        
    def show_question(self, question: str) -> bool:
        """Display question and get Y/N response."""
        
    def show_guess(self, object_name: str) -> bool:
        """Display guess and get confirmation."""
        
    def ask_new_object(self) -> str:
        """Ask user for the correct object name."""
        
    def ask_distinguishing_question(self, new_obj: str, old_obj: str) -> str:
        """Ask for question to distinguish objects."""
        
    def ask_answer_for_new(self) -> bool:
        """Ask what the answer would be for the new object."""
        
    def show_victory(self) -> None:
        """Display victory message."""
        
    def show_learned(self) -> None:
        """Display learning confirmation."""
        
    def ask_play_again(self) -> bool:
        """Ask if user wants to play again."""
        
    def show_goodbye(self) -> None:
        """Display farewell message."""
```

### 5. `src/storage.py` - JSON Persistence
```python
"""
JSON file storage for knowledge tree persistence.
"""
from pathlib import Path
import json

class Storage:
    def __init__(self, filepath: Path = Path("data/knowledge.json")):
        """Initialize storage with file path."""
        
    def save(self, data: dict) -> None:
        """Save dictionary to JSON file."""
        
    def load(self) -> dict | None:
        """Load dictionary from JSON file. Returns None if not exists."""
        
    def exists(self) -> bool:
        """Check if storage file exists."""
```

## Dependencies

### Runtime Dependencies
```toml
[project]
dependencies = [
    "rich>=13.0.0",  # Terminal styling
]
```

### Development Dependencies
```toml
[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-bdd>=6.0.0",
    "pytest-cov>=4.0.0",
]
```

## File Structure

```
src/
├── __init__.py
├── main.py              # Entry point
├── game.py              # Game controller
├── knowledge_tree.py    # Decision tree logic
├── ui.py                # Terminal UI
└── storage.py           # JSON persistence

tests/
├── __init__.py
├── test_game.py
├── test_knowledge_tree.py
├── test_ui.py
├── test_storage.py
├── contract/
│   ├── __init__.py
│   └── test_features.py
└── fixtures/
    └── sample_knowledge.json

data/
└── knowledge.json       # Persistent knowledge (created at runtime)
```

## Implementation Order

Following TDD and AURORA-IA principles:

### Phase 1: Foundation
1. ✅ Create project structure
2. [ ] Implement `TreeNode` dataclass with tests
3. [ ] Implement `KnowledgeTree` with tests
4. [ ] Implement `Storage` with tests

### Phase 2: Interface
5. [ ] Implement `UI` class with tests
6. [ ] Create Gherkin contract tests

### Phase 3: Integration
7. [ ] Implement `Game` controller with tests
8. [ ] Implement `main.py` entry point
9. [ ] Integration testing

### Phase 4: Polish
10. [ ] Run all contract tests
11. [ ] Check coverage (> 80%)
12. [ ] Documentation review

## Testing Strategy

### Unit Tests
- Each module has corresponding test file
- Mock dependencies for isolation
- Target: 80%+ coverage per module

### Contract Tests (Gherkin)
- `game.feature` - Main game scenarios
- `knowledge_tree.feature` - Tree operations
- `user_interface.feature` - UI interactions

### Integration Tests
- Full game flow with mock input
- Persistence round-trip tests

## Related Documents

- [Specification](./spec.md)
- [Tasks](./tasks.md)
- [Contracts](./contracts/)
