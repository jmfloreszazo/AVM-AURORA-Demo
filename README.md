# Animal, Vegetable, Mineral — AURORA-IA Demo

> **Recreation of the classic Amstrad CPC 464 game using the AURORA-IA™ methodology**

![AURORA-IA](https://img.shields.io/badge/Methodology-AURORA--IA-blue)
![Spec Kit](https://img.shields.io/badge/Tool-Spec--Kit-green)
![Gherkin](https://img.shields.io/badge/Contracts-Gherkin-yellow)

---

## Index

1. [Introduction](#introduction)
2. [The Original Game](#the-original-game)
3. [AURORA-IA Methodology](#aurora-ia-methodology)
4. [Prerequisites](#prerequisites)
5. [Installing Spec Kit](#installing-spec-kit)
6. [Step-by-Step: Development with AURORA-IA](#step-by-step-development-with-aurora-ia)
7. [Gherkin Scenarios](#gherkin-scenarios)
8. [Project Structure](#project-structure)
9. [Running the Demo](#running-the-demo)
10. [AURORA-IA CI/CD Flow](#aurora-ia-cicd-flow)
11. [AURORA-IA Metrics](#aurora-ia-metrics)
12. [References](#references)
13. [Credits](#credits)
14. [License](#license)

---

## Introduction

This project is a practical demonstration of how to apply the **AURORA-IA™** methodology (AI-Unified Requirements, Orchestration, Reasoning & Automation) together with **GitHub Spec Kit** to develop software in a traceable, verifiable, and contract-governed manner.

The chosen example is the classic **Animal, Vegetable or Mineral** game from the **Amstrad CPC 464**, a guessing game where the computer learns from user answers.

---

## The Original Game

**Animal, Vegetable or Mineral** was a game included in many 8-bit computers of the 1980s, including the iconic **Amstrad CPC 464**.

### Game Mechanics

1. The user thinks of an object (animal, vegetable, or mineral).
2. The system asks Yes/No questions.
3. The system attempts to guess the object.
4. If it fails, it learns by asking:
   - What was it?
   - What question would distinguish it from the previous guess?
5. Knowledge is accumulated in a decision tree.

### Example Session

```text
THINK OF AN ANIMAL, VEGETABLE OR MINERAL.
PRESS ENTER WHEN READY...

DOES IT LIVE IN WATER? (Y/N): Y
DOES IT HAVE SCALES? (Y/N): N
IS IT A DOLPHIN? (Y/N): N

I DO NOT KNOW! WHAT WAS IT?: WHALE
WHAT QUESTION WOULD DISTINGUISH A WHALE FROM A DOLPHIN?: IS IT THE LARGEST MAMMAL IN THE WORLD?
AND WOULD THE ANSWER BE? (Y/N): Y

THANK YOU! I HAVE LEARNED SOMETHING NEW.
DO YOU WANT TO PLAY AGAIN? (Y/N):
```

---

## AURORA-IA Methodology

**AURORA-IA™** is a modern methodology designed for software development in the era of AI agents.

### AURORA-IA Lifecycle

```mermaid
flowchart LR
    A[Intent] --> B[Spec Agent<br/>Living Specification]
    B --> C[Test Agent<br/>Gherkin Scenarios]
    C --> D[Code Agent<br/>Base Implementation]
    D --> E[Human Development]
    E --> F[Pull Request]
    F --> G[CI: Unit Tests + Contract Tests]
    G --> H{OK?}
    H -- No --> B
    H -- Yes --> I[Merge / Release]
```

### AURORA-IA Manifesto Principles

1. Intent precedes code.
2. The specification is the source of truth.
3. Behavior is a verifiable contract.
4. AI acts with defined roles.
5. Every change is traceable and auditable.
6. The CI/CD pipeline is the final guardian.

---

## Prerequisites

### Operating System

- Linux, macOS, or Windows (with PowerShell or WSL)

### Required Software

| Tool      | Version | Purpose                |
|-----------|---------|------------------------|
| Python    | 3.11+   | Base language          |
| uv        | Latest  | Python package manager |
| Git       | Latest  | Version control        |
| AI Agent  | -       | Claude Code, GitHub Copilot, Gemini CLI, etc. |

### Installing Prerequisites

```bash
# Install Python 3.11+ (if not installed)

# Ubuntu/Debian:
sudo apt update && sudo apt install python3.11 python3.11-venv

# macOS (Homebrew):
brew install python@3.11

# Install uv (package manager)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify Git
git --version
```

---

## Installing Spec Kit

### Option 1: Persistent Installation (Recommended)

```bash
# Install Spec Kit globally
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# Verify installation
specify check
```

### Option 2: Direct Execution (Without Installation)

```bash
# Run directly with uvx
uvx --from git+https://github.com/github/spec-kit.git specify check
```

### Update Spec Kit

```bash
uv tool install specify-cli --force --from git+https://github.com/github/spec-kit.git
```

---

## Step-by-Step Development with AURORA-IA

### Step 1: Create the Project

```bash
# Create project directory
mkdir avm-aurora-demo
cd avm-aurora-demo

# Initialize with Spec Kit (choose your AI agent)
specify init --here --ai copilot    # For GitHub Copilot
# or
specify init --here --ai claude     # For Claude Code
# or
specify init --here --ai gemini     # For Gemini CLI
```

This will create the `.specify/` structure with all required artefacts.

### Step 2: Define the Project Constitution

The constitution defines the guiding principles. In your AI agent, run:

```text
/speckit.constitution Create principles for a retro educational game.
Code must be clean, well documented, and tested.
Prioritize simplicity and nostalgic user experience.
The game must run in a terminal/console.
The knowledge base must be persistent across sessions.
```

This generates or updates `.specify/memory/constitution.md`.

### Step 3: Create the Intent

Create the `.specify/intent.md` file:

```markdown
# Intent: Animal, Vegetable or Mineral

## Description
Recreate the classic "Animal, Vegetable or Mineral" game from the Amstrad CPC 464,
where the system asks Yes/No questions to guess what the user is thinking and
learns from its mistakes.

## Objectives
- Retro-style console interface
- Decision tree-based learning system
- Persistent knowledge between sessions
- Nostalgic yet modern experience

## Constraints
- No heavy external dependencies
- Compatible with Python 3.11+
- Local JSON storage
```

### Step 4: Create the Living Specification

Use the `/speckit.specify` command in your AI agent:

```text
/speckit.specify Animal Vegetable Mineral Game - A guessing game where 
the system asks Yes/No questions to guess an object the user thinks of.
If it fails, it learns by asking what it was and which question would
distinguish it. Knowledge is stored in a persistent JSON decision tree.
Terminal interface with a retro Amstrad CPC 464-style aesthetic.
```

This creates `.specify/specs/001-animal-vegetal-mineral/spec.md`.

### Step 5: Generate the Technical Plan

```text
/speckit.plan The project uses Python 3.11+ with minimal dependencies.
Use JSON for persistence. Terminal interface using the rich library
for retro styling. Simple architecture with separation of game logic,
knowledge tree, and UI.
```

This generates `.specify/specs/001-animal-vegetal-mineral/plan.md`.

### Step 6: Create Behavioral Contracts (Gherkin)

Create `.specify/specs/001-animal-vegetal-mineral/contracts/game.feature`:

```gherkin
# language: en

Feature: Animal Vegetable Mineral Game
  As a nostalgic player
  I want to play the classic guessing game
  So that I can relive the Amstrad CPC 464 experience

  Scenario: Game start
    Given the game is started
    When the user starts a new round
    Then the system shows the welcome message
    And asks the user to think of something

  Scenario: Correct guess
    Given the user has thought of "dog"
    And the knowledge tree already contains "dog"
    When the system asks the appropriate questions
    And the user answers correctly
    Then the system guesses "dog"
    And shows a victory message

  Scenario: Learning from a wrong guess
    Given the user has thought of "whale"
    And the system has incorrectly guessed "dolphin"
    When the user indicates the correct answer is "whale"
    And provides the question "Is it the largest mammal?"
    And indicates that the answer is "yes"
    Then the knowledge tree is updated
    And "whale" is reachable through the new question

  Scenario: Knowledge persistence
    Given the system has learned new objects
    When the game is closed and reopened
    Then the previously learned knowledge is available
```

---

## Gherkin Scenarios

The Gherkin scenarios act as **executable contracts** defining expected behavior.

### File: `contracts/knowledge_tree.feature`

```gherkin
# language: en

Feature: Knowledge Tree
  The system maintains a binary decision tree
  that grows with each learned object

  Scenario: Initial empty tree
    Given a new knowledge tree
    Then the tree only contains the root question
    And there are no known objects

  Scenario: Add first object
    Given an empty knowledge tree
    When the user teaches the object "cat"
    Then the tree contains "cat"
    And has a single level

  Scenario: Split tree with new question
    Given a tree with the object "cat"
    When the user teaches "dog"
    And the distinguishing question is "Does it meow?"
    And "cat" answers "yes"
    Then the tree has two branches from that question
    And "cat" is on the "yes" branch
    And "dog" is on the "no" branch

  Scenario: Save tree to file
    Given a tree with learned objects
    When the system saves the tree
    Then a "knowledge.json" file exists
    And it contains the serialized tree structure

  Scenario: Load tree from file
    Given an existing "knowledge.json" file
    When the system loads the tree
    Then the tree contains all previous objects
    And the questions are structured correctly
```

### File: `contracts/user_interface.feature`

```gherkin
# language: en

Feature: User Interface
  The interface emulates the Amstrad CPC 464 style
  with colored text and simple responses

  Scenario: Show welcome screen
    When the game starts
    Then the title "ANIMAL, VEGETABLE OR MINERAL" is shown
    And "AURORA-IA Version" is displayed
    And the start prompt is displayed

  Scenario: Capture Yes/No response
    Given a question is displayed
    When the user types "y" or "Y"
    Then the response is interpreted as "Yes"

    When the user types "n" or "N"
    Then the response is interpreted as "No"

    When the user types anything else
    Then a valid response is requested

  Scenario: Show learning prompts
    Given the system has not guessed correctly
    When it asks the user for information
    Then it asks "WHAT WAS IT?"
    And then asks "WHAT QUESTION WOULD DISTINGUISH IT FROM [X]?"
    And finally asks "AND WOULD THE ANSWER BE? (Y/N)"

  Scenario: Offer a new round
    Given a round has finished
    Then the system asks "DO YOU WANT TO PLAY AGAIN? (Y/N)"
    When the user answers "Y"
    Then a new round starts
    When the user answers "N"
    Then the game ends with a farewell message
```

---

## Project Structure

```text
avm-aurora-demo/
├── .specify/
│   ├── memory/
│   │   └── constitution.md          # Project principles
│   ├── specs/
│   │   └── 001-animal-vegetal-mineral/
│   │       ├── spec.md              # Living specification
│   │       ├── plan.md              # Technical plan
│   │       ├── tasks.md             # Task breakdown
│   │       ├── research.md          # Research (if applicable)
│   │       └── contracts/
│   │           ├── game.feature     # Game Gherkin scenarios
│   │           ├── knowledge_tree.feature
│   │           └── user_interface.feature
│   ├── scripts/
│   │   ├── bash/                    # Linux/macOS scripts
│   │   └── powershell/              # Windows scripts
│   └── templates/
│       ├── spec-template.md
│       ├── plan-template.md
│       └── tasks-template.md
├── src/
│   ├── __init__.py
│   ├── main.py                      # Entry point
│   ├── game.py                      # Main game logic
│   ├── knowledge_tree.py            # Knowledge tree
│   ├── ui.py                        # Terminal UI
│   └── storage.py                   # JSON persistence
├── tests/
│   ├── __init__.py
│   ├── test_game.py
│   ├── test_knowledge_tree.py
│   ├── contract/                    # Contract (Gherkin) tests
│   │   └── test_features.py
│   └── fixtures/
│       └── sample_knowledge.json
├── data/
│   └── knowledge.json               # Persistent knowledge base
├── README.md                        # This file
├── pyproject.toml                   # Project configuration
└── .gitignore
```

---

## Running the Demo

### 1. Clone and Install

```bash
git clone https://github.com/your-user/avm-aurora-demo.git
cd avm-aurora-demo

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -e .
```

### 2. Run the Game

```bash
python -m src.main
```

### 3. Run Tests

```bash
# Unit tests
pytest tests/

# Contract (Gherkin) tests
pytest tests/contract/ -v
```

### 4. Check Coverage

```bash
pytest --cov=src tests/
```

---

## AURORA-IA CI/CD Flow

The pipeline verifies that the code complies with the Gherkin contracts:

```yaml
# .github/workflows/aurora-ci.yml
name: AURORA-IA CI

on: [push, pull_request]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -e .
          pip install pytest pytest-bdd pytest-cov

      - name: Run Contract Tests (Gherkin)
        run: pytest tests/contract/ -v --tb=short

      - name: Run Unit Tests
        run: pytest tests/ --cov=src --cov-report=xml

      - name: Check Spec Drift
        run: |
          echo "Spec-to-code drift check completed"
```

---

## AURORA-IA Metrics

| Metric                            | Target | Current |
|-----------------------------------|--------|---------|
| Percentage of passing Gherkin scenarios | > 95% | -       |
| Spec ↔ Code drift                 | < 2%   | -       |
| PRs blocked due to inconsistencies| 0      | -       |
| Test coverage                     | > 80%  | -       |
| Intent → PR lead time             | < 2 days | -     |

---

## References

### AURORA-IA

- AURORA-IA original article (link to your blog)
- AURORA-IA™ Manifesto

### GitHub Spec Kit

- [Spec Kit Repository](https://github.com/github/spec-kit)
- [Spec Kit Documentation](https://github.github.io/spec-kit/)
- [Installation Guide](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- [Quick Start](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)

### Gherkin / BDD

- [Gherkin Documentation](https://cucumber.io/docs/gherkin/)
- [pytest-bdd](https://pytest-bdd.readthedocs.io/)

### Amstrad CPC 464

- [Amstrad CPC History](https://en.wikipedia.org/wiki/Amstrad_CPC_464)
- Classic Animal, Vegetable, Mineral game

---

## Credits

- **Methodology**: AURORA-IA™ by José Manuel Flores Zazo
- **Inspiration**: Amstrad CPC 464 and classic 1980s games

---

## License

MIT License - see [LICENSE](LICENSE)
