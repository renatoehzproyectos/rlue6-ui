# Rocket League UE6 UI — component-based recreation

This is a responsive, static web project for GitHub + Vercel. It does **not** use complete screenshots or full-frame reference images as screen backgrounds. The four views are composed from HTML elements, CSS geometry, SVG assets and individually extracted transparent item/icon PNGs.

## Screens
- Main menu: independent menu rows, orange focus shape, profile/social indicators and a CSS-built stadium/car scene.
- Playlist selector: three independent cards with CSS-built artwork, borders, typography and focus state.
- Garage: independently rendered vehicle placeholder, paint swatches, category tabs, item grid, equipped/new indicators and item information panel.
- Gameplay HUD: independently positioned action prompts, boost ring/infinity icon and ball-cam indicator over a CSS-built arena scene.

## Deploy
Unzip into the root of your GitHub repository, commit and push. Import the repository into Vercel:
- Framework: Other
- Build command: `npm run build`
- Output directory: `dist`
- Install command: `npm install`

No dependencies, API keys or environment variables required.

## Fidelity and provenance
The layout uses the 1920x1080 coordinates and descriptions in `source-library/specifications/` and the component catalogue. These measurements are marked estimated by the source, often with ±15–30 px uncertainty. The CSS-built car/stadium and playlist artwork are approximations because the source ZIP contains no clean original 3D scene/car renders for those elements. SVGs and extracted item/icon assets are reused as individual UI elements. There are no complete screenshot backgrounds in this project.
