"""The single release exception must never waive a different audit result."""

from __future__ import annotations

import json
import runpy
import sys
from pathlib import Path

import pytest

from tools import audit_dependencies as audit


@pytest.mark.parametrize(
    "case",
    [
        ("2.0.17", "13.0.0", ["CVE-2026-137940"], "p", 1, True),
        ("2.0.18", "13.0.0", ["CVE-2026-137940"], "p", 1, False),
        ("2.0.17", "13.0.1", ["CVE-2026-137940"], "p", 1, False),
        ("2.0.17", "13.0.0", ["CVE-2026-137940", "other"], "p", 1, False),
        ("2.0.17", "13.0.0", ["other"], "p", 1, False),
        ("2.0.17", "13.0.0", ["CVE-2026-137940"], "other", 1, False),
        ("2.0.17", "13.0.0", ["CVE-2026-137940"], "p", 2, False),
        ("2.0.17", "13.0.0", [], "p", 1, False),
    ],
)
def test_release_audit(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    case: tuple[str, str, list[str], str, int, bool],
) -> None:
    release, version, ids, ref, code, allowed = case
    output = tmp_path / "runtime-sbom.json"
    report = json.dumps(
        {
            "components": [{"name": "pillow", "version": version, "bom-ref": "p"}],
            "vulnerabilities": [{"id": item, "affects": [{"ref": ref}]} for item in ids],
        }
    )
    if not ids:
        output.write_text(report, encoding="utf-8")

    def scan(module: str, run_name: str) -> None:
        assert (module, run_name) == ("pip_audit", "__main__")
        if ids:
            (directory,) = (entry for entry in tmp_path.iterdir() if entry.is_dir())
            target = directory / "audit.json"
            assert sys.argv[-2:] == ["--output", str(target)]
            target.write_text(report, encoding="utf-8")
        raise SystemExit(code)

    monkeypatch.setattr(sys, "argv", ["audit", "--release-audit"])
    monkeypatch.setattr(audit, "REPORT", output)
    monkeypatch.setattr(audit, "__version__", release)
    monkeypatch.setattr(runpy, "run_module", scan)
    if allowed:
        audit.run_release_audit()
    else:
        with pytest.raises(SystemExit) as error:
            audit.run_release_audit()
        assert error.value.code == code
    assert output.read_text(encoding="utf-8") == report


def test_release_output_is_fixed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    target = tmp_path / "other.json"
    monkeypatch.setattr(sys, "argv", ["audit", "--release-audit", "--output", str(target)])
    with pytest.raises(ValueError, match="output is fixed"):
        audit.run_release_audit()
    assert not target.exists()
