# Tasks: Animal, Vegetable or Mineral

> Task breakdown following AURORA-IA methodology

## Task List

### Phase 1: Foundation

#### TASK-001: Project Setup
- **Status**: In Progress
- **Priority**: High
- **Estimate**: 30 min

**Description**: Create project structure with pyproject.toml and basic files.

**Acceptance Criteria**:
- [ ] `pyproject.toml` with dependencies
- [ ] `src/` directory with `__init__.py`
- [ ] `tests/` directory with `__init__.py`
- [ ] `data/` directory
- [ ] `.gitignore` file

---

#### TASK-002: Implement TreeNode Dataclass
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 1 hour
- **Depends on**: TASK-001

**Description**: Create the TreeNode dataclass for the knowledge tree.

**Test First**:
```python
def test_leaf_node_is_leaf():
    node = TreeNode(object_name="DOG")
    assert node.is_leaf() is True

def test_question_node_is_not_leaf():
    node = TreeNode(question="DOES IT BARK?")
    assert node.is_leaf() is False
```

**Acceptance Criteria**:
- [ ] Tests written and failing
- [ ] TreeNode dataclass implemented
- [ ] All tests passing

---

#### TASK-003: Implement KnowledgeTree
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 2 hours
- **Depends on**: TASK-002

**Description**: Implement the knowledge tree with navigation and learning.

**Test First**:
```python
def test_navigate_yes_branch():
    tree = KnowledgeTree(root=question_node)
    tree.navigate(answer=True)
    assert tree.current == question_node.yes_branch

def test_add_knowledge_splits_leaf():
    tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
    tree.add_knowledge("DOG", "CAT", "DOES IT MEOW?", True)
    assert tree.root.question == "DOES IT MEOW?"
```

**Acceptance Criteria**:
- [ ] Tests written and failing
- [ ] Navigation implemented
- [ ] Learning (add_knowledge) implemented
- [ ] Serialization to dict implemented
- [ ] Deserialization from dict implemented
- [ ] All tests passing

---

#### TASK-004: Implement Storage
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 1 hour
- **Depends on**: TASK-001

**Description**: Implement JSON file persistence.

**Test First**:
```python
def test_save_and_load_roundtrip(tmp_path):
    storage = Storage(tmp_path / "test.json")
    data = {"question": "TEST?"}
    storage.save(data)
    loaded = storage.load()
    assert loaded == data

def test_load_nonexistent_returns_none(tmp_path):
    storage = Storage(tmp_path / "nonexistent.json")
    assert storage.load() is None
```

**Acceptance Criteria**:
- [ ] Tests written and failing
- [ ] Save implemented
- [ ] Load implemented
- [ ] Handle missing file gracefully
- [ ] All tests passing

---

### Phase 2: Interface

#### TASK-005: Implement UI Class
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 2 hours
- **Depends on**: TASK-001

**Description**: Implement terminal UI with retro styling.

**Acceptance Criteria**:
- [ ] Welcome screen displays correctly
- [ ] Y/N input validation works
- [ ] All prompts in UPPERCASE
- [ ] Rich library styling applied
- [ ] All tests passing

---

#### TASK-006: Create Gherkin Contract Files
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 1 hour
- **Depends on**: TASK-001

**Description**: Create .feature files with Gherkin scenarios.

**Files to create**:
- `contracts/game.feature`
- `contracts/knowledge_tree.feature`
- `contracts/user_interface.feature`

**Acceptance Criteria**:
- [ ] game.feature created with scenarios from README
- [ ] knowledge_tree.feature created
- [ ] user_interface.feature created

---

### Phase 3: Integration

#### TASK-007: Implement Game Controller
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 2 hours
- **Depends on**: TASK-003, TASK-004, TASK-005

**Description**: Implement the main Game class that orchestrates everything.

**Acceptance Criteria**:
- [ ] Game initialization works
- [ ] Round flow works correctly
- [ ] Learning sequence works
- [ ] Game loop works
- [ ] All tests passing

---

#### TASK-008: Implement Main Entry Point
- **Status**: Not Started
- **Priority**: Medium
- **Estimate**: 30 min
- **Depends on**: TASK-007

**Description**: Create main.py entry point.

**Acceptance Criteria**:
- [ ] `python -m src.main` runs the game
- [ ] Proper error handling

---

#### TASK-009: Implement Contract Tests
- **Status**: Not Started
- **Priority**: High
- **Estimate**: 3 hours
- **Depends on**: TASK-006, TASK-007

**Description**: Implement pytest-bdd step definitions for Gherkin scenarios.

**Acceptance Criteria**:
- [ ] All game.feature scenarios pass
- [ ] All knowledge_tree.feature scenarios pass
- [ ] All user_interface.feature scenarios pass

---

### Phase 4: Polish

#### TASK-010: Coverage and Documentation
- **Status**: Not Started
- **Priority**: Medium
- **Estimate**: 1 hour
- **Depends on**: TASK-009

**Description**: Ensure coverage > 80% and documentation is complete.

**Acceptance Criteria**:
- [ ] pytest --cov shows > 80%
- [ ] All public functions have docstrings
- [ ] README is accurate

---

#### TASK-011: CI/CD Pipeline
- **Status**: Not Started
- **Priority**: Medium
- **Estimate**: 1 hour
- **Depends on**: TASK-009

**Description**: Create GitHub Actions workflow.

**Acceptance Criteria**:
- [ ] `.github/workflows/aurora-ci.yml` created
- [ ] Pipeline runs on push/PR
- [ ] Contract tests run in CI
- [ ] Coverage report generated

---

## Progress Summary

| Phase | Tasks | Completed | Progress |
|-------|-------|-----------|----------|
| 1. Foundation | 4 | 0 | 0% |
| 2. Interface | 2 | 0 | 0% |
| 3. Integration | 3 | 0 | 0% |
| 4. Polish | 2 | 0 | 0% |
| **Total** | **11** | **0** | **0%** |

## Legend

- Not Started
- In Progress
- Completed
- Blocked
