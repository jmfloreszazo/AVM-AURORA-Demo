"""
Storage module.

JSON file persistence for the knowledge tree.
"""

from __future__ import annotations
import json
from pathlib import Path
from typing import Optional


class Storage:
    """
    JSON file storage for knowledge tree persistence.
    
    Handles saving and loading the knowledge tree to/from disk.
    """

    DEFAULT_PATH = Path("data/knowledge.json")

    def __init__(self, filepath: Optional[Path] = None):
        """
        Initialize storage with file path.
        
        Args:
            filepath: Path to JSON file. Defaults to data/knowledge.json.
        """
        self.filepath = filepath if filepath else self.DEFAULT_PATH

    def save(self, data: dict) -> None:
        """
        Save dictionary to JSON file.
        
        Creates parent directories if they don't exist.
        
        Args:
            data: Dictionary to save.
        """
        # Create parent directories if needed
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def load(self) -> Optional[dict]:
        """
        Load dictionary from JSON file.
        
        Returns:
            Dictionary from file, or None if file doesn't exist.
        """
        if not self.exists():
            return None
            
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def exists(self) -> bool:
        """
        Check if the storage file exists.
        
        Returns:
            True if file exists, False otherwise.
        """
        return self.filepath.exists()
