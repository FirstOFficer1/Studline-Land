---
cursor:
  subagentId: "bc-72b2a3c9-c6dd-5fef-846d-244b9a385fe6"
---

# Studline dual versions

Two complete site trees are kept recoverable. Neither is force-pushed away.

## Branches & tags

| Ref | What it is |
| --- | --- |
| `version/canvas-1440` | 1440px absolute canvas landing (Figma export lineage) + public-app fixes |
| `version/responsive-main` | Responsive rebuild that was on `main` / GitHub Pages before the swap |
| `backup/canvas-public-app-2026-12-07` | Tag pin of canvas tree before dual-version work |
| `backup/pages-responsive-2026-12-07` | Tag pin of Pages/responsive tree at swap time |

## Hosting after swap

| Host | Serves | Git ref |
| --- | --- | --- |
| GitHub Pages (`https://firstofficer1.github.io/Studline-Land/`) | Canvas 1440 version | `main` (source: `/` from `main`) |
| Cursor public app (`https://studline.apps.grok.bot`) | Responsive version | published from `version/responsive-main` |

## Restore

- Restore canvas to Pages: merge/reset `main` to `version/canvas-1440` or tag `backup/canvas-public-app-2026-12-07` (no force-push of unique history required if you merge).
- Restore responsive to Pages: merge `version/responsive-main` (or tag `backup/pages-responsive-2026-12-07`) into `main`.
- Re-publish the Cursor app from the branch you want on apps.grok.bot.

## Fonts on the canvas / public-app lineage

Main’s responsive update has no local `@font-face` files. Canvas inherits **only** main’s font loading + stacks:

- Google Fonts: Caveat / Onest / Oswald (same link as main)
- Stacks: display `Bebas Neue Pro, Oswald`; body `Actay, Onest, system-ui`; hand `Andy, Caveat`
