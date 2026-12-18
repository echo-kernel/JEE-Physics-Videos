# Class 10 3D Science — pilot

This isolated branch adds a Class 10 Science 3D-animation pilot without changing the existing JEE course on `main`.

## First scene
**Chapter 1 — Chemical Reactions and Equations**  
Pilot animation: magnesium reacts with oxygen to form magnesium oxide.

Balanced equation: `2Mg + O₂ → 2MgO`

The scene is a visual teaching model of atom conservation and rearrangement. The product is shown as two MgO formula units for clarity; real magnesium oxide is an ionic crystal lattice, not isolated MgO molecules.

## Render
1. Open the repository's **Actions** tab.
2. Select **Render Class 10 3D pilot**.
3. Choose **Run workflow**.
4. Download the `class10-3d-pilot` artifact when the job finishes.

The workflow is manual-only. It does not upload anything to YouTube or publish automatically.

## Current limitations
- The first render is a short visual proof-of-pipeline, not a complete chapter lesson.
- GitHub-hosted CPU rendering has runtime and storage limits.
- Blender Bridge is not currently connected to a receiving desktop in this chat; this pilot therefore uses a reproducible Blender Python scene script and GitHub Actions.

## Quality process
Review the rendered clip for scientific correctness, readability, composition and motion before extending the pipeline to a full lesson. Do not label a scene final until it has been visually inspected.
