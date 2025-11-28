"""
Tests for the Storage class.

Following TDD: these tests are written first, then implementation.
"""

import json
import pytest
from pathlib import Path
from src.storage import Storage


class TestStorage:
    """Tests for Storage class."""

    def test_save_creates_file(self, tmp_path: Path):
        """Saving data should create the JSON file."""
        filepath = tmp_path / "test.json"
        storage = Storage(filepath)
        data = {"question": "TEST?"}
        
        storage.save(data)
        
        assert filepath.exists()

    def test_save_writes_valid_json(self, tmp_path: Path):
        """Saved file should contain valid JSON."""
        filepath = tmp_path / "test.json"
        storage = Storage(filepath)
        data = {"question": "TEST?"}
        
        storage.save(data)
        
        with open(filepath, "r") as f:
            loaded = json.load(f)
        assert loaded == data

    def test_load_returns_data(self, tmp_path: Path):
        """Loading should return the saved data."""
        filepath = tmp_path / "test.json"
        data = {"question": "TEST?"}
        with open(filepath, "w") as f:
            json.dump(data, f)
        storage = Storage(filepath)
        
        result = storage.load()
        
        assert result == data

    def test_load_nonexistent_returns_none(self, tmp_path: Path):
        """Loading non-existent file should return None."""
        filepath = tmp_path / "nonexistent.json"
        storage = Storage(filepath)
        
        result = storage.load()
        
        assert result is None

    def test_save_and_load_roundtrip(self, tmp_path: Path):
        """Save and load should produce identical data."""
        filepath = tmp_path / "test.json"
        storage = Storage(filepath)
        data = {
            "question": "DOES IT BARK?",
            "yes": {"object": "DOG"},
            "no": {"object": "CAT"}
        }
        
        storage.save(data)
        loaded = storage.load()
        
        assert loaded == data

    def test_exists_returns_true_when_file_exists(self, tmp_path: Path):
        """exists() should return True when file exists."""
        filepath = tmp_path / "test.json"
        filepath.write_text("{}")
        storage = Storage(filepath)
        
        assert storage.exists() is True

    def test_exists_returns_false_when_no_file(self, tmp_path: Path):
        """exists() should return False when file does not exist."""
        filepath = tmp_path / "nonexistent.json"
        storage = Storage(filepath)
        
        assert storage.exists() is False

    def test_save_creates_parent_directories(self, tmp_path: Path):
        """Save should create parent directories if they don't exist."""
        filepath = tmp_path / "subdir" / "nested" / "test.json"
        storage = Storage(filepath)
        data = {"test": "data"}
        
        storage.save(data)
        
        assert filepath.exists()

    def test_default_filepath(self):
        """Default filepath should be data/knowledge.json."""
        storage = Storage()
        
        assert storage.filepath.name == "knowledge.json"
        assert "data" in str(storage.filepath)
