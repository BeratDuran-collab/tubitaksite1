# Zeta 3D Heart Model — provenance

The Zeta heart viewer currently loads the model from this public GLB URL:

`https://cdn.mint.gg/owned-artifacts/8d176044750daa7a9674dc01a416e8e50bc4294d2c99ee1c87c2587ec9d1dae9`

Source page: https://mint.gg/free-3d-models/anatomical-human-heart

License stated by the source: **CC0 1.0 Universal** (public domain dedication).

Source-published asset facts: GLB 2.0; approximately 18,534 triangles; one mesh; one material; three embedded textures. The published model page describes the atria/ventricles, aortic arch and branches, major veins, and surface coronary vessels. The page also states that this downloadable variant is static and has no motion clips or morph targets.

Important limitation: this is a presentation/educational asset, not a medically validated or surgical-planning model. The project applies a restrained whole-viewer visual pulse when a fresh BPM value exists; it does not deform the myocardium or simulate cardiac mechanics. The model is fetched at runtime, so the browser needs internet access to the CDN. If the URL is changed, update the viewer `src` in `zeta_component/index.html` and this provenance note.
