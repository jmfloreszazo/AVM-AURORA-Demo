# language: en

Feature: Animal Vegetable Mineral Game
  As a nostalgic player
  I want to play the classic guessing game
  So that I can relive the Amstrad CPC 464 experience

  Background:
    Given the game is initialized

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

  Scenario: Play again - Yes
    Given a round has finished
    When the system asks "DO YOU WANT TO PLAY AGAIN? (Y/N)"
    And the user answers "Y"
    Then a new round starts

  Scenario: Play again - No
    Given a round has finished
    When the system asks "DO YOU WANT TO PLAY AGAIN? (Y/N)"
    And the user answers "N"
    Then the game ends with a farewell message
