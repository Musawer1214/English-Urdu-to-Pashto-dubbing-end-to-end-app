import pytest
from src.ffmpeg_utils import _build_atempo_filter

def test_build_atempo_filter_basic():
    # 1.0 means no change, should just return atempo=1.000000
    assert _build_atempo_filter(1.0) == "atempo=1.000000"

def test_build_atempo_filter_fast():
    # 4.0 means 2x speedup twice: atempo=2.000000,atempo=2.000000
    assert _build_atempo_filter(4.0) == "atempo=2.000000,atempo=2.000000"

    # 3.0 means 2x then 1.5x
    assert _build_atempo_filter(3.0) == "atempo=2.000000,atempo=1.500000"

def test_build_atempo_filter_slow():
    # 0.25 means 0.5x slowdown twice
    assert _build_atempo_filter(0.25) == "atempo=0.500000,atempo=0.500000"

    # 0.4 means 0.5x then 0.8x
    assert _build_atempo_filter(0.4) == "atempo=0.500000,atempo=0.800000"

def test_build_atempo_filter_invalid():
    with pytest.raises(ValueError, match="tempo must be > 0"):
        _build_atempo_filter(0)
    with pytest.raises(ValueError, match="tempo must be > 0"):
        _build_atempo_filter(-1.0)
