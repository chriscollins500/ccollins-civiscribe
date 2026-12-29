# CiviScribe

[Website and playground](https://chriscollins500.github.io/ccollins-civiscribe/)
· [Project hub](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Project-hub)
· [Roadmap](https://github.com/chriscollins500/ccollins-civiscribe/blob/main/ROADMAP.md)
· [Get help](https://github.com/chriscollins500/ccollins-civiscribe/blob/main/SUPPORT.md)

CiviScribe saves your ComfyUI images with the prompts, settings, and model
resources used to make them. Choose PNG, JPEG, or WebP, save the image, and
upload it to Civitai when you are ready.

This guide covers CiviScribe **2.0.17**. Start with the quick start, then use
the task guides when you need more control.

## Start here

| I want to… | Open this guide |
| --- | --- |
| Install or update CiviScribe | [Installation and updates](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Installation-and-updates) |
| Save my first image | [Quick start](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Quick-start) |
| Understand a control on the node | [Settings reference](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Settings-reference) |
| Pick PNG, JPEG, or WebP | [Image formats](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Image-formats) |
| Organize filenames and folders | [Filenames and folders](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Filenames-and-folders) |
| Move the counter or change its digits | [Counter examples](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Counter-examples) |
| Capture an LLM or wildcard prompt | [Prompts and overrides](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Prompts-and-overrides) |
| Understand missing model credits | [Models and resource identities](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Models-and-resource-identities) |
| Enable lookup or choose a hashing mode | [Civitai lookup and hashing](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Civitai-lookup-and-hashing) |
| Assign verified model identities myself | [Manual resource identities](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Manual-resource-identities) |
| Connect multiple branches or save formats | [Workflow examples](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Workflow-examples) |
| Automate saves or connect an AI agent | [API and MCP](https://github.com/chriscollins500/ccollins-civiscribe/wiki/API-and-MCP) |
| Inspect metadata or a JSON sidecar | [Metadata and sidecars](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Metadata-and-sidecars) |
| Understand what gets shared | [Privacy and saving safety](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Privacy-and-saving-safety) |
| Fix a problem | [Troubleshooting](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Troubleshooting) |
| Check a release download | [Verify a release](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Verify-a-release) |
| Test or contribute to the project | [Development and feedback](https://github.com/chriscollins500/ccollins-civiscribe/wiki/Development-and-feedback) |

## What it records

CiviScribe follows the active connections leading to each save node. When
the workflow supplies enough information, it records positive and negative
prompts, seed, steps, sampler, scheduler, guidance, denoise, final image size,
the primary model, LoRAs and their strengths, and supporting model resources.

Resource identities can include hashes, AIR identifiers, and Civitai model
and version IDs. PNG can also carry the ComfyUI workflow for later reloading.
Optional JSON sidecars explain the saved image and any unresolved details.

For a first save, connect your final `IMAGE`, keep PNG and the default metadata
settings, and press **Run**. Civitai lookup starts disabled, so ordinary saving
works offline.

## What changed in 2.0.17

Manager can read the installed Registry version. With JSON sidecars enabled,
saving the same prefix as PNG, JPEG and WebP now gives each image its own
number and matching JSON. A rejected filename template also reports when
the image was saved in the default output folder.

## What changed in 2.0.16

This maintenance release refreshes the libraries and tools used to build and
test CiviScribe. Package checks now exercise the save node and its MCP
integration on ComfyUI 0.47.0.

## What changed in 2.0.15

If CiviScribe cannot create a temporary file in your chosen subfolder, it
tries the configured ComfyUI output folder. The sidecar records where the
image was saved and why CiviScribe switched folders. The save result also
reports images and sidecars that were written successfully when their temporary
filenames could not be removed.

## What changed in 2.0.14

This maintenance release updates the HTTP client used for optional Civitai
lookups and the tools that test the save node and website accessibility.

## What changed in 2.0.13

The CiviScribe website brings the guides and a hands-on playground together.
Try a filename pattern, explore which branch supplies metadata, or compare
image formats before changing a workflow. This release also refreshes
dependencies and expands the checks that run before changes merge.
[Website and playground](https://chriscollins500.github.io/ccollins-civiscribe/)

## What changed in 2.0.12

This maintenance release resolves the development tools' path-validation
security findings while keeping all checks enabled. Image saving, metadata,
and the node's controls work the same way as before.

## What changed in 2.0.11

Applications and AI agents can use native API discovery, read-only metadata
preflight, and JSON save reports through ComfyUI and the official local MCP.
The reports describe the files actually saved, including sidecar and metadata
status. Development dependencies and quality checks have also been refreshed.
[API and MCP guide](https://github.com/chriscollins500/ccollins-civiscribe/wiki/API-and-MCP)

## Earlier changes in 2.0.10

Model matching now checks the hash algorithm, full digest conflicts, exact
file, and requested version together. Large workflows avoid unnecessary
searches for ordinary filename patterns. Date tokens work consistently in
the browser and backend. Releases verify signed artifacts before publication.
This wiki adds practical guides for the complete node.

Full version history is in the changelog.
[Changelog](https://github.com/chriscollins500/ccollins-civiscribe/blob/main/CHANGELOG.md)
