"""
Tests for the Game controller class.

Following TDD: these tests are written first, then implementation.
"""

import pytest
from unittest.mock import MagicMock, patch, call
from src.game import Game
from src.knowledge_tree import KnowledgeTree, TreeNode
from src.ui import UI
from src.storage import Storage


class TestGame:
    """Tests for Game class."""

    def test_game_initialization(self):
        """Game should initialize with UI, tree, and storage."""
        ui = MagicMock(spec=UI)
        tree = KnowledgeTree()
        storage = MagicMock(spec=Storage)
        
        game = Game(ui=ui, tree=tree, storage=storage)
        
        assert game.ui == ui
        assert game.tree == tree
        assert game.storage == storage

    def test_game_loads_existing_knowledge(self):
        """Game should load knowledge from storage if it exists."""
        ui = MagicMock(spec=UI)
        storage = MagicMock(spec=Storage)
        storage.exists.return_value = True
        storage.load.return_value = {"object": "DOG"}
        
        game = Game(ui=ui, storage=storage)
        
        storage.load.assert_called_once()
        assert game.tree.root.object_name == "DOG"

    def test_game_creates_default_tree_when_no_storage(self):
        """Game should create default tree when no storage exists."""
        ui = MagicMock(spec=UI)
        storage = MagicMock(spec=Storage)
        storage.exists.return_value = False
        
        game = Game(ui=ui, storage=storage)
        
        assert game.tree is not None
        assert game.tree.root is not None

    def test_play_round_correct_guess(self):
        """When user confirms guess, show victory and return True."""
        ui = MagicMock(spec=UI)
        ui.ask_yes_no.return_value = True  # User confirms guess
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        storage = MagicMock(spec=Storage)
        storage.exists.return_value = False
        game = Game(ui=ui, tree=tree, storage=storage)
        
        # Simulate: show_guess returns True (correct)
        ui.ask_yes_no.return_value = True
        
        result = game.play_round()
        
        ui.show_victory.assert_called_once()

    def test_play_round_wrong_guess_learns(self):
        """When guess is wrong, game should learn new object."""
        ui = MagicMock(spec=UI)
        storage = MagicMock(spec=Storage)
        storage.exists.return_value = False
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        game = Game(ui=ui, tree=tree, storage=storage)
        
        # Simulate: wrong guess, then user teaches
        ui.ask_yes_no.side_effect = [False, True]  # Wrong guess, answer for new
        ui.ask_text.side_effect = ["CAT", "DOES IT MEOW?"]  # New object, question
        
        game.play_round()
        
        ui.show_learned.assert_called_once()
        storage.save.assert_called()

    def test_save_knowledge_calls_storage(self):
        """save_knowledge should serialize tree and save to storage."""
        ui = MagicMock(spec=UI)
        storage = MagicMock(spec=Storage)
        storage.exists.return_value = False
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        game = Game(ui=ui, tree=tree, storage=storage)
        
        game.save_knowledge()
        
        storage.save.assert_called_once()
        saved_data = storage.save.call_args[0][0]
        assert saved_data == {"object": "DOG"}

    def test_run_plays_until_user_quits(self):
        """run should play rounds until user says no to play again."""
        ui = MagicMock(spec=UI)
        storage = MagicMock(spec=Storage)
        storage.exists.return_value = False
        tree = KnowledgeTree(root=TreeNode(object_name="DOG"))
        game = Game(ui=ui, tree=tree, storage=storage)
        
        # First round: correct guess, play again
        # Second round: correct guess, don't play again
        ui.ask_yes_no.side_effect = [True, True, True, False]
        
        game.run()
        
        ui.show_welcome.assert_called_once()
        ui.show_goodbye.assert_called_once()
        assert ui.show_victory.call_count == 2
