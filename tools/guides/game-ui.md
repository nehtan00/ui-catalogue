# Game menus, HUDs and inventories

The catalogue has few games as such, so search for the interaction or visual pattern rather than "game":

- HUD / status: `"hud"`, `"fui"`, `"sci-fi terminal"`, `"radar"`, tags `Techy`, `Monospace`, `Glow effect`
- Inventory / crafting / build menus: `"grid of cards"`, `"inventory"`, `"asset inspector"`, `"picker"`, section `UI Elements` category `Cards` or `Widgets`
- Progress / rewards: `"streak"`, `"achievement badge"`, `"progress"`, `"level up"`, tag `Playful`
- Map / world screens: `"map"`, `"isometric"`, `"3D"`, tags `Interactive 3D`, `WebGL`
- Real shipping references: `--kind screens --app "Apple Games"`. App screen sets only cover each app's first 20 screens (mostly onboarding and home), so in-game patterns like streaks and rewards come mainly from the designs, not app screens.

## Adapting to the game's art style

References give structure and interaction; the game's own art direction wins on look. For an ink/Moebius-style game, keep the reference's layout and information hierarchy but render panels as hand-drawn ink frames, limit the palette to the game's inks, and use paper textures in place of glass/blur effects.

## HUD rules of thumb

- Keep the center of the screen clear; anchor HUD clusters to corners and the bottom edge, inside the safe area.
- One glanceable number per cluster (fuel, credits, hull); details on tap.
- Menus that pause play can be dense; overlays during play should be minimal and translucent.
- Animate state changes (gain/loss) briefly so the player notices them without reading.
