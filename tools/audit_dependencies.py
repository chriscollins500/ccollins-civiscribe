"""Run the standard pip-audit CLI with application-native certificate trust."""

from __future__ import annotations

import json
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from civiscribe.version import __version__

REPORT = Path(__file__).resolve().parents[1] / "dist" / "runtime-sbom.json"


def approved_finding(report: Path, version: str) -> bool:
    if version != "2.0.17" or not report.is_file():
        return False
    document = json.loads(report.read_bytes())
    findings = document.get("vulnerabilities", [])
    if len(findings) != 1 or findings[0].get("id") != "CVE-2026-137940":
        return False
    components = document["components"]
    refs = [item["bom-ref"] for item in components]
    pillow = [item for item in components if item["name"].lower() == "pillow"]
    return (
        len(refs) == len(set(refs))
        and len(pillow) == 1
        and pillow[0]["version"] == "13.0.0"
        and bool(pillow[0]["bom-ref"])
        and findings[0].get("affects") == [{"ref": pillow[0]["bom-ref"]}]
    )


def main() -> None:
    if sys.platform in {"win32", "darwin"}:
        import truststore  # noqa: PLC0415

        truststore.inject_into_ssl()
    if "--release-audit" not in sys.argv:
        runpy.run_module("pip_audit", run_name="__main__")
        return
    run_release_audit()


def run_release_audit() -> None:
    sys.argv.remove("--release-audit")
    if any(arg.split("=")[0] in {"-o", "--output"} for arg in sys.argv):
        raise ValueError("Release audit output is fixed")
    with TemporaryDirectory(dir=REPORT.parent) as directory:
        report = Path(directory) / "audit.json"
        sys.argv.extend(["--output", str(report)])
        try:
            runpy.run_module("pip_audit", run_name="__main__")
        except SystemExit as exc:
            if exc.code != 1 or not approved_finding(report, __version__):
                raise
            print(
                "::warning::2.0.17 only: Pillow 13.0.0 CVE-2026-137940 accepted. "
                "CiviScribe does not use ImageMath. Finding retained in runtime-sbom.json."
            )
        finally:
            del sys.argv[-2:]
            if report.is_file():
                report.replace(REPORT)


if __name__ == "__main__":
    main()
