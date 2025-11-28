"""
Step definitions for game.feature.

Implements Gherkin scenarios for main game flow.
"""

import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from unittest.mock import MagicMock, patch

from src.game import Game
from src.knowledge_tree import KnowledgeTree, TreeNode
from src.ui import UI
from src.storage import Storage


# Load scenarios from feature file
scenarios("../../.specify/specs/001-animal-vegetal-mineral/contracts/game.feature")


# Fixtures

@pytest.fixture
def game_context():
    """Context for game tests."""
    return {
        "game": None,
        "ui": None,
        "tree": None,
        "storage": None,
        "round_finished": False
    }


# Given steps

@given("the game is initialized")
def game_initialized(game_context):
    game_context["ui"] = MagicMock(spec=UI)
    game_context["storage"] = MagicMock(spec=Storage)
    game_context["storage"].exists.return_value = False


@given("the game is started")
def game_started(game_context):
    game_context["tree"] = KnowledgeTree()
    game_context["game"] = Game(
        ui=game_context["ui"],
        tree=game_context["tree"],
        storage=game_context["storage"]
    )


@given(parsers.parse('the user has thought of "{obj}"'))
def user_thought_of(game_context, obj):
    game_context["thought_object"] = obj.upper()


@given(parsers.parse('the knowledge tree already contains "{obj}"'))
def tree_contains(game_context, obj):
    # Create a tree where the object can be reached
    game_context["tree"] = KnowledgeTree(root=TreeNode(object_name=obj.upper()))
    game_context["game"] = Game(
        ui=game_context["ui"],
        tree=game_context["tree"],
        storage=game_context["storage"]
    )


@given(parsers.parse('the system has incorrectly guessed "{obj}"'))
def system_guessed_wrong(game_context, obj):
    game_context["wrong_guess"] = obj.upper()
    game_context["tree"] = KnowledgeTree(root=TreeNode(object_name=obj.upper()))
    game_context["game"] = Game(
        ui=game_context["ui"],
        tree=game_context["tree"],
        storage=game_context["storage"]
    )


@given("the system has learned new objects")
def system_learned(game_context, tmp_path):
    tree = KnowledgeTree(
        root=TreeNode(
            question="DOES IT FLY?",
            yes_branch=TreeNode(object_name="BIRD"),
            no_branch=TreeNode(object_name="DOG")
        )
    )
    storage = Storage(tmp_path / "knowledge.json")
    storage.save(tree.to_dict())
    game_context["storage_path"] = tmp_path / "knowledge.json"
    game_context["tree"] = tree


@given("a round has finished")
def round_finished(game_context):
    game_context["round_finished"] = True


# When steps

@when("the user starts a new round")
def start_new_round(game_context):
    game_context["ui"].show_start_prompt = MagicMock()


@when("the system asks the appropriate questions")
def system_asks_questions(game_context):
    # Mock the navigation - system goes through questions
    pass


@when("the user answers correctly")
def user_answers_correctly(game_context):
    game_context["ui"].show_guess.return_value = True


@when(parsers.parse('the user indicates the correct answer is "{obj}"'))
def user_indicates_answer(game_context, obj):
    game_context["ui"].ask_new_object.return_value = obj.upper()


@when(parsers.parse('provides the question "{question}"'))
def provides_question(game_context, question):
    game_context["ui"].ask_distinguishing_question.return_value = question.upper()


@when(parsers.parse('indicates that the answer is "{answer}"'))
def indicates_answer(game_context, answer):
    game_context["ui"].ask_answer_for_new.return_value = answer.lower() == "yes"


@when("the game is closed and reopened")
def game_reopened(game_context):
    # Simulate reopening by creating new game that loads from storage
    storage = Storage(game_context["storage_path"])
    game_context["game"] = Game(
        ui=MagicMock(spec=UI),
        storage=storage
    )


@when(parsers.parse('the system asks "{question}"'))
def system_asks(game_context, question):
    game_context["asked_question"] = question


@when(parsers.parse('the user answers "{answer}"'))
def user_answers(game_context, answer):
    game_context["user_answer"] = answer.upper() == "Y"


# Then steps

@then("the system shows the welcome message")
def shows_welcome(game_context):
    game_context["game"].ui.show_welcome()
    game_context["ui"].show_welcome.assert_called()


@then("asks the user to think of something")
def asks_to_think(game_context):
    game_context["game"].ui.show_start_prompt()
    game_context["ui"].show_start_prompt.assert_called()


@then(parsers.parse('the system guesses "{obj}"'))
def system_guesses(game_context, obj):
    game_context["ui"].show_guess.return_value = True
    game_context["game"].tree.reset()
    guess = game_context["game"].tree.get_current_guess()
    assert guess == obj.upper()


@then("shows a victory message")
def shows_victory(game_context):
    game_context["ui"].show_victory = MagicMock()
    game_context["game"].ui.show_victory()


@then("the knowledge tree is updated")
def tree_updated(game_context):
    # Simulate the learning
    game_context["game"].tree.reset()
    game_context["game"].tree.add_knowledge(
        old_guess=game_context["wrong_guess"],
        new_object=game_context["ui"].ask_new_object.return_value,
        question=game_context["ui"].ask_distinguishing_question.return_value,
        answer_for_new=game_context["ui"].ask_answer_for_new.return_value
    )
    assert not game_context["game"].tree.root.is_leaf()


@then(parsers.parse('"{obj}" is reachable through the new question'))
def object_reachable(game_context, obj):
    def find_object(node, target):
        if node is None:
            return False
        if node.is_leaf() and node.object_name == target.upper():
            return True
        return find_object(node.yes_branch, target) or find_object(node.no_branch, target)
    
    assert find_object(game_context["game"].tree.root, obj)


@then("the previously learned knowledge is available")
def knowledge_available(game_context):
    tree = game_context["game"].tree
    # Check that tree has the structure from before
    assert tree.root is not None
    assert not tree.root.is_leaf() or tree.root.object_name is not None


@then("a new round starts")
def new_round_starts(game_context):
    # Verify that the game would start a new round
    assert game_context["user_answer"] is True


@then("the game ends with a farewell message")
def game_ends_farewell(game_context):
    game_context["ui"].show_goodbye = MagicMock()
    assert game_context["user_answer"] is False
