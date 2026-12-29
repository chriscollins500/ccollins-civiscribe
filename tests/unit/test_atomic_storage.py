from __future__ import annotations

import errno
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from civiscribe.domain import WriteError
from civiscribe.storage import atomic
from civiscribe.storage.paths import OutputPlan


def _plan(directory: Path, *, counter_token: bool = False) -> OutputPlan:
    if counter_token:
        return OutputPlan(directory, directory, "", "%counter%_image", counter_digits=4)
    return OutputPlan(directory, directory, "", "image")


def test_temporary_file_flush_and_hardlink_publication(tmp_path: Path) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"complete")
    atomic.flush_file(temporary)
    destination = atomic.publish_image(temporary, _plan(tmp_path), ".png")
    assert destination.name == "image_00001_.png"
    assert destination.read_bytes() == b"complete"
    assert not temporary.exists()


def test_publication_skips_existing_counter(tmp_path: Path) -> None:
    (tmp_path / "image_00001_.png").write_bytes(b"existing")
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"new")
    destination = atomic.publish_image(temporary, _plan(tmp_path), ".png")
    assert destination.name == "image_00002_.png"
    assert (tmp_path / "image_00001_.png").read_bytes() == b"existing"


@pytest.mark.parametrize("counter_token", [False, True])
def test_hardlink_race_advances_counter(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    counter_token: bool,
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"new")
    original_link = os.link
    calls = 0

    def link_with_race(source: Path, destination: Path) -> None:
        nonlocal calls
        calls += 1
        if calls == 1:
            destination.write_bytes(b"racer")
            raise FileExistsError
        original_link(source, destination)

    monkeypatch.setattr(os, "link", link_with_race)
    destination = atomic.publish_image(
        temporary, _plan(tmp_path, counter_token=counter_token), ".png"
    )
    assert destination.name == ("0002_image.png" if counter_token else "image_00002_.png")
    first_name = "0001_image.png" if counter_token else "image_00001_.png"
    assert (tmp_path / first_name).read_bytes() == b"racer"


def test_link_unavailable_uses_exclusive_reservation(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"complete")
    monkeypatch.setattr(os, "link", lambda *_: (_ for _ in ()).throw(OSError(errno.EPERM, "")))
    destination = atomic.publish_image(temporary, _plan(tmp_path), ".png")
    assert destination.read_bytes() == b"complete"
    assert not temporary.exists()


@pytest.mark.parametrize("counter_token", [False, True])
def test_reservation_race_advances_counter(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    counter_token: bool,
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"complete")
    monkeypatch.setattr(os, "link", lambda *_: (_ for _ in ()).throw(OSError(errno.EPERM, "")))
    original = atomic._publish_with_reservation
    calls = 0

    def publish_with_race(source: Path, destination: Path) -> None:
        nonlocal calls
        calls += 1
        if calls == 1:
            destination.write_bytes(b"racer")
            raise FileExistsError
        original(source, destination)

    monkeypatch.setattr(atomic, "_publish_with_reservation", publish_with_race)
    destination = atomic.publish_image(
        temporary, _plan(tmp_path, counter_token=counter_token), ".png"
    )
    assert destination.name == ("0002_image.png" if counter_token else "image_00002_.png")
    first_name = "0001_image.png" if counter_token else "image_00001_.png"
    assert (tmp_path / first_name).read_bytes() == b"racer"


@pytest.mark.parametrize("reservation", [False, True])
def test_concurrent_token_saves_preserve_every_image(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reservation: bool
) -> None:
    if reservation:
        monkeypatch.setattr(os, "link", lambda *_: (_ for _ in ()).throw(OSError(errno.EPERM, "")))
    monkeypatch.setattr(OutputPlan, "next_counter", lambda *_: 1)
    payloads = {f"image {index}".encode("ascii") for index in range(8)}

    def save(payload: bytes) -> Path:
        temporary = atomic.create_temporary_path(tmp_path, ".png")
        temporary.write_bytes(payload)
        return atomic.publish_image(temporary, _plan(tmp_path, counter_token=True), ".png")

    with ThreadPoolExecutor(max_workers=8) as pool:
        paths = list(pool.map(save, payloads))
    assert {path.name for path in paths} == {f"{index:04}_image.png" for index in range(1, 9)}
    assert {path.read_bytes() for path in paths} == payloads


@pytest.mark.parametrize("reservation", [False, True])
def test_cross_format_stale_allocations(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reservation: bool
) -> None:
    if reservation:
        monkeypatch.setattr(os, "link", lambda *_: (_ for _ in ()).throw(OSError(errno.EPERM, "")))
    monkeypatch.setattr(OutputPlan, "next_counter", lambda *_: 1)
    orphan = tmp_path / "image_00001_.json"
    orphan.write_bytes(b"preserve")
    busy = tmp_path / "image_00002_.civiscribe-claim"
    busy.mkdir()

    def save(ext: str) -> Path:
        temporary = atomic.create_temporary_path(tmp_path, ext)
        temporary.write_bytes(ext.encode())
        return atomic.publish_image(temporary, _plan(tmp_path), ext, sidecar=True)

    extensions = [".png", ".jpg", ".webp"] * 3
    with ThreadPoolExecutor(max_workers=len(extensions)) as pool:
        paths = list(pool.map(save, extensions))
    assert len({p.stem for p in paths}) == len(extensions)
    assert all(p.read_bytes() == p.suffix.encode() for p in paths)
    assert orphan.read_bytes() == b"preserve"
    assert list(tmp_path.glob("*.civiscribe-claim")) == [busy]


def test_claim_unavailable_preserves_pixels(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"pixels")
    orphan = tmp_path / "image_00001_.json"
    orphan.write_bytes(b"preserve")
    monkeypatch.setattr(Path, "mkdir", lambda *_: (_ for _ in ()).throw(PermissionError()))
    saved = atomic.publish_image(temporary, _plan(tmp_path), ".png", sidecar=True)
    assert saved.read_bytes() == b"pixels"
    assert saved.name == "image_00002_.png"
    assert orphan.read_bytes() == b"preserve"


def test_unexpected_link_error_is_not_hidden(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"complete")
    monkeypatch.setattr(os, "link", lambda *_: (_ for _ in ()).throw(OSError(errno.EIO, "")))
    with pytest.raises(OSError):
        atomic.publish_image(temporary, _plan(tmp_path), ".png")
    assert temporary.exists()


def test_failed_reservation_replace_removes_placeholder(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    temporary.write_bytes(b"complete")
    destination = tmp_path / "final.png"

    def fail_replace(self: Path, target: Path) -> Path:
        raise OSError

    monkeypatch.setattr(Path, "replace", fail_replace)
    with pytest.raises(OSError):
        atomic._publish_with_reservation(temporary, destination)
    assert not destination.exists()
    assert temporary.exists()


def test_counter_exhaustion_is_stable_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    temporary = atomic.create_temporary_path(tmp_path, ".png")
    monkeypatch.setattr(
        OutputPlan,
        "next_counter",
        lambda self, extension: atomic.MAX_COUNTER + 1,
    )
    with pytest.raises(WriteError, match="output_counter_exhausted"):
        atomic.publish_image(temporary, _plan(tmp_path), ".png")


@pytest.mark.parametrize("extension", ["png", ".tar.gz", "../jpg"])
def test_atomic_storage_rejects_untrusted_extensions(
    tmp_path: Path,
    extension: str,
) -> None:
    with pytest.raises(WriteError, match="output_extension_invalid"):
        atomic.create_temporary_path(tmp_path, extension)


def test_atomic_storage_publishes_each_supported_extension(tmp_path: Path) -> None:
    for extension in (".png", ".jpg", ".webp"):
        temporary = atomic.create_temporary_path(tmp_path, extension)
        assert temporary.name.endswith(f"{extension}.tmp")
        temporary.write_bytes(extension.encode("ascii"))
        destination = atomic.publish_image(temporary, _plan(tmp_path), extension)
        assert destination.name == f"image_00001_{extension}"
