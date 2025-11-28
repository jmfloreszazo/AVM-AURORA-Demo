"""
Tests for the TreeNode dataclass and KnowledgeTree class.

Following TDD: these tests are written first, then implementation.
"""

import pytest
from src.knowledge_tree import TreeNode, KnowledgeTree


class TestTreeNode:
    """Tests for TreeNode dataclass."""

    def test_leaf_node_is_leaf(self):
        """A node with an object_name is a leaf node."""
        node = TreeNode(object_name="DOG")
        assert node.is_leaf() is True

    def test_question_node_is_not_leaf(self):
        """A node with a question is not a leaf node."""
        node = TreeNode(question="DOES IT BARK?")
        assert node.is_leaf() is False

    def test_leaf_node_has_no_branches(self):
        """A leaf node should have no yes/no branches."""
        node = TreeNode(object_name="CAT")
        assert node.yes_branch is None
        assert node.no_branch is None

    def test_question_node_can_have_branches(self):
        """A question node can have yes and no branches."""
        yes_leaf = TreeNode(object_name="DOG")
        no_leaf = TreeNode(object_name="CAT")
        question = TreeNode(
            question="DOES IT BARK?",
            yes_branch=yes_leaf,
            no_branch=no_leaf
        )
        assert question.yes_branch == yes_leaf
        assert question.no_branch == no_leaf


class TestKnowledgeTree:
    """Tests for KnowledgeTree class."""

    def test_create_empty_tree(self):
        """Create a tree with default root."""
        tree = KnowledgeTree()
        assert tree.root is not None

    def test_create_tree_with_root(self):
        """Create a tree with a specific root node."""
        root = TreeNode(object_name="DOG")
        tree = KnowledgeTree(root=root)
        assert tree.root == root

    def test_navigate_yes_branch(self):
        """Navigate to yes branch when answer is True."""
        yes_leaf = TreeNode(object_name="DOG")
        no_leaf = TreeNode(object_name="CAT")
        root = TreeNode(
            question="DOES IT BARK?",
            yes_branch=yes_leaf,
            no_branch=no_leaf
        )
        tree = KnowledgeTree(root=root)
        tree.reset()
        
        result = tree.navigate(answer=True)
        
        assert result == yes_leaf
        assert tree.current == yes_leaf

    def test_navigate_no_branch(self):
        """Navigate to no branch when answer is False."""
        yes_leaf = TreeNode(object_name="DOG")
        no_leaf = TreeNode(object_name="CAT")
        root = TreeNode(
            question="DOES IT BARK?",
            yes_branch=yes_leaf,
            no_branch=no_leaf
        )
        tree = KnowledgeTree(root=root)
        tree.reset()
        
        result = tree.navigate(answer=False)
        
        assert result == no_leaf
        assert tree.current == no_leaf

    def test_reset_returns_to_root(self):
        """Reset should return current pointer to root."""
        yes_leaf = TreeNode(object_name="DOG")
        no_leaf = TreeNode(object_name="CAT")
        root = TreeNode(
            question="DOES IT BARK?",
            yes_branch=yes_leaf,
            no_branch=no_leaf
        )
        tree = KnowledgeTree(root=root)
        tree.reset()
        tree.navigate(answer=True)
        
        tree.reset()
        
        assert tree.current == root

    def test_add_knowledge_splits_leaf(self):
        """Adding knowledge should split a leaf node into a question node."""
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        tree.reset()
        
        tree.add_knowledge(
            old_guess="DOG",
            new_object="CAT",
            question="DOES IT MEOW?",
            answer_for_new=True
        )
        
        assert tree.root.is_leaf() is False
        assert tree.root.question == "DOES IT MEOW?"
        assert tree.root.yes_branch.object_name == "CAT"
        assert tree.root.no_branch.object_name == "DOG"

    def test_add_knowledge_answer_false(self):
        """When answer_for_new is False, new object goes to no branch."""
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        tree.reset()
        
        tree.add_knowledge(
            old_guess="DOG",
            new_object="CAT",
            question="DOES IT BARK?",
            answer_for_new=False
        )
        
        assert tree.root.yes_branch.object_name == "DOG"
        assert tree.root.no_branch.object_name == "CAT"

    def test_to_dict_leaf_node(self):
        """Serialize a leaf node to dictionary."""
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        
        result = tree.to_dict()
        
        assert result == {"object": "DOG"}

    def test_to_dict_question_node(self):
        """Serialize a question node with branches to dictionary."""
        yes_leaf = TreeNode(object_name="DOG")
        no_leaf = TreeNode(object_name="CAT")
        root = TreeNode(
            question="DOES IT BARK?",
            yes_branch=yes_leaf,
            no_branch=no_leaf
        )
        tree = KnowledgeTree(root=root)
        
        result = tree.to_dict()
        
        expected = {
            "question": "DOES IT BARK?",
            "yes": {"object": "DOG"},
            "no": {"object": "CAT"}
        }
        assert result == expected

    def test_from_dict_leaf_node(self):
        """Deserialize a leaf node from dictionary."""
        data = {"object": "DOG"}
        
        tree = KnowledgeTree.from_dict(data)
        
        assert tree.root.object_name == "DOG"
        assert tree.root.is_leaf() is True

    def test_from_dict_question_node(self):
        """Deserialize a question node from dictionary."""
        data = {
            "question": "DOES IT BARK?",
            "yes": {"object": "DOG"},
            "no": {"object": "CAT"}
        }
        
        tree = KnowledgeTree.from_dict(data)
        
        assert tree.root.question == "DOES IT BARK?"
        assert tree.root.yes_branch.object_name == "DOG"
        assert tree.root.no_branch.object_name == "CAT"

    def test_roundtrip_serialization(self):
        """Serialize and deserialize should produce equivalent tree."""
        yes_leaf = TreeNode(object_name="DOG")
        no_leaf = TreeNode(object_name="CAT")
        root = TreeNode(
            question="DOES IT BARK?",
            yes_branch=yes_leaf,
            no_branch=no_leaf
        )
        original = KnowledgeTree(root=root)
        
        data = original.to_dict()
        restored = KnowledgeTree.from_dict(data)
        
        assert restored.to_dict() == data

    def test_get_current_question(self):
        """Get the current node's question."""
        root = TreeNode(question="DOES IT FLY?")
        tree = KnowledgeTree(root=root)
        tree.reset()
        
        assert tree.get_current_question() == "DOES IT FLY?"

    def test_get_current_guess(self):
        """Get the current node's object name when it's a leaf."""
        root = TreeNode(object_name="BIRD")
        tree = KnowledgeTree(root=root)
        tree.reset()
        
        assert tree.get_current_guess() == "BIRD"

    def test_is_current_leaf(self):
        """Check if current node is a leaf."""
        root = TreeNode(object_name="DOG")
        tree = KnowledgeTree(root=root)
        tree.reset()
        
        assert tree.is_current_leaf() is True
