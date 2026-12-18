# Blender Agent Skills integration

This project pins the upstream [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) repository as a Git submodule at `vendor/blender-skills`.

- Upstream: https://github.com/EL4CTEO/blender-skills
- Pinned release: v2.1.1
- Pinned commit: `164b01d081a3a45920402b527c0dddb4b02a3b14`
- Licence: MIT. The upstream `LICENSE` is preserved inside the submodule. Keep it with any redistributed copy or derivative.
- Scope: agent instructions and Blender automation/QA tools. This does not install Blender, provide a GPU, or guarantee photorealistic output.

## Initialize the submodule

```bash
git submodule update --init --recursive
```

## Install project skills for Codex

From the repository root, after initializing the submodule:

```bash
node vendor/blender-skills/cli/blender-skills.js --project . --agent codex
```

This installs the upstream skills into `.agents/skills`. The upstream package supports Blender 5.2 LTS and 5.3; check its own installation guide and skill instructions before using a tool. Restart the coding-agent session after installation so it can discover the skills.

## Recommended workflow for this project

1. Start with `.agents/skills/blender-core/SKILL.md`.
2. Plan each lesson as a storyboard with separately reviewable shots.
3. Use relevant modelling, PBR materials, lighting, animation, simulation and compositing skills only where the shot needs them.
4. Use `blender-asset-qa`, camera-framing and rendering checks before approving a preview.
5. Inspect actual rendered frames and the assembled video. A passing script or render job is not proof of visual quality.

## Updating the pinned upstream version

Review the upstream changelog and licence, then update the submodule pointer to a reviewed commit. Do not silently track `main`; pin a release commit so builds remain reproducible.

## Attribution

Blender Agent Skills is maintained by EL4CTEO and is included as an upstream submodule, not represented as our original work. Preserve the upstream MIT copyright and permission notice in `vendor/blender-skills/LICENSE`.
