"""Importable child-process entry point for the interruption tests."""

from __future__ import annotations

import os
from multiprocessing.connection import Connection
from pathlib import Path
from unittest.mock import patch

import numpy as np

from civiscribe.domain import ImageFormat, ImageFrame
from civiscribe.identity.cache_store import BoundedJsonCache
from civiscribe.orchestration import SaveRequest, save_image_batch
from civiscribe.storage.sidecar import write_sidecar_json


def _checkpoint(channel: Connection) -> None:
    channel.send("ready")
    channel.recv()


def run_at_publication(directory: Path, operation: str, after: bool, channel: Connection) -> None:
    if operation == "cache":
        replace = Path.replace

        def replace_at_boundary(source: Path, target: Path) -> Path:
            if not after:
                _checkpoint(channel)
            try:
                result = replace(source, target)
            except OSError as exc:
                channel.send(
                    {
                        "operation": "cache_replace",
                        "errno": exc.errno,
                        "winerror": getattr(exc, "winerror", None),
                    }
                )
                raise
            if after:
                _checkpoint(channel)
            return result

        with patch.object(Path, "replace", replace_at_boundary):
            result = BoundedJsonCache(directory / "cache.json", schema_name="crash-test").merge(
                {"cacheKey": "new", "value": 2}
            )
            if not result.written:
                channel.send(
                    {"operation": "cache_merge", "issues": [i.code for i in result.issues]}
                )
    else:
        link = os.link

        def link_at_boundary(source: Path, target: Path) -> None:
            if not after:
                _checkpoint(channel)
            link(source, target)
            if after:
                _checkpoint(channel)

        with patch.object(os, "link", link_at_boundary):
            if operation == "sidecar":
                write_sidecar_json(directory / "original.json", '{"committed":true}')
            else:
                save_image_batch(save_request(directory, ImageFormat(operation)))


def save_request(directory: Path, image_format: ImageFormat) -> SaveRequest:
    return SaveRequest(
        images=(ImageFrame(np.full((8, 8, 3), 0.5, dtype=np.float32)),),
        output_root=directory,
        filename_prefix="crash",
        output_format=image_format,
    )
