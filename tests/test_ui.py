"""
Tests for the UI class.

Following TDD: these tests are written first, then implementation.
"""

import pytest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.ui import UI


class TestUI:
    """Tests for UI class."""

    def test_parse_yes_lowercase(self):
        """'y' should be parsed as True."""
        ui = UI()
        assert ui.parse_yes_no("y") is True

    def test_parse_yes_uppercase(self):
        """'Y' should be parsed as True."""
        ui = UI()
        assert ui.parse_yes_no("Y") is True

    def test_parse_no_lowercase(self):
        """'n' should be parsed as False."""
        ui = UI()
        assert ui.parse_yes_no("n") is False

    def test_parse_no_uppercase(self):
        """'N' should be parsed as False."""
        ui = UI()
        assert ui.parse_yes_no("N") is False

    def test_parse_invalid_returns_none(self):
        """Invalid input should return None."""
        ui = UI()
        assert ui.parse_yes_no("maybe") is None
        assert ui.parse_yes_no("") is None
        assert ui.parse_yes_no("yes") is None

    def test_format_question_uppercase(self):
        """Questions should be formatted in uppercase with (Y/N)."""
        ui = UI()
        result = ui.format_question("does it fly?")
        assert result == "DOES IT FLY? (Y/N): "

    def test_format_question_already_uppercase(self):
        """Already uppercase questions should remain uppercase."""
        ui = UI()
        result = ui.format_question("DOES IT FLY?")
        assert result == "DOES IT FLY? (Y/N): "

    def test_format_guess_uppercase(self):
        """Guesses should be formatted in uppercase."""
        ui = UI()
        result = ui.format_guess("elephant")
        assert result == "IS IT A ELEPHANT? (Y/N): "

    def test_format_object_name_uppercase(self):
        """Object names should be converted to uppercase."""
        ui = UI()
        result = ui.format_object_name("dog")
        assert result == "DOG"

    @patch('builtins.input', return_value='y')
    def test_ask_yes_no_returns_true(self, mock_input):
        """ask_yes_no should return True for 'y' input."""
        ui = UI()
        result = ui.ask_yes_no("TEST?")
        assert result is True

    @patch('builtins.input', return_value='n')
    def test_ask_yes_no_returns_false(self, mock_input):
        """ask_yes_no should return False for 'n' input."""
        ui = UI()
        result = ui.ask_yes_no("TEST?")
        assert result is False

    @patch('builtins.input', side_effect=['invalid', 'y'])
    def test_ask_yes_no_retries_on_invalid(self, mock_input):
        """ask_yes_no should retry on invalid input."""
        ui = UI()
        result = ui.ask_yes_no("TEST?")
        assert result is True
        assert mock_input.call_count == 2

    @patch('builtins.input', return_value='whale')
    def test_ask_text_returns_uppercase(self, mock_input):
        """ask_text should return input in uppercase."""
        ui = UI()
        result = ui.ask_text("WHAT WAS IT?")
        assert result == "WHALE"

    @patch('builtins.input', return_value='')
    @patch('builtins.input', side_effect=['', 'cat'])
    def test_ask_text_retries_on_empty(self, mock_input):
        """ask_text should retry on empty input."""
        ui = UI()
        with patch('builtins.input', side_effect=['', 'cat']):
            result = ui.ask_text("WHAT WAS IT?")
        assert result == "CAT"
