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

  Scenario: Navigate tree with yes answer
    Given a knowledge tree with questions
    When the current node has a question
    And the user answers "yes"
    Then the tree navigates to the yes branch

  Scenario: Navigate tree with no answer
    Given a knowledge tree with questions
    When the current node has a question
    And the user answers "no"
    Then the tree navigates to the no branch

  Scenario: Reach leaf node
    Given a knowledge tree with questions
    When navigation reaches a leaf node
    Then the node contains an object name
    And is_leaf returns true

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

  Scenario: Handle missing file gracefully
    Given no knowledge file exists
    When the system attempts to load the tree
    Then a default tree is created
    And no error is raised
