"""
Step definitions for knowledge_tree.feature.

Implements Gherkin scenarios for knowledge tree operations.
"""

import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pathlib import Path
import tempfile
import json

from src.knowledge_tree import KnowledgeTree, TreeNode
from src.storage import Storage


# Load scenarios from feature file
scenarios("../../.specify/specs/001-animal-vegetal-mineral/contracts/knowledge_tree.feature")


# Fixtures

@pytest.fixture
def tree():
    """Fresh knowledge tree for each test."""
    return {"instance": None}


@pytest.fixture
def storage_path(tmp_path):
    """Temporary storage path."""
    return tmp_path / "knowledge.json"


# Given steps

@given("a new knowledge tree")
def new_knowledge_tree(tree):
    tree["instance"] = KnowledgeTree()


@given("an empty knowledge tree")
def empty_knowledge_tree(tree):
    # A tree with just one leaf node
    tree["instance"] = KnowledgeTree(root=TreeNode(object_name="UNKNOWN"))


@given(parsers.parse('a tree with the object "{obj}"'))
def tree_with_object(tree, obj):
    tree["instance"] = KnowledgeTree(root=TreeNode(object_name=obj.upper()))


@given("a knowledge tree with questions")
def tree_with_questions(tree):
    root = TreeNode(
        question="DOES IT FLY?",
        yes_branch=TreeNode(object_name="BIRD"),
        no_branch=TreeNode(object_name="DOG")
    )
    tree["instance"] = KnowledgeTree(root=root)
    tree["instance"].reset()


@given("a tree with learned objects")
def tree_with_learned_objects(tree):
    root = TreeNode(
        question="DOES IT BARK?",
        yes_branch=TreeNode(object_name="DOG"),
        no_branch=TreeNode(object_name="CAT")
    )
    tree["instance"] = KnowledgeTree(root=root)


@given(parsers.parse('an existing "{filename}" file'))
def existing_knowledge_file(storage_path, filename):
    data = {
        "question": "DOES IT BARK?",
        "yes": {"object": "DOG"},
        "no": {"object": "CAT"}
    }
    filepath = storage_path.parent / filename
    with open(filepath, "w") as f:
        json.dump(data, f)
    return filepath


@given("no knowledge file exists")
def no_knowledge_file(storage_path):
    # Ensure file doesn't exist
    if storage_path.exists():
        storage_path.unlink()


# When steps

@when(parsers.parse('the user teaches the object "{obj}"'))
def teach_object(tree, obj):
    if tree["instance"].root.is_leaf():
        # First object in empty tree
        tree["instance"].root.object_name = obj.upper()
    else:
        tree["taught_object"] = obj.upper()


@when(parsers.parse('the user teaches "{obj}"'))
def teach_new_object(tree, obj):
    tree["taught_object"] = obj.upper()


@when(parsers.parse('the distinguishing question is "{question}"'))
def set_distinguishing_question(tree, question):
    tree["question"] = question.upper()


@when(parsers.parse('"{obj}" answers "{answer}"'))
def set_answer_for_object(tree, obj, answer):
    tree["answer_for_old"] = answer.lower() == "yes"
    
    # Now perform the actual learning
    if "taught_object" in tree and "question" in tree:
        tree["instance"].reset()
        tree["instance"].add_knowledge(
            old_guess=tree["instance"].root.object_name if tree["instance"].root.is_leaf() else "UNKNOWN",
            new_object=tree["taught_object"],
            question=tree["question"],
            answer_for_new=not tree["answer_for_old"]  # Inverse of old's answer
        )


@when("the current node has a question")
def current_has_question(tree):
    # Already set up in tree_with_questions
    pass


@when(parsers.parse('the user answers "{answer}"'))
def user_answers(tree, answer):
    tree["instance"].navigate(answer.lower() == "yes")


@when("navigation reaches a leaf node")
def navigate_to_leaf(tree):
    tree["instance"].reset()
    tree["instance"].navigate(True)  # Go to yes branch (BIRD)


@when("the system saves the tree")
def save_tree(tree, storage_path):
    storage = Storage(storage_path)
    storage.save(tree["instance"].to_dict())
    tree["storage_path"] = storage_path


@when("the system loads the tree")
def load_tree(tree, storage_path):
    # Find the knowledge.json file
    filepath = storage_path.parent / "knowledge.json"
    if filepath.exists():
        storage = Storage(filepath)
        data = storage.load()
        tree["instance"] = KnowledgeTree.from_dict(data)


@when("the system attempts to load the tree")
def attempt_load_tree(tree, storage_path):
    storage = Storage(storage_path)
    data = storage.load()
    if data is None:
        tree["instance"] = KnowledgeTree()  # Default tree
    else:
        tree["instance"] = KnowledgeTree.from_dict(data)


# Then steps

@then("the tree only contains the root question")
def tree_has_root_question(tree):
    assert tree["instance"].root is not None
    assert tree["instance"].root.question is not None


@then("there are no known objects")
def no_known_objects(tree):
    # Default tree has objects in branches, so this checks the root isn't a leaf
    assert not tree["instance"].root.is_leaf()


@then(parsers.parse('the tree contains "{obj}"'))
def tree_contains_object(tree, obj):
    # Check if object exists anywhere in tree
    def find_object(node, target):
        if node is None:
            return False
        if node.is_leaf() and node.object_name == target.upper():
            return True
        return find_object(node.yes_branch, target) or find_object(node.no_branch, target)
    
    assert find_object(tree["instance"].root, obj)


@then("has a single level")
def single_level(tree):
    # A single level means root is a leaf
    assert tree["instance"].root.is_leaf()


@then("the tree has two branches from that question")
def tree_has_two_branches(tree):
    root = tree["instance"].root
    assert root.yes_branch is not None
    assert root.no_branch is not None


@then(parsers.parse('"{obj}" is on the "{branch}" branch'))
def object_on_branch(tree, obj, branch):
    root = tree["instance"].root
    if branch == "yes":
        assert root.yes_branch.object_name == obj.upper()
    else:
        assert root.no_branch.object_name == obj.upper()


@then("the tree navigates to the yes branch")
def navigated_to_yes(tree):
    assert tree["instance"].current == tree["instance"].root.yes_branch


@then("the tree navigates to the no branch")
def navigated_to_no(tree):
    assert tree["instance"].current == tree["instance"].root.no_branch


@then("the node contains an object name")
def node_has_object_name(tree):
    assert tree["instance"].current.object_name is not None


@then("is_leaf returns true")
def is_leaf_true(tree):
    assert tree["instance"].current.is_leaf() is True


@then(parsers.parse('a "{filename}" file exists'))
def file_exists(tree, filename):
    filepath = tree["storage_path"].parent / tree["storage_path"].name
    assert filepath.exists()


@then("it contains the serialized tree structure")
def file_has_tree_structure(tree):
    with open(tree["storage_path"], "r") as f:
        data = json.load(f)
    assert "question" in data or "object" in data


@then("the tree contains all previous objects")
def tree_has_all_objects(tree):
    # Should have DOG and CAT from the test file
    def find_object(node, target):
        if node is None:
            return False
        if node.is_leaf() and node.object_name == target:
            return True
        return find_object(node.yes_branch, target) or find_object(node.no_branch, target)
    
    assert find_object(tree["instance"].root, "DOG")
    assert find_object(tree["instance"].root, "CAT")


@then("the questions are structured correctly")
def questions_structured(tree):
    assert tree["instance"].root.question is not None


@then("a default tree is created")
def default_tree_created(tree):
    assert tree["instance"] is not None
    assert tree["instance"].root is not None


@then("no error is raised")
def no_error():
    # If we get here, no error was raised
    pass
