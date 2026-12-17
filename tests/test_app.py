
import pytest
from app import find_duplicates


def test_duplicate_files(tmp_path):
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    file1.write_text("Hello World")
    file2.write_text("Hello World")

    result = find_duplicates(str(tmp_path))

    assert len(result) == 1


def test_no_duplicates(tmp_path):
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    file1.write_text("Hello")
    file2.write_text("Welcome")

    result = find_duplicates(str(tmp_path))

    assert len(result) == 0


def test_invalid_folder():
    with pytest.raises(ValueError):
        find_duplicates("non_existing_folder_12345")
