# Magnesium combustion — shot-based production brief

Status: design and scene-architecture milestone only. No full video render is authorised by this brief.

## Scientific target

Demonstrate the Class 10 reaction:

\[
2\,\mathrm{Mg}(s) + \mathrm{O_2}(g) \rightarrow 2\,\mathrm{MgO}(s)
\]

Magnesium is a silvery metal ribbon. When heated strongly in air/oxygen it burns with an intense bright white light and forms a white magnesium oxide solid/powder. Do not portray the final product as a cloud of isolated MgO molecules: MgO is an ionic solid. Any atom-level explanation must be a separate, clearly labelled schematic, not mixed into the photorealistic experiment shot.

## Production rule

Build a sequence of deliberate shots, not one camera view with dozens of primitives animated at once. Each shot must have:
- a single teaching purpose;
- a composition and camera move specified before modelling;
- named asset dependencies;
- a defined lighting setup;
- an approved preview frame before expensive rendering;
- a QA record for framing, clipping, exposure, geometry, materials and scientific correctness.

## Shot list

| Shot | Purpose | Visual treatment | Required review |
|---|---|---|---|
| 01 — Establishing macro | Identify magnesium ribbon and lab context | Close, controlled laboratory tabletop; real ribbon proportions and brushed metal response; shallow but readable depth of field | Ribbon shape, scale, reflections, uncluttered frame |
| 02 — Surface detail | Show the metal before reaction | Macro tracking shot along the ribbon; subtle machining/surface imperfections; no labels floating in 3D space | Focus plane, texture scale, highlight clipping |
| 03 — Ignition | Show the start of combustion | White-hot region grows along the ribbon; volumetric light and physically motivated sparks; avoid stacked ellipsoid flame blobs | Flame brightness, motion continuity, no orange campfire look |
| 04 — Product formation | Explain what forms | Transition to a separate product view: fine white MgO residue on a heat-darkened support, with a restrained labelled cutaway if needed | Product is a solid/powder, not molecular smoke |
| 05 — Equation close | Lock in the learning | Clean graphic plate with balanced equation and state symbols | Exact equation, legible typography, adequate hold time |

## Asset plan

1. Magnesium ribbon: a thin, flat, slightly curled strip with bevelled edges and a procedural brushed-metal material. Geometry must be continuous and dimensionally plausible; do not substitute a thick rod.
2. Ceramic/metal experiment support: restrained real-world material response, bevels at believable scale, subtle heat marks only where justified.
3. Combustion: use a layered volumetric/emission treatment or a tested flame simulation. A small number of hero sparks may be individually art-directed; avoid a cloud of identical glowing balls.
4. Magnesium oxide: use a fine-grain particle/deposit system with varied size and orientation, grounded on the support. Do not model it as large white spheres or as a gas.
5. Lab environment: minimal background, controlled reflections, no decorative clutter.
6. Graphics: 2D camera-space titles/composition elements, kept separate from physical scene geometry.

## Technical pipeline

- Keep scene construction modular: assets, materials, lighting rigs, shot cameras, animation, graphics and render configuration must be separate modules.
- Use Blender skills/tooling for environment checks, asset QA, shot review and render batching. Toolkit availability is not proof of final image quality.
- Render low-cost playblasts / still previews only after explicit approval for that preview run. Do not render a full chapter video without a separate explicit go-ahead.
- Save native .blend files and deterministic build scripts. Record Blender version, render engine, frame range, resolution, sample count and output settings in the build report.
- Prefer actual reference photography for scientific proportions and material response; document provenance and licence for every external asset/texture.

## Acceptance gates

A shot is not accepted merely because Blender exits successfully.

1. **Scientific gate:** reaction, materials and product depiction are correct.
2. **Geometry gate:** no obvious primitive stand-ins, intersections, floating particles or implausible proportions.
3. **Lookdev gate:** metal, ceramic, flame and powder are visually distinct under controlled lighting; highlights are not blown out into featureless white.
4. **Camera gate:** subject remains readable; focus and motion serve the teaching point.
5. **Temporal gate:** motion is continuous; no popping, sudden scaling, or particles appearing/disappearing without cause.
6. **Delivery gate:** preview frames are inspected at full resolution before any final render.

## Current known baseline

The existing `class10-3d/blender/01_magnesium_oxidation.py` is a procedural pilot. It contains a ribbon mesh, many sphere-based flame/spark/oxide elements, oxygen-pair props, a camera move and compositor glow. It is useful as a prototype, but it does not yet meet the asset, simulation, material or shot-review gates above. Keep it intact as a baseline until a replacement is validated.

## Immediate next implementation task

Create a new modular scene builder for Shot 01 and Shot 02 first. Validate the magnesium ribbon asset and material with a still preview, then proceed to the combustion shot. Do not begin all five shots in one monolithic script.
