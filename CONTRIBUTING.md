# Contributing

CiviScribe targets the current ComfyUI Desktop release and Python 3.12.

## Ways to contribute

Questions and early ideas fit well in
[Discussions](https://github.com/chriscollins500/ccollins-civiscribe/discussions).
The [support guide](SUPPORT.md) links the bug and feature forms. Small fixes,
documentation improvements, and reviewed translations are welcome through
pull requests. Follow the [community guidelines](CODE_OF_CONDUCT.md).

For code changes, describe the trigger and resulting behavior. Include a
focused synthetic regression when it catches a bug or preserves an important
contract. Review fixtures, logs, screenshots, and examples for private content.
The pull-request template provides space to record validation and limitations.

## Governing engineering principles

Maximum technical ambition is a governing requirement of CiviScribe. Read the
[engineering principles](docs/dev/engineering_principles.md) before making
consequential decisions. They cover the entire project, including architecture,
algorithms, protocols, implementation, tooling, design, and capabilities.

Investigate the strongest plausible alternatives, including recent research,
experimental implementations, theory, unconventional combinations, and original
methods. Speculative R&D may begin at TRL 1 where appropriate. Uncertainty
calls for investigation and experimentation, and promising approaches should
progress through implementation and meaningful evaluation.

Use the principles' [decision evidence](docs/dev/engineering_principles.md#decision-evidence)
requirements in design documents and reviews. Explain concrete constraints,
evidence, or tradeoffs when selecting a conventional approach. Clearly separate
demonstrated capability, theoretical support, and speculative assumptions, and
support improvement claims with comparable baselines and reproducible results.

## Development

Create or update the locked environment with `uv sync`, install frontend
dependencies with `npm ci`, and run the standard checks with:

```powershell
python -m nox -s python frontend build
```

The Python session runs formatting, linting, strict typing, locale and golden
fixture validation, sidecar and repository-documentation checks, and the test suite with 100 percent
line and branch coverage. The frontend session runs formatting, linting,
TypeScript checks, and Node tests. The build session creates and audits the
wheel, source distribution, and ComfyUI private-test ZIP.

For documentation work, run the offline documentation check directly.

```powershell
python -m tools.validate_repository_docs
```

It checks local links, wiki destinations, documented node inputs, and JSON
examples. Hosted Validation also runs this check. Dependency review checks
new dependency changes for moderate-or-higher known vulnerabilities. CodeQL
uses the extended suite with local and remote input sources. Dependabot
checks uv, npm, and pinned GitHub Actions for updates each weekday.
Dependency pull requests also run release-interruption tests, benchmarks,
and supply-chain audits. Frontend tests check the native compiler/backend
pairing. The Python lock retains upstream dependency compatibility bounds.

The [repository maintenance guide](docs/repository_maintenance.md) records
labels, history protection, security settings, and the publication process.

### Website and interactive examples

The [GitHub Pages site](https://chriscollins500.github.io/ccollins-civiscribe/)
renders the reviewed wiki and technical documents directly. Update those source
documents so the website and wiki stay consistent. The homepage, educational
playground, and static assets live in `docs/site`.

Run `python -m tools.build_site` and `python -m tools.validate_site` to build
and audit the public output. The [website development guide](docs/site/README.md)
includes local preview, pure JavaScript tests, desktop/mobile browser checks,
accessibility checks, and deployment details. The Website workflow tests and
attests the exact artifact before publishing it from `main`.

The same tested commit synchronizes reviewed Markdown to the GitHub wiki before
website deployment. Edit `docs/wiki`, including `_Sidebar.md` and `_Footer.md`,
through a repository change rather than editing the published wiki directly.
The publisher changes only named source pages, preserves attachments, and
fails on unreviewed extra pages. It never deletes unknown wiki content.

The normal Python gate also checks public navigation, package-version identity,
guide coverage, and full commit pins for workflow actions. Discussion forms
and issue forms route questions, ideas, documentation fixes, and private
vulnerability reports consistently. The [project hub](https://chriscollins500.github.io/ccollins-civiscribe/guides/project-hub/)
explains how the public spaces fit together.

### Dependency update baseline

Follow the [tool selection and freshness policy](docs/dev/engineering_principles.md#tool-selection-and-freshness).
The lockfiles pin Python and frontend tooling. Nox uses the locked uv when the
project environment is present. `.node-version` sets the Node LTS release used
by the GitHub workflows. The release validation workflow pins the ComfyUI
checkout and the isolated CLI/MCP environment. The supply-chain session checks
the frontend lock for moderate or higher advisories.

The November 14 frontend migration introduced TypeScript 7 and Oxlint.
The [migration evidence](docs/frontend_lint_migration.md) documents the frozen
rule contract, negative cases, and unchanged generated JavaScript.

Development compatibility checks are deliberate:

- TypeScript and oxlint-tsgolint must use the same TypeScript release. The
  frontend contract test verifies this pairing and preserves all previously
  enabled lint checks, severities, and options.
- pytest 9.2 is paired with pytest-benchmark 5.3.1, which fixes access to the
  removed private `Node._nodeid` attribute. The old pytest cap is removed.
- The wheel checker uses upstream 0.7.0.dev1 at the reviewed immutable commit
  `dcc5e77bd066e59baa3c81dc3dd0582b46fb5e4c`, with wheel-filename 2.1.0.
  This is a development-only Git pin. Its provenance and all existing checks
  are guarded by the [wheel-checker regression contract](docs/wheel_checker_migration.md).
  Review source changes and rerun the complete gate before moving the pin.

Refresh uv with `python -m uv --system-certs lock --upgrade-package PACKAGE`
for a scoped update or `python -m uv --system-certs lock --upgrade` for a
deliberate full refresh. Update `package.json` for exact npm pins, then run
`npm install --package-lock-only` to refresh the frontend lock and `npm ci`
to install it. Use the full candidate profile below and recheck any upstream
compatibility constraints. Keep `NODE_USE_SYSTEM_CA=1` on Windows.

Additional primary sources checked 2026-11-14:
[pytest-benchmark compatibility fix](https://pytest-benchmark.readthedocs.io/en/latest/changelog.html),
[wheel-filename breaking changes](https://github.com/wheelodex/wheel-filename/blob/master/CHANGELOG.md).

On 2026-12-01, Oxlint 1.96.0 passed all 137 lint probes with both tsgolint
7.0.2009 and `tsrs` 7.1.0-beta.tsrs7. Eight alternating Windows runs per tool
and workload gave the Rust backend a 3.5% lower median for clean linting and
1.2% for the lint probes. The experiment used a 15% speed target to screen
for a material improvement. The project uses tsgolint with the matching
TypeScript 7.0.2 compiler. [Oxlint's Rust backend announcement](https://oxc.rs/blog/2026-11-17-faster-type-aware-linting-with-tsrs) and
[upstream tsrs releases](https://github.com/oxc-project/tsrs/releases).

Primary sources checked 2026-10-28:
[Pillow 13 changes](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html),
[certifi advisory](https://github.com/advisories/GHSA-6q48-6c7w-9gw2),
[TypeScript ESLint package requirements](https://registry.npmjs.org/typescript-eslint/8.72.1),
[pytest-benchmark 5.3.0](https://pypi.org/project/pytest-benchmark/5.3.0/).

Keep runtime changes local-first, deterministic, path-safe, and pixels-first.
Never add uploads, model installation, token persistence, filename-based
identity guessing, or metadata behavior that can prevent a writable image from
being saved.

## Registry release notes

When bumping `civiscribe/version.py`, mirror the release in the literal project version
in pyproject.toml for ComfyUI Manager, refresh uv.lock and update both npm manifests.

Every final package version must have one dated `## VERSION - YYYY-MM-DD`
section in `CHANGELOG.md`. The manual Registry publishing workflow extracts
that section and supplies it as the version's Updates text. Publication fails
before contacting the Registry when the matching section is missing, empty, or
duplicated. After publication, the workflow authoritatively synchronizes the
public node description from `pyproject.toml`, verifies that the published
version record exists, and confirms that the catalog points to the newest
active version.

## Release candidate checks

Routine development remains `python -m nox -s python frontend`. The heavier
candidate profile is explicit:

```powershell
python -m nox -s release
```

It adds packaging, real subprocess interruption at cache/image/sidecar publication
boundaries, advisory benchmarks and Python allocation measurements, and an
anonymous dependency audit. `dist/runtime-sbom.json` is the standard CycloneDX
report for the locked runtime dependencies on the build platform;
`dist/development-licenses.json` inventories the development environment too.
Security-audit tools are development-only, not node runtime dependencies.

For 2.0.17 only, the maintainer accepted [CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)
in Pillow 13.0.0 on December 28, 2026. No fixed package was available.
CiviScribe does not use ImageMath division or modulo. The release audit keeps
the finding in the SBOM and logs a warning. A different release, package
version, additional advisory or failed scan remains blocking.

`release-tests`, `bench`, and `supply-chain` can also be run separately. A killed
writer can leave a private temporary file; tests prove it does not replace an
existing image or prevent the next save. We deliberately do not sweep temporary
files that another process may still own. These are process-crash tests, not
claims about physical disk failure or power-loss durability.

For an explicit strict-runtime pass, run `python -m nox -s strict`. This repeats
the normal Python tests with warnings treated as errors, strict bytes handling,
UTF-8 mode, and three hash seeds/time-zone environments. It is intentionally
outside everyday checks. Time-zone behavior follows the host runtime; setting
`TZ` does not emulate POSIX time-zone switching on Windows.

The manual **Release candidate validation** workflow builds once, binds wheel,
sdist, private-test ZIP, Registry ZIP and supply-chain reports to the source
commit, then tests those artifacts on Windows, Linux and macOS. Linux also requires
ExifTool, PNGCheck, djpeg, webpinfo and dwebp. Another isolated CPU-only job loads
the exact ZIP into the pinned current ComfyUI checkout and runs Playwright/Axe.
Missing readers or a failed browser test block release; they are not silent skips.
Update the ComfyUI revision deliberately when adopting a newer Desktop baseline.

The **Publish to ComfyUI Registry** workflow runs only from `main`, depends on all
candidate checks, signs the manifest and its seven named assets using GitHub
artifact attestations, and verifies all eight before creating the GitHub release.
The source archive is also compared with the audited node files and wheel
package metadata before its checksum enters the manifest.
The Registry job independently verifies the ZIP against the same source commit,
publication workflow, main ref and hosted-runner policy before uploading it.
See [download verification](SECURITY.md#verify-a-release-download).
The Registry adapter uses the pinned official CLI's
request schema but uploads the already-audited ZIP, avoiding the CLI's automatic
repack. Description synchronization and paginated readback still follow upload.
Published versions and assets are never overwritten; use a new version after a
failed or incorrect release. Do not rerun version creation merely to retry a
failed listing check; run the listing verifier separately.

Before the first release with this workflow, configure the GitHub `release`
environment with a required reviewer, restrict it to `main`, and place the
`REGISTRY_ACCESS_TOKEN` secret there. The workflow fails closed if no required
reviewer is configured. Repository settings and credentials are separate from
source changes; local tests cannot prove that hosted approval or attestation ran.

For uncommitted local validation, `tools.release_bundle prepare --working-tree`
and `tools.test_comfy_artifact --working-tree` explicitly mark/accept a local
candidate. Publication rejects these bundles. Normal bundle preparation requires
the requested commit to match HEAD and a clean working tree.

To exercise an existing clean ComfyUI checkout without touching Desktop, use
`python -m tools.test_comfy_artifact --help`. It creates its own temporary base
directory, loads only the staged CiviScribe package, uses CPU and a free loopback
port, and stops only its own process. Never point browser UAT at a working session.

The API/MCP gate additionally requires `--mcp-python` pointing to an existing
environment with the official Comfy MCP and CLI. Use the versions pinned in
the [release validation workflow](.github/workflows/release-validation.yml).
The gate exercises real
stdio negotiation, native node discovery, workflow validation and submission,
JSON save reports, and output URLs. Neither tool is a node runtime dependency.
For `nox -s e2e`, also supply an absolute `CIVISCRIBE_E2E_MCP_PYTHON` path with the isolated
server URL. See [the API/MCP reference](docs/api_and_mcp.md).

Sources checked 2026-09-12: [Comfy publishing](https://docs.comfy.org/registry/publishing),
[GitHub attestations](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations),
[pip-audit](https://github.com/pypa/pip-audit).
