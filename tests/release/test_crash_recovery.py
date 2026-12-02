from __future__ import annotations

import json
import multiprocessing
from multiprocessing.connection import wait
from pathlib import Path

import pytest
from PIL import Image

from civiscribe.domain import ImageFormat
from civiscribe.identity.cache_store import BoundedJsonCache
from civiscribe.orchestration import save_image_batch
from tests.release.worker import run_at_publication, save_request

pytestmark = pytest.mark.release


@pytest.mark.parametrize("operation", ["cache", "sidecar", "png", "jpeg", "webp"])
@pytest.mark.parametrize("after", [False, True])
def test_kill_at_publication_preserves_commits_and_allows_next_save(
    tmp_path: Path, operation: str, after: bool
) -> None:
    cache = BoundedJsonCache(tmp_path / "cache.json", schema_name="crash-test")
    assert cache.merge({"cacheKey": "old", "value": 1}).written
    original = tmp_path / "original.png"
    Image.new("RGB", (8, 8), (17, 23, 41)).save(original)
    original_bytes = original.read_bytes()
    context = multiprocessing.get_context("spawn")
    parent, child = context.Pipe()
    process = context.Process(target=run_at_publication, args=(tmp_path, operation, after, child))
    process.start()
    child.close()
    try:
        ready = wait([parent, process.sentinel], timeout=30)
        assert parent in ready, "worker failed to reach the selected publication boundary"
        assert parent.recv() == "ready"
    finally:
        if process.is_alive():
            process.kill()
        process.join(timeout=15)
        parent.close()
    assert not process.is_alive()
    assert original.read_bytes() == original_bytes
    assert cache.read().records[0]["cacheKey"] in {"old", "new"}
    assert cache.merge({"cacheKey": "recovered", "value": 3}).written
    if (tmp_path / "original.json").exists():
        assert json.loads((tmp_path / "original.json").read_text()) == {"committed": True}
    committed = {path: path.read_bytes() for path in tmp_path.glob("crash_*")}
    for path in committed:
        with Image.open(path) as image:
            image.load()
    outcome = save_image_batch(save_request(tmp_path, ImageFormat.PNG))
    assert len(outcome.saved_images) == 1
    assert all(path.read_bytes() == data for path, data in committed.items())
