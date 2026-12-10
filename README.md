<div align="center">

<img src="png/urso-pardo-cor.png" alt="The brown bear, main mascot: brown sticker head with a light muzzle and closed eyes" width="200">

**A personal avatar and a family of mascots, drawn in code.**

Python and SVG · one command regenerates everything · a new mascot is one block of code · every mascot reads at 32 px

[Quick start](#quick-start) · [The family](#the-family) · [Style rules](#style-rules) · [Adding a mascot](#adding-a-mascot) · [Avatar](#avatar)

**English** · [Português (Brasil)](README.pt-BR.md)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="png/familia-escuro.png">
  <img src="png/familia-claro.png" alt="The five mascots side by side, each at 300, 64, 32 and 20 px: brown bear, axolotl, squirrel, panda and giant anteater" width="100%">
</picture>

</div>

<br>

Every drawing here is a Python script that writes an SVG. Nothing is drawn by hand in an editor, so a fix or a new animal is a code change, and the whole family stays on the same rules.

Personal project. The brown bear is the main mascot; the others share its style.

## How it works

```
mascotes/gen.py ──▶ mascotes/*.svg ──┐
avatar/gen.py   ──▶ avatar/avatar.svg ┴─▶ render.py ──▶ png/
```

Each mascot is a sticker: shapes drawn twice by `sticker()`, first with a thick black stroke, then filled on top. Overlapping shapes (head and ears) merge into one silhouette with one outline, with no boolean operations. Whatever is drawn *before* the sticker sits behind the head (a tail, a tongue); whatever is drawn *after* sits on the face.

`svg()` then tilts the head -18° and scales it into the 256×256 canvas, so every animal is built upright and comes out in the same pose.

## The family

<table>
<tr>
<td width="50%"><img src="png/urso-pardo-cor.png" alt="Brown bear in colour"></td>
<td width="50%"><img src="png/urso-pardo.png" alt="Brown bear in black and white"></td>
</tr>
<tr>
<td><b>Brown bear, in colour.</b> The main mascot and the only one with colour: fur <code>#9A6234</code>, muzzle <code>#E6C49C</code>, outline and face stay black.</td>
<td><b>Brown bear.</b> Oval muzzle and inner ears. In black and white it reads as "a bear"; the brown is what makes it a brown bear.</td>
</tr>
<tr>
<td><img src="png/panda.png" alt="Panda"></td>
<td><img src="png/axolote.png" alt="Axolotl"></td>
</tr>
<tr>
<td><b>Panda.</b> Black ears and eye patches, with the closed eyes drawn white inside the patches.</td>
<td><b>Axolotl.</b> Gill fans on both sides and a wide smile.</td>
</tr>
<tr>
<td><img src="png/esquilo.png" alt="Squirrel"></td>
<td><img src="png/tamandua-bandeira.png" alt="Giant anteater"></td>
</tr>
<tr>
<td><b>Squirrel.</b> Spiral tail behind the head and buck teeth.</td>
<td><b>Giant anteater.</b> Long tube snout, tongue out and the black stripe of its coat.</td>
</tr>
</table>

## Style rules

The family started from one reference, a small cat-head sticker. These rules are what make a new animal belong:

1. **Head only, as a sticker.** White fill, thick black outline (`W = 16`). No body, no shading.
2. **Tilted -18°, three-quarter view facing left.** Features sit left of centre.
3. **Minimal face.** Closed eye as a short dash (`eye()`), nose as a black oval, cat-style "Y" mouth.
4. **Two line weights.** Outline `W`, face strokes `F = 11`. Never a third.
5. **One signature trait per animal**, readable at 32 px. That trait is the whole identity.
6. **Anything outside the head is a white tube with an outline** (`thick_line()`): tails, gills, tongues. A black line outside the head disappears on dark backgrounds.
7. **No thin gaps.** White squeezed between two black lines closes up at small sizes and looks like two pieces.

## Adding a mascot

1. Copy a block in `mascotes/gen.py`. The bear is the simplest.
2. Build it upright on the 256×256 canvas; `svg()` applies the tilt and the scale.
3. Pick the one trait that names the animal and make it big.
4. Run `python3 render.py` and look at `png/familia-escuro.png` at 32 px. If the trait is gone, enlarge it or drop detail.
5. For colour, follow the bear: pass `fill=` to `sticker()` and keep the outline and the face black.

A prompt that works in Claude Code:

```text
/logo-design new mascot: <animal>, same family as ~/dev/identidade-visual (rules in the README).
Signature trait: <trait>. It has to read at 32 px on a dark background.
```

## Avatar

<img src="png/avatar-antes-depois.png" alt="The hand-drawn avatar on the left and the redraw on the right: same hair, face and earbud, with even line weights and rounded hair tips" width="100%">

`avatar/original.png` (left) is the hand-drawn original. `avatar/gen.py` redraws it point by point (right), keeping the silhouette and the bored look, and fixes what did not hold up:

- one outline weight instead of several;
- the earbud as one clean circle, with no slivers where it meets the face;
- smooth heavy eyelids instead of lumpy brows;
- hair tips as rounded curls, all ending the same way;
- a margin, so a round profile crop does not cut the hair.

<details>
<summary>The measurements</summary>

| | Original | Redraw |
|---|---|---|
| Outline | 12 to 18 px | **14** |
| Brows and mouth | 8 to 14 px | **9** |
| Eyelashes | 6 px | **7** |
| Earbud cable | two 5 px lines | **7 px core, 6 px edge** |
| Top margin | 3 px | **~7%** |

Measured on the 400×400 original. In `HAIR` and `FACE`, points marked `C` are corners; every other point is passed through by a smooth curve (`smooth()`, Catmull-Rom).

</details>

## Decisions (do not reopen without a new reason)

- **No white halo around the avatar.** It was tried for dark backgrounds and dropped. On dark themes use `perfil-1024-fundo-branco.png`.
- **No spiky hair.** Sharp tips looked aggressive; the tips are rounded curls.
- **No topknot loop.** Cleaned up, it looked like a straw, so it is a hair tip like the others.
- **Colour only on the bear.** The family stays black and white; the bear is the exception because its colour is its name.
- **The anteater is the only mascot that is not a round head.** At 16 px its silhouette can be mistaken for something else.

## Quick start

```bash
pip install -r requirements.txt
python3 render.py
```

`render.py` runs both generators and writes to `png/`:

| File | What it is |
|---|---|
| `<mascot>.png` | Each mascot at 512 px, transparent background |
| `urso-pardo-cor.png` | The brown bear in colour |
| `perfil-1024.png` | The avatar for profiles, transparent |
| `perfil-1024-fundo-branco.png` | The avatar on white, for dark themes |
| `avatar-antes-depois.png` | Original and redraw side by side |
| `familia-claro.png` / `familia-escuro.png` | Every mascot at 300, 64, 32 and 20 px |

`png/` is committed, so this README always shows the current drawings. Run `render.py` before every commit that changes a drawing.

## Rights

There is no license file: the avatar and the mascots are a personal identity, and all rights are reserved.
