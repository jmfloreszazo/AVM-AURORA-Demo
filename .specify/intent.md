# Intent: Animal, Vegetable or Mineral

## Description

Recreate the classic "Animal, Vegetable or Mineral" game from the Amstrad CPC 464,
where the system asks Yes/No questions to guess what the user is thinking and
learns from its mistakes.

## Objectives

- Retro-style console interface emulating the Amstrad CPC 464 aesthetic
- Decision tree-based learning system that grows with each game
- Persistent knowledge between sessions (JSON storage)
- Nostalgic yet modern experience

## User Stories

### As a nostalgic player
- I want to play the classic guessing game from my childhood
- I want to see the retro terminal aesthetic with uppercase text
- I want the game to remember what it has learned

### As a curious user
- I want to teach the game new objects
- I want to see how the game improves over time
- I want to challenge the game with obscure objects

## Game Flow

1. User thinks of an animal, vegetable, or mineral
2. System asks Yes/No questions navigating the decision tree
3. System attempts to guess the object
4. If correct: celebrate and offer new round
5. If incorrect: learn by asking:
   - What was the correct answer?
   - What question would distinguish it from the wrong guess?
   - What would be the answer to that question for the new object?
6. Update knowledge tree and offer new round

## Constraints

- **Language**: Python 3.11+
- **Dependencies**: Minimal (only `rich` for terminal styling)
- **Storage**: Local JSON file (`data/knowledge.json`)
- **Interface**: Terminal/Console only
- **Compatibility**: Linux, macOS, Windows

## Success Criteria

- [ ] Game starts with welcome message in retro style
- [ ] System can navigate decision tree asking Y/N questions
- [ ] System correctly guesses known objects
- [ ] System learns new objects when it fails
- [ ] Knowledge persists between game sessions
- [ ] All Gherkin contracts pass (>95%)
- [ ] Test coverage >80%
