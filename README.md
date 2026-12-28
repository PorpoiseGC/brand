<picture>
  <source media="(prefers-color-scheme: dark)" srcset="org/banner-dark.png">
  <img src="org/banner-light.png" width="100%" alt="Porpoise. Homebrew with a porpoise.">
</picture>

# The Porpoise brand set

The marks, icons and pictures of [PorpoiseGC](https://github.com/PorpoiseGC): Porpoise, gcdev, Cubeaway and gamecube.guide. To see everything on one page, download this repo and open `index.html`.

**The idea: everybody peeks.** A porpoise is smaller than a dolphin, and a bit shy. So our own characters look out from behind something. The porpoise looks out of the water, and gcdev over its workbench. Cubeaway and gamecube.guide are the rendered GameCube, the thing they are about.

## Files

| Folder or file | What it is for |
|---|---|
| `porpoise/`, `gcdev/` | One face each, with the files below |
| `cubeaway/` | The same kinds of files with the rendered GameCube. `mark.png` has no ground. The favicons have none either, and the app icons have the dark one of the site. There is no line icon: the site's own `cube` does that |
| `mark.svg` | The mark on its rounded ground. Use it from 48 pixels up |
| `mark-small.svg` | Fewer details, bigger eyes. Use it below 48 pixels |
| `mark-tiny.svg` | Drawn on the pixels of a 16-pixel icon. Use it at 16 only |
| `mark-square.svg`, `avatar-512.png`, `apple-touch-icon.png` | No rounded corners, for places that cut their own |
| `favicon-16.png`, `-32`, `-48`, `icon-96.png`, `-192`, `-512` | Browser and app icons |
| `wordmark-light.svg`, `wordmark-dark.svg` | The name alone. "Light" goes on a light page |
| `lockup-light`, `lockup-dark` (SVG and PNG) | Mark and name, for the top of a README |
| `line-icon.svg` | One colour, 24 × 24, the same line as the site's icons |
| `gamecube.guide/` | The site's icons, with the names the site uses, and a lockup |
| `org/avatar.png` | The picture of PorpoiseGC. It uses the small mark, so that it reads at 20 pixels |
| `org/banner-light.png`, `banner-dark.png` | For `org/profile/README.md` |
| `social/*.png` | 1280 × 640, one for each repo. `org.png` is for `.github` |
| `console/*-banner.png` | 96 × 32, for `opening.bnr` and Dolphin Depot |
| `console/*-icon.png` | 32 × 32, for a memory card file |
| `console/cubeaway-hero.png` | 640 × 160, for Dolphin Depot |

Both banners in one README:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="banner-dark.png">
  <img src="banner-light.png" width="100%" alt="Porpoise. Homebrew with a porpoise.">
</picture>
```

For a console program, name the pictures in its `gcdev.toml`. Without these lines, gcdev draws the title on dark blue:

```toml
[release]
banner = "art/banner.png"
icon = "art/icon.png"
```

## Colours

| Name | Value | Use |
|---|---|---|
| Indigo | `#5243bd` | Porpoise's ground. The same as the site's buttons |
| Deep | `#32278a` | Water on indigo |
| Night | `#1d1650` | Dark ground |
| Lilac | `#b3a9ff` | The porpoise |
| Mist | `#f3f1ff` | Its belly |
| Ink | `#17122f` | Eyes, screens, words on spice |
| Coral | `#ff9a86` | Cheeks only |
| Spice, Ember, Cream | `#f59342`, `#b9521a`, `#fff4e4` | gcdev: ground, bench, screen |
| Mint | `#6fd3bd` | Cubeaway's ground in bigger pictures and on the console, with words in ink |
| Midnight | `#0f0d1c` | Ground of the app icons and of the site's picture |

**Words on these colours:** white on indigo and ember, and ink on spice and mint, pass WCAG AA. White on spice and mint does not, so never use it for words. The buttons and links of the site stay indigo on every project's page. The other colours are for the marks and pictures.

## Type

- **Fredoka 600** for names and the largest heading of a page, with letters slightly closer together. In lower case where the name is: gcdev, gamecube.guide.
- **Geist** for everything people read.
- **Geist Mono** for code and addresses.

All three are under the SIL Open Font License 1.1, which allows this use. The licences are in `fonts/`. Letters in the pictures are outlines, so nobody needs the fonts to open them.

## Spacing

- Keep a quarter of the mark's width free on every side.
- In a lockup, the gap between mark and name is a quarter of the mark, and the name stands on the line at three quarters of its height.
- Mark at least 16 pixels wide, lockup at least 100.
- Do not turn, stretch or recolour a mark, or take the porpoise out of the water. On other grounds, use the mark with its own ground.

## What to keep away from

- Nothing of Nintendo's: no letter G made from a cube, no indigo cube as a flat logo, no lettering or badge on the rendered console, no fonts, buttons or sounds.
- No porpoise that leaps, seen from the side. That is too close to the Dolphin emulator.
- The changed copy of Dolphin never gets the porpoise. Its picture says that it is not the official one.

## Change something

The drawings are in `source/marks.py`, and the pictures in `source/build.py`. This makes every file again, in about a second:

```bash
python3 source/build.py && python3 source/page.py
```

It needs `rsvg-convert` and ImageMagick. After a change to the 3D model, run `node source/render.mjs` first. That needs the repo `gamecube.guide` beside this one, installed and built. It takes the GameCube from the built site in `gamecube.guide/dist` and hides all its lettering. After changing words, add them to `source/words.json` and run `node source/letters.mjs` first. Both need Chrome, and the second also needs `pdftocairo`. Nothing uses the network, apart from a server on this computer that only `render.mjs` can see.

## How it was made

Claude, an AI model, drew these as code, directed by Luke Towers. No other picture was traced or used. The GameCube is a picture of the 3D model in [Cubeaway](https://github.com/PorpoiseGC/cubeaway).

## Licence

- **The code in `source/`** is under the [MIT licence](source/LICENSE).
- **The names, marks and pictures** are not. You may use them, unchanged, to write about these projects or to link to them. Please do not use them as the mark of something else, or in a way that looks as if we made or approved it. If you publish a changed copy of one of our programs, give it your own name and picture.
- **The fonts** are under the SIL Open Font License 1.1. The licences are in `fonts/`.

Nintendo and GameCube are trademarks of Nintendo, and the design of the console is theirs. This project is not connected with Nintendo.
