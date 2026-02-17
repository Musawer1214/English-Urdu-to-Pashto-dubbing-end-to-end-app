from __future__ import annotations
from src.config import APP_ROOT, OUTPUTS_DIR, PipelineConfig

def test_paths():
    assert OUTPUTS_DIR.is_relative_to(APP_ROOT)
    assert (APP_ROOT / "outputs") == OUTPUTS_DIR

def test_pipeline_config_defaults():
    cfg = PipelineConfig()
    assert cfg.source_lang == "auto"
    assert cfg.target_lang == "pbt"
    assert cfg.device_policy == "auto"
    assert cfg.chunk_seconds == 20

def test_pipeline_config_custom():
    cfg = PipelineConfig(chunk_seconds=30, source_lang="eng")
    assert cfg.chunk_seconds == 30
    assert cfg.source_lang == "eng"
