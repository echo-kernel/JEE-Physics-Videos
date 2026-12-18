# Magnesium Shots 01–02: Research Findings and Build Decisions

Date: 2026-12-18
Status: research-led rebuild committed to the feature branch; still preview pending human review.

## Verified experiment reference

The NCERT Class X Science Laboratory Manual describes a 2–3 cm magnesium ribbon, cleaned with sandpaper, held with tongs, burned in air using a burner, and the white powder collected on a watch glass. The establishing setup for this project should therefore use tongs, burner and watch glass, not an invented beaker-centred arrangement.

Source: https://www.ncert.nic.in/pdf/publication/sciencelaboratorymanuals/classX/science/jelm102.pdf#page=4

## Measured ribbon dimensions

Commercial specifications establish a realistic scale:
- Thermo Fisher: approximately 3.0 mm wide × 0.15 mm thick.
- Merck/Sigma-Aldrich: approximately 3 mm × 0.2 mm.
- Jeulin educational supply: 3 mm wide × 0.2 mm thick.

The previous builder used width=0.095 m (95 mm), roughly 24–32 times wider than these real products. The revised builder uses 3.0 mm width, 0.15 mm thickness, and a 25 mm demonstration sample.

Sources:
- https://www.thermofisher.com/order/catalog/product/de/en/012811.14
- https://www.merckmillipore.com/GW/en/product/aldrich/13103
- https://jeulin.com/jeulin_en/103013.html

## Rendering decisions

The previous scene used EEVEE in Blender 4.0.2. EEVEE is designed for interactive rendering and has limitations in ray-traced refraction/reflection. The revised still preview uses Cycles on CPU, with denoising and limited samples, to test physically based glass and metal response. This is a preview-quality tradeoff, not a claim of final render quality.

Sources:
- https://docs.blender.org/manual/en/latest/render/eevee/limitations/limitations.html
- https://docs.blender.org/manual/en/5.3/render/cycles/optimizations/reducing_noise.html
- https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html

## Production workflow decisions

Blender Studio's published workflow emphasizes reference material, production-ready asset models, shading/look-development, shot-specific lighting, editorial/previz, publish/review, and approval before final rendering. The project now follows a smaller version of that sequence: research -> measured asset build -> Cycles still previews -> automated image-integrity guardrails -> manual visual review.

Sources:
- https://studio.blender.org/tools/pipeline-overview/asset-creation/modeling
- https://studio.blender.org/tools/pipeline-overview/asset-creation/shading
- https://studio.blender.org/tools/pipeline-overview/shot-production/lighting
- https://studio.blender.org/tools/pipeline/workflow

## Changes made after research

1. Replaced the oversized 95 mm ribbon with a 25 mm × 3.0 mm × 0.15 mm metric model.
2. Replaced the floating beaker with a shallow, hollow watch glass based on the NCERT apparatus.
3. Replaced the generic forceps arrangement with scissor-style laboratory tongs.
4. Added an unlit Bunsen burner as experiment context; no combustion or flame effects.
5. Switched preview rendering from EEVEE to Cycles CPU.
6. Added image integrity checks for dimensions, low contrast, near-white clipping and crushed blacks.
7. Kept the existing pilot unchanged. Only two stills and a native .blend scene are produced by this workflow.

## Important limits

Automated image checks do not establish realism. The generated images still require human inspection at full resolution. No shot is approved until that review. No full video, combustion simulation, narration, or upload is included in this change.\n\n## First Cycles preview diagnostic\n\nThe first Cycles output exposed excessive highlight clipping (77.67% near-white pixels in Shot 01) and incorrect macro focus caused by using the ribbon object's origin rather than a measured focus distance. Light energy has been reduced substantially and camera focus distance is now calculated from the intended target. The next still review will determine whether these corrections are sufficient.
