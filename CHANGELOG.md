# Changelog

All notable CiviScribe changes are documented here.

## 2.0.17 - 2026-12-28

- Fixed installed version detection in ComfyUI Manager for Registry installs.
- Prevented PNG, JPEG and WebP saves with the same prefix from competing for
  one JSON sidecar, including simultaneous saves and custom counters.
- Kept longer prefixes from advancing unrelated counters and reported the
  fallback location when a filename template is rejected.
- Rejected time intervals accidentally accepted as numeric image samples.
- Refreshed runtime, development and release dependencies.

## 2.0.16 - 2026-12-07

- Refreshed the locked Python and frontend dependencies, including uv,
  Hypothesis, Prettier, Oxlint, and the release license-audit tooling.
- Updated the CI Node setup and the release tests for ComfyUI 0.47.0,
  including the official MCP integration.
- Refreshed the reviewed wheel-checker source pin and verified its archive
  checks with wheel-filename 2.1.0.

## 2.0.15 - 2026-12-01

- Fall back to the configured ComfyUI output folder when a staging file cannot
  be created in the requested destination. The sidecar records that fallback.
- Keep a committed image or sidecar available in the save result if its
  temporary filename cannot be removed.
- Expanded Windows interruption testing and refreshed the development and
  release checks for the current ComfyUI, CLI, and MCP versions.

## 2.0.14 - 2026-11-30

- Updated the locked HTTPX version to 0.29.0 for optional Civitai lookups.
- Refreshed the tools that check CiviScribe's Python code, frontend code, and
  website accessibility. Updates include Hypothesis, uv, PyYAML typing stubs,
  Oxlint and its type-aware companion, and Axe.

## 2.0.13 - 2026-11-28

- Find the complete user guide on the CiviScribe website. Search the guides and
  try interactive examples for filenames, workflow branches, image formats, and
  metadata. The site supports mobile screens, keyboards, and light and dark themes.
- Follow the same guides from the website, GitHub wiki, or package listing. GitHub
  checks the pages for accessibility, synchronizes the wiki, and verifies the
  signed website deployment.
- Updated the locked versions of NumPy, certifi, Hypothesis, PyYAML, Ruff, uv,
  and Oxlint. The updated GitHub Dependency Review action, package validation,
  browser checks, and CodeQL run before changes merge to the main branch.
- Documented the project's engineering principles, including experimental
  research, reproducible evaluations, and evidence for improvement claims.

## 2.0.12 - 2026-11-16

- Refactored development-tool path validation so CodeQL recognizes the existing
  containment boundary before file operations. Preserved external directory
  selection, link and junction rejection, sanitized errors, and exclusive
  staging. Added real filesystem regressions and unsafe analyzer controls.
  Resolved all ten reported CodeQL path-injection alerts while retaining the
  extended queries and local-input analysis, without dismissing alerts.
  The save node's image, metadata, and lookup behavior is unchanged.
- Added the public roadmap and GitHub project guide, and refreshed release
  verification examples.

## 2.0.11 - 2026-11-15

- Added native ComfyUI API discovery, OpenAPI documentation, and bounded
  read-only metadata preflight for active save branches. Added versioned JSON
  save reports in native history and official Comfy MCP job text outputs,
  preserving previews and the existing save path. Added an isolated real-MCP
  end-to-end gate and API/agent examples without new runtime dependencies.
- Pinned the reviewed upstream wheel checker with wheel-filename 2.1.0.
  Added valid and malformed wheel regressions covering all 14 checker rules,
  archive structure, and the installed checker's exact source commit.
- Refreshed Python dependencies, including the compatible pytest 9.2 and
  pytest-benchmark 5.3.1 pair. Updated the CI Node security patch and Comfy CLI
  publishing pin. Removed the old pytest and TypeScript update exclusions.
- Switched frontend development checks to TypeScript 7 and type-aware Oxlint.
  Added regression cases for every retained lint check and strict compiler
  settings. Generated runtime JavaScript is unchanged.
- Hardened development-tool URL construction, streamed response limits,
  resolved-path containment, Windows junction handling, and package staging.
  The save node's image and metadata behavior is unchanged.

## 2.0.10 - 2026-11-14

- Civitai file matching now checks the hash algorithm, known full digests,
  exact file, and requested version before crediting a resource. Conflicting
  file evidence stays unresolved. Local identity mappings use the same file
  and digest checks.
- Date patterns such as `%date:YYYY.MM.DD%` work in the browser and direct
  workflows. Ordinary filename patterns skip searching the graph. Widget
  references share a single search through nested workflows.
- Release validation compares the source archive with the tested node and
  wheel, then passes an explicit list of tested files to GitHub.
  Publication verifies their GitHub/Sigstore signatures and checks the
  Registry ZIP again before upload.
- Refreshed frontend development dependencies, including the fix for the
  minimatch advisory, and added a frontend dependency audit to the release
  checks. Updated the ComfyUI browser test baseline to 0.44.2.
- Added a complete GitHub wiki with installation, every node control,
  filename and counter recipes, workflow wiring examples, final prompt
  overrides, resource identities, hashing, metadata, privacy, troubleshooting,
  and release verification. Wiki source is versioned in `docs/wiki`.

## 2.0.9 - 2026-10-28

- Added `%model_noext%` for filenames and subfolders without the model file
  extension. `%model%` and the model filenames recorded in metadata are unchanged.
- Added an optional `%counter%` or `%counter:N%` filename token for counter
  position and minimum digit width (1-9). Patterns without the token retain
  the existing naming format, and saves still never overwrite existing images.
- Updated the development API contract auditor for Civitai's `SHA256_12` and
  `SSHS_12` response fields, with format and SHA-256 prefix checks. Runtime
  lookups, hash precedence, and saved metadata remain unchanged.
- Updated Pillow and the certificate bundle to include current security fixes,
  and refreshed NumPy and system trust-store integration.
- Refreshed locked Python and frontend development dependencies, including
  TypeScript 6, and updated the pinned CI and Registry publishing tools.
- Updated the isolated ComfyUI validation baseline to 0.43.0 and documented
  the TypeScript and pytest compatibility constraints enforced by the lockfiles.

## 2.0.8 - 2026-09-15

- Fixed metadata detection in workflows with multiple CiviScribe save nodes by
  requesting the executing node's unique ID from ComfyUI. Each save now resolves
  its own upstream prompts, resources, and generation settings instead of
  reporting `save_node_ambiguous`.

## 2.0.7 - 2026-09-12

- Fixed workflow scanning so nested literal data cannot pull disconnected models
  into resource metadata; current V3 dynamic inputs use their flattened socket
  names, including Sage's model picker.
- Removed image-runtime imports from Registry TLS setup and verified clean
  publishing-helper imports before immutable version creation.
- Added bounded Registry version pagination, with duplicate and inconsistent
  pages rejected rather than selecting the wrong latest version.
- Refreshed synthetic JPEG/WebP goldens with required EXIF fields and assertions.
- Added unitless JPEG resolution tags for independent EXIF readers, without
  claiming a physical print size or changing image pixels.
- Corrected the independent conformance helper for disabled workflow embedding;
  an absent graph no longer produces a misleading empty PNG prompt carrier.
- Added main-only, approval-gated publishing of checksum-verified, once-built
  artifacts, plus an exact-package Windows/Linux/macOS matrix, isolated V3
  browser/Axe checks, mandatory independent image readers, supply-chain reports,
  and opt-in process-interruption and performance checks.
- Added authoritative post-publish Comfy Registry description synchronization,
  verified system-certificate fallback, and bounded public readback so stale
  catalog descriptions or active-version pointers are detected instead of
  silently surviving a successful version publication.

## 2.0.6 - 2026-08-20

- Added first-class handling for Civitai's observed `VisionLanguage`, `CLIP`,
  and `AestheticGradient` AIR resource types so compatible text encoders and
  style resources can resolve and reach parser-facing metadata.
- Added conservative explicit-AIR support for `CLIPVision` resources and the
  current `ComfyWorkflows` enum without inventing identities from model types
  that Civitai still reports with an `unknown` AIR type.

## 2.0.5 - 2026-08-19

- Added final-prompt guidance and diagnostics for LLM-enhanced, wildcard, and
  dynamically built prompt paths. A connected final prompt override now clears
  the corresponding unresolved scanner warning while remaining metadata-only.
- Added a focused guide for wiring the final active prompt from Krea 2, Ernie,
  and similar runtime enhancement or subgraph patterns.
- Added deterministic Comfy Registry update-note publication from each
  version's matching `CHANGELOG.md` section, with validation for missing,
  empty, or duplicate release sections.
- Replaced the terse Comfy Registry summary with a plain-language description
  of CiviScribe's Civitai-ready formats, captured generation details, active
  resource filtering, and reloadable PNG workflows.

## 2.0.4 - 2026-08-18

- Added purpose-built square icon and 21:9 banner artwork for the Comfy
  Registry listing. This release changes branding and package metadata only;
  image saving and metadata behavior are unchanged.

## 2.0.3 - 2026-08-17

- Added an explicit current rgthree `Seed (rgthree)` scalar contract so a
  fixed or frontend-resolved seed consistently reaches `%seed%`, A1111/EXIF,
  Civitai metadata, and sidecars. Unresolved `-1`, `-2`, and `-3` rgthree
  execution sentinels remain unknown instead of being published as real seeds.

## 2.0.2 - 2026-08-16

- Removed Comfy Registry scanner false positives without changing image-save,
  metadata, lookup, cache, or frontend behavior.
- Replaced optional dynamic imports with ordinary guarded imports and replaced
  the preview wrapper's method binding with an explicitly received call.
- Moved CiviScribe-owned compiled frontend modules from `web/dist` to
  `web/runtime` so the Registry provenance scanner does not classify them as
  unknown vendored dependencies.
- Added release-gate coverage for the exact Registry scanner patterns that
  incorrectly flagged 2.0.0.

## 2.0.1 - 2026-08-16

- Added bounded, source-contract-compatible resource extraction for active ND
  Super LoRA Loader bundles, including enable state and separate model/CLIP
  strengths.
- Fixed the workflow-embedding toggle so disabling it omits both the ComfyUI
  API prompt graph and UI workflow graph from image metadata and sidecars.
- Updated GitHub validation to Node.js 24.19 and current Node 24 action
  runtimes, and replaced the stale publishing wrapper with the same Registry
  operation through pinned `comfy-cli` 1.16.0.

## 2.0.0 - 2026-08-16

- Rebuilt the public README as a friendly product introduction with clear
  installation, one-minute usage, format, privacy, and troubleshooting guides.
- Fixed release packaging from clean checkouts by tracking the compiled
  ComfyUI V3 frontend while continuing to ignore root build artifacts.
- Made native cache-lock tests cover both Windows and POSIX adapters on every
  CI operating system while retaining the 100 percent coverage gate.
- Updated the pinned GitHub checkout action to its current Node.js 24 release.
- Rebuilt the unreleased prototype as one current ComfyUI V3 image-save node.
- Added PNG, JPEG, and WebP writers with shared A1111 and Civitai projections.
- Added active workflow scanning, prompt extraction, resource detection, and
  deterministic primary model and VAE selection.
- Added AIR parsing, approved-root hashing, bounded local caches, explicit
  identity overrides, and optional privacy-safe Civitai lookup.
- Added pixels-first fallbacks, deterministic sidecars, native progressive UI,
  localization, release auditing, and full Python line and branch coverage.
- Promoted CiviScribe V2 to the repository root. The complete 0.22.11
  prototype is preserved on `codex/archive-prototype-0.22.11`.
