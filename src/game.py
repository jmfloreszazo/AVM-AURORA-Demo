"""
Game controller module.

Orchestrates the game flow, connecting UI, knowledge tree, and storage.
"""

from __future__ import annotations
from typing import Optional

from .knowledge_tree import KnowledgeTree
from .ui import UI
from .storage import Storage


class Game:
    """
    Main game controller.
    
    Manages the game loop, round flow, and learning sequence.
    """

    def __init__(
        self,
        ui: Optional[UI] = None,
        tree: Optional[KnowledgeTree] = None,
        storage: Optional[Storage] = None
    ):
        """
        Initialize the game.
        
        Args:
            ui: User interface instance. Creates default if None.
            tree: Knowledge tree instance. Loads from storage or creates default.
            storage: Storage instance. Creates default if None.
        """
        self.ui = ui if ui else UI()
        self.storage = storage if storage else Storage()
        
        # Load or create knowledge tree
        if tree:
            self.tree = tree
        elif self.storage.exists():
            data = self.storage.load()
            self.tree = KnowledgeTree.from_dict(data) if data else KnowledgeTree()
        else:
            self.tree = KnowledgeTree()

    def run(self) -> None:
        """
        Run the main game loop.
        
        Shows welcome, plays rounds until user quits, then shows goodbye.
        """
        self.ui.show_welcome()
        
        playing = True
        while playing:
            self.ui.show_start_prompt()
            self.play_round()
            playing = self.ui.ask_play_again()
        
        self.ui.show_goodbye()

    def play_round(self) -> None:
        """
        Play one round of the guessing game.
        
        Navigates the tree asking questions until reaching a guess.
        If wrong, learns the new object.
        """
        self.tree.reset()
        
        # Navigate through questions
        while not self.tree.is_current_leaf():
            question = self.tree.get_current_question()
            if question:
                answer = self.ui.show_question(question)
                self.tree.navigate(answer)
        
        # Make a guess
        guess = self.tree.get_current_guess()
        if guess and self.ui.show_guess(guess):
            # Correct guess
            self.ui.show_victory()
        else:
            # Wrong guess - learn
            self._learn_new_object(guess or "UNKNOWN")

    def _learn_new_object(self, old_guess: str) -> None:
        """
        Learn a new object after a wrong guess.
        
        Args:
            old_guess: The object that was incorrectly guessed.
        """
        # Ask what the correct object was
        new_object = self.ui.ask_new_object()
        
        # Ask for distinguishing question
        question = self.ui.ask_distinguishing_question(new_object, old_guess)
        
        # Ask what the answer would be for the new object
        answer_for_new = self.ui.ask_answer_for_new()
        
        # Update the tree
        self.tree.add_knowledge(old_guess, new_object, question, answer_for_new)
        
        # Save to storage
        self.save_knowledge()
        
        # Confirm learning
        self.ui.show_learned()

    def save_knowledge(self) -> None:
        """Save the current knowledge tree to storage."""
        data = self.tree.to_dict()
        self.storage.save(data)
