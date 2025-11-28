"""
Knowledge Tree module.

Binary decision tree for storing and navigating game knowledge.
Each node is either a question (internal) or an object guess (leaf).
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class TreeNode:
    """
    A node in the knowledge tree.
    
    Can be either:
    - A question node: has question and yes/no branches
    - A leaf node: has object_name (the guess)
    """
    question: Optional[str] = None
    yes_branch: Optional[TreeNode] = None
    no_branch: Optional[TreeNode] = None
    object_name: Optional[str] = None

    def is_leaf(self) -> bool:
        """Check if this node is a leaf (contains an object guess)."""
        return self.object_name is not None


class KnowledgeTree:
    """
    Binary decision tree for the guessing game.
    
    Manages navigation through questions and learning new objects.
    """

    # Default initial question for empty trees
    DEFAULT_QUESTION = "IS IT AN ANIMAL?"
    DEFAULT_YES_OBJECT = "DOG"
    DEFAULT_NO_OBJECT = "ROCK"

    def __init__(self, root: Optional[TreeNode] = None):
        """
        Initialize the knowledge tree.
        
        Args:
            root: Optional root node. If None, creates a default tree.
        """
        if root is None:
            # Create default tree with one question and two objects
            self.root = TreeNode(
                question=self.DEFAULT_QUESTION,
                yes_branch=TreeNode(object_name=self.DEFAULT_YES_OBJECT),
                no_branch=TreeNode(object_name=self.DEFAULT_NO_OBJECT)
            )
        else:
            self.root = root
        self.current: Optional[TreeNode] = None
        self._parent_stack: list[tuple[TreeNode, bool]] = []

    def reset(self) -> None:
        """Reset navigation to the root of the tree."""
        self.current = self.root
        self._parent_stack = []

    def navigate(self, answer: bool) -> TreeNode:
        """
        Navigate to the next node based on yes/no answer.
        
        Args:
            answer: True for yes branch, False for no branch.
            
        Returns:
            The next node after navigation.
        """
        if self.current is None:
            self.current = self.root
            
        # Store parent for potential learning
        self._parent_stack.append((self.current, answer))
        
        if answer:
            self.current = self.current.yes_branch
        else:
            self.current = self.current.no_branch
            
        return self.current

    def add_knowledge(
        self,
        old_guess: str,
        new_object: str,
        question: str,
        answer_for_new: bool
    ) -> None:
        """
        Add new knowledge by splitting the current leaf node.
        
        The current leaf becomes a question node, with the old and new
        objects as its children.
        
        Args:
            old_guess: The object that was incorrectly guessed.
            new_object: The correct object to learn.
            question: Question that distinguishes the two objects.
            answer_for_new: True if new_object answers 'yes' to question.
        """
        if self.current is None or not self.current.is_leaf():
            return
            
        # Create new leaf nodes
        new_leaf = TreeNode(object_name=new_object.upper())
        old_leaf = TreeNode(object_name=old_guess.upper())
        
        # Transform current node into question node
        self.current.question = question.upper()
        self.current.object_name = None
        
        if answer_for_new:
            self.current.yes_branch = new_leaf
            self.current.no_branch = old_leaf
        else:
            self.current.yes_branch = old_leaf
            self.current.no_branch = new_leaf

    def get_current_question(self) -> Optional[str]:
        """Get the question of the current node, if it's a question node."""
        if self.current and not self.current.is_leaf():
            return self.current.question
        return None

    def get_current_guess(self) -> Optional[str]:
        """Get the object name of the current node, if it's a leaf."""
        if self.current and self.current.is_leaf():
            return self.current.object_name
        return None

    def is_current_leaf(self) -> bool:
        """Check if the current node is a leaf."""
        return self.current is not None and self.current.is_leaf()

    def to_dict(self) -> dict:
        """
        Serialize the tree to a dictionary for JSON storage.
        
        Returns:
            Dictionary representation of the tree.
        """
        return self._node_to_dict(self.root)

    def _node_to_dict(self, node: Optional[TreeNode]) -> dict:
        """Recursively convert a node to dictionary."""
        if node is None:
            return {}
            
        if node.is_leaf():
            return {"object": node.object_name}
        
        return {
            "question": node.question,
            "yes": self._node_to_dict(node.yes_branch),
            "no": self._node_to_dict(node.no_branch)
        }

    @classmethod
    def from_dict(cls, data: dict) -> KnowledgeTree:
        """
        Deserialize a tree from a dictionary.
        
        Args:
            data: Dictionary representation of the tree.
            
        Returns:
            New KnowledgeTree instance.
        """
        root = cls._dict_to_node(data)
        return cls(root=root)

    @classmethod
    def _dict_to_node(cls, data: dict) -> Optional[TreeNode]:
        """Recursively convert dictionary to TreeNode."""
        if not data:
            return None
            
        if "object" in data:
            return TreeNode(object_name=data["object"])
        
        return TreeNode(
            question=data.get("question"),
            yes_branch=cls._dict_to_node(data.get("yes", {})),
            no_branch=cls._dict_to_node(data.get("no", {}))
        )
