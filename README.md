# Rocket League UI Recreation — Asset-First Vercel Build

This build has been rebuilt around the original supplied `rocket-league-ue6-ui-final.zip` asset/specification archive and the four supplied WEBP reference images.

## Deploy
1. Extract this ZIP.
2. Import the extracted folder into GitHub or Vercel.
3. Framework preset: **Other**.
4. Build command: leave empty.
5. Output directory: `.`.
6. Deploy.

This is a static HTML/CSS/JavaScript project; no build step or server is required.

## Actual library integration
- The three selector cards use the supplied high-resolution reference images.
- The loading intro uses the supplied Rocket League loading-screen image.
- The main menu uses the rectified main-menu source screenshot, the reconstructed menu-highlight SVG, and live interactive menu controls.
- The Garage uses the actual rectified Garage/car showroom reference crop.
- Garage inventory tiles use the source inventory PNGs.
- Garage category tabs and paint swatches use the supplied SVG artwork.
- Topbar icons use the supplied UI SVG assets.
- Free Play HUD uses the supplied HUD SVG and keyed PNG artwork.
- The in-app **BIBLIOTECA DE ASSETS** browser displays the 155 entries in `assets-library/research/asset_catalog_full.json` with search and preview.
- All source archive files are preserved under `source-library/`; the complete extracted assets, component specs, screen specs, research records, animations, and references are available under `assets-library/`.

## Source and accuracy notes
The source archive's own catalog marks many extracted/keyed assets as reconstructed or not verified against the game. The screen measurements are estimated from rectified reference footage. These are preserved as supplied; this project does not misrepresent reconstructed assets as official Unreal Engine 6 source assets.

## Interactions
- Keyboard navigation in the main menu and selector.
- Selector cards launch Unranked 2v2 placeholder, Free Play prototype, or custom-match dialog.
- Garage category selection, item selection, paint swatches, preset creation, item actions, and asset-library browser.
- Settings, profile, notifications, group/search dialogs.
- Free Play mini prototype with keyboard and touch controls.

## Limits
This is an independent browser recreation/prototype, not the official Rocket League client or a port of Unreal Engine 6. Online matchmaking, Epic account services, real inventory entitlements, and full 3D vehicle physics are not included.
