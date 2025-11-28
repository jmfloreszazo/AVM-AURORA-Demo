# language: en

Feature: User Interface
  The interface emulates the Amstrad CPC 464 style
  with colored text and simple responses

  Scenario: Show welcome screen
    When the game starts
    Then the title "ANIMAL, VEGETABLE OR MINERAL" is shown
    And "AURORA-IA VERSION" is displayed
    And the start prompt is displayed

  Scenario: Capture Yes response with lowercase
    Given a question is displayed
    When the user types "y"
    Then the response is interpreted as "Yes"

  Scenario: Capture Yes response with uppercase
    Given a question is displayed
    When the user types "Y"
    Then the response is interpreted as "Yes"

  Scenario: Capture No response with lowercase
    Given a question is displayed
    When the user types "n"
    Then the response is interpreted as "No"

  Scenario: Capture No response with uppercase
    Given a question is displayed
    When the user types "N"
    Then the response is interpreted as "No"

  Scenario: Invalid input handling
    Given a question is displayed
    When the user types "maybe"
    Then a valid response is requested
    And the question is displayed again

  Scenario: Show learning prompts
    Given the system has not guessed correctly
    When it asks the user for information
    Then it asks "WHAT WAS IT?"
    And then asks "WHAT QUESTION WOULD DISTINGUISH IT FROM [X]?"
    And finally asks "AND WOULD THE ANSWER BE? (Y/N)"

  Scenario: Display question in uppercase
    Given a question "does it fly?" exists in the tree
    When the question is displayed
    Then it appears as "DOES IT FLY? (Y/N)"

  Scenario: Display guess in uppercase
    Given an object "elephant" exists in the tree
    When the guess is displayed
    Then it appears as "IS IT A ELEPHANT? (Y/N)"

  Scenario: Show victory message
    Given the system has guessed correctly
    Then the message "I KNEW IT!" is displayed
    Or the message "I WIN!" is displayed

  Scenario: Show learning confirmation
    Given the system has learned a new object
    Then the message "THANK YOU! I HAVE LEARNED SOMETHING NEW." is displayed

  Scenario: Offer a new round
    Given a round has finished
    Then the system asks "DO YOU WANT TO PLAY AGAIN? (Y/N)"

  Scenario: Show farewell message
    Given the user chooses not to play again
    Then a farewell message is displayed
    And the game exits gracefully
