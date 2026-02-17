from __future__ import annotations
from pathlib import Path
from src.utils import format_srt_timestamp, write_srt, clean_and_mkdir

def test_format_srt_timestamp():
    assert format_srt_timestamp(0) == "00:00:00,000"
    assert format_srt_timestamp(1) == "00:00:01,000"
    assert format_srt_timestamp(3661.123) == "01:01:01,123"
    assert format_srt_timestamp(-1) == "00:00:00,000"

def test_write_srt(tmp_path: Path):
    segments = [
        (0.0, 2.0, "Hello"),
        (2.5, 4.5, "World")
    ]
    output_path = tmp_path / "test.srt"
    write_srt(segments, output_path)

    assert output_path.exists()
    content = output_path.read_text(encoding="utf-8")
    assert "1" in content
    assert "00:00:00,000 --> 00:00:02,000" in content
    assert "Hello" in content
    assert "2" in content
    assert "00:00:02,500 --> 00:00:04,500" in content
    assert "World" in content

def test_clean_and_mkdir(tmp_path: Path):
    test_dir = tmp_path / "clean_me"
    test_dir.mkdir()
    (test_dir / "file.txt").write_text("dummy")

    assert test_dir.exists()
    assert (test_dir / "file.txt").exists()

    clean_and_mkdir(test_dir)

    assert test_dir.exists()
    assert not (test_dir / "file.txt").exists()
