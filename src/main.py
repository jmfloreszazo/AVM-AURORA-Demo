"""
Main entry point for Animal, Vegetable or Mineral game.

Run with: python -m src.main
"""

from .game import Game


def main() -> None:
    """Initialize and run the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
