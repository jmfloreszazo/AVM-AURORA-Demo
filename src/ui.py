"""
User Interface module.

Terminal UI with retro Amstrad CPC 464 styling.
"""

from __future__ import annotations
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.text import Text


class UI:
    """
    Terminal user interface with retro styling.
    
    Emulates the Amstrad CPC 464 experience with uppercase text
    and simple Y/N interactions.
    """

    # Color scheme inspired by Amstrad CPC 464 amber monitor
    TITLE_COLOR = "yellow"
    TEXT_COLOR = "green"
    PROMPT_COLOR = "cyan"
    ERROR_COLOR = "red"

    def __init__(self):
        """Initialize the UI with Rich console."""
        self.console = Console()

    def show_welcome(self) -> None:
        """Display the welcome screen."""
        title = Text()
        title.append("ANIMAL, VEGETABLE OR MINERAL\n", style=f"bold {self.TITLE_COLOR}")
        title.append("AURORA-IA VERSION\n\n", style=self.TEXT_COLOR)
        title.append("RECREATION OF THE CLASSIC AMSTRAD CPC 464 GAME", style="dim")
        
        panel = Panel(
            title,
            border_style=self.TITLE_COLOR,
            padding=(1, 2)
        )
        self.console.print(panel)
        self.console.print()

    def show_start_prompt(self) -> None:
        """Ask user to think of something and press Enter."""
        self.console.print(
            "THINK OF AN ANIMAL, VEGETABLE OR MINERAL.",
            style=self.TEXT_COLOR
        )
        input("PRESS ENTER WHEN READY...")
        self.console.print()

    def show_question(self, question: str) -> bool:
        """
        Display a question and get Y/N response.
        
        Args:
            question: The question to display.
            
        Returns:
            True for yes, False for no.
        """
        formatted = self.format_question(question)
        return self.ask_yes_no(formatted)

    def show_guess(self, object_name: str) -> bool:
        """
        Display a guess and ask for confirmation.
        
        Args:
            object_name: The object to guess.
            
        Returns:
            True if correct, False if wrong.
        """
        formatted = self.format_guess(object_name)
        return self.ask_yes_no(formatted)

    def ask_new_object(self) -> str:
        """
        Ask user for the correct object name.
        
        Returns:
            The object name in uppercase.
        """
        self.console.print("I DO NOT KNOW!", style=f"bold {self.TEXT_COLOR}")
        return self.ask_text("WHAT WAS IT?")

    def ask_distinguishing_question(self, new_obj: str, old_obj: str) -> str:
        """
        Ask for a question to distinguish two objects.
        
        Args:
            new_obj: The new object to learn.
            old_obj: The object that was guessed.
            
        Returns:
            The distinguishing question in uppercase.
        """
        prompt = f"WHAT QUESTION WOULD DISTINGUISH A {new_obj} FROM A {old_obj}?"
        return self.ask_text(prompt)

    def ask_answer_for_new(self) -> bool:
        """
        Ask what the answer would be for the new object.
        
        Returns:
            True for yes, False for no.
        """
        return self.ask_yes_no("AND WOULD THE ANSWER BE? (Y/N): ")

    def show_victory(self) -> None:
        """Display victory message."""
        self.console.print()
        self.console.print("I KNEW IT!", style=f"bold {self.TITLE_COLOR}")
        self.console.print()

    def show_learned(self) -> None:
        """Display learning confirmation."""
        self.console.print()
        self.console.print(
            "THANK YOU! I HAVE LEARNED SOMETHING NEW.",
            style=f"bold {self.TEXT_COLOR}"
        )
        self.console.print()

    def ask_play_again(self) -> bool:
        """
        Ask if user wants to play again.
        
        Returns:
            True to play again, False to quit.
        """
        return self.ask_yes_no("DO YOU WANT TO PLAY AGAIN? (Y/N): ")

    def show_goodbye(self) -> None:
        """Display farewell message."""
        self.console.print()
        self.console.print(
            "THANK YOU FOR PLAYING!",
            style=f"bold {self.TITLE_COLOR}"
        )
        self.console.print("GOODBYE.", style=self.TEXT_COLOR)
        self.console.print()

    def show_error(self, message: str) -> None:
        """Display an error message."""
        self.console.print(message.upper(), style=self.ERROR_COLOR)

    # Helper methods

    def parse_yes_no(self, response: str) -> Optional[bool]:
        """
        Parse a Y/N response.
        
        Args:
            response: User input string.
            
        Returns:
            True for y/Y, False for n/N, None for invalid.
        """
        response = response.strip().upper()
        if response == "Y":
            return True
        if response == "N":
            return False
        return None

    def format_question(self, question: str) -> str:
        """
        Format a question for display.
        
        Args:
            question: The question text.
            
        Returns:
            Uppercase question with (Y/N) suffix.
        """
        q = question.upper().rstrip("?").rstrip()
        return f"{q}? (Y/N): "

    def format_guess(self, object_name: str) -> str:
        """
        Format a guess for display.
        
        Args:
            object_name: The object to guess.
            
        Returns:
            Formatted guess question.
        """
        name = object_name.upper()
        return f"IS IT A {name}? (Y/N): "

    def format_object_name(self, name: str) -> str:
        """
        Format an object name (convert to uppercase).
        
        Args:
            name: The object name.
            
        Returns:
            Uppercase name.
        """
        return name.upper()

    def ask_yes_no(self, prompt: str) -> bool:
        """
        Ask a yes/no question and get validated response.
        
        Retries until valid input is received.
        
        Args:
            prompt: The prompt to display.
            
        Returns:
            True for yes, False for no.
        """
        while True:
            self.console.print(prompt, style=self.PROMPT_COLOR, end="")
            response = input()
            result = self.parse_yes_no(response)
            if result is not None:
                return result
            self.show_error("PLEASE ANSWER Y OR N.")

    def ask_text(self, prompt: str) -> str:
        """
        Ask for text input.
        
        Retries until non-empty input is received.
        
        Args:
            prompt: The prompt to display.
            
        Returns:
            User input in uppercase.
        """
        while True:
            self.console.print(f"{prompt.upper()} ", style=self.PROMPT_COLOR, end="")
            response = input().strip()
            if response:
                return response.upper()
            self.show_error("PLEASE ENTER A RESPONSE.")
