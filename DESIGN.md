---
name: Harshblade
description: A film studio's restraint around one live fire.
colors:
  ground: "#0b0a09"
  ground-raised: "#12100e"
  hairline: "#26221e"
  bone: "#ece6db"
  stone: "#9a9288"
  ash-grey: "#857e75"
  ember: "#e8452c"
  element-wind: "#9be7b0"
  element-water: "#3a8dff"
  element-earth: "#d9a441"
  element-space: "#8b5cf6"
typography:
  display:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.4rem, 8.4vw, 6rem)"
    fontWeight: 250
    lineHeight: 1
    letterSpacing: "0.08em"
    fontVariation: "'wdth' 125"
  headline:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.55rem, 3.3vw, 2.75rem)"
    fontWeight: 300
    lineHeight: 1.15
    letterSpacing: "0.06em"
    fontVariation: "'wdth' 125"
  title:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.15rem, 1.9vw, 1.6rem)"
    fontWeight: 300
    lineHeight: 1.3
    letterSpacing: "0.08em"
    fontVariation: "'wdth' 125"
  statement:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.35rem, 2.6vw, 2.15rem)"
    fontWeight: 300
    lineHeight: 1.35
  lede:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.05rem, 1.4vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.65
  body:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 500
    letterSpacing: "0.14em"
rounded:
  none: "0px"
  dot: "50%"
spacing:
  gutter: "clamp(1.25rem, 5vw, 4.5rem)"
  section: "clamp(7rem, 16vw, 13rem)"
  wide: "1320px"
  row: "1.3rem"
components:
  button-solid:
    backgroundColor: "{colors.bone}"
    textColor: "{colors.ground}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.8rem 1.6rem"
    height: "48px"
  button-solid-hover:
    backgroundColor: "{colors.ember}"
    textColor: "{colors.ground}"
  button-quiet:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.stone}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.8rem 1.6rem"
    height: "48px"
  filter-toggle:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.stone}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0.9rem"
    height: "40px"
  filter-toggle-pressed:
    textColor: "{colors.bone}"
  nav-link:
    textColor: "{colors.stone}"
    typography: "{typography.label}"
    padding: "0.4rem 0"
  nav-link-hover:
    textColor: "{colors.bone}"
  element-swatch:
    rounded: "{rounded.dot}"
    size: "9px"
---

# Design System: Harshblade

## Overview

**Creative North Star: "One Live Fire"**

A near-black screen, a great deal of space, very few words set large, and the only warmth on the page is light: a fire made in code, its embers, and the ash it throws up. The system is a film studio's restraint. Everything static is bone, stone and hairline on a warm black ground; everything coloured is either flame light or a single ember-red accent used for intent.

Density is low and deliberate. Sections are separated by tall breathing room rather than by boxes, and structure is carried by 1px hairlines and a wide, light, tracked display voice in capitals. Motion is slow: copy resolves out of a soft blur, ash drifts upward, the glow breathes. Nothing bounces.

The confirmed anti-reference is the rejected matchbox-label world; nothing from it carries into this system. Indie key-art templates with rows of feature cards are equally out.

**Key Characteristics:**
- Warm near-black ground, bone text, stone secondary text, hairline rules.
- One typeface, Archivo, used at two widths: 125% wide light caps for display, normal width for reading.
- Colour comes from light (the pyre shader, embers, the opening glow) and from one ember accent for intent.
- Element colours appear only in the mechanic section, as small round swatches.
- Square corners everywhere; no cards, badges, textures or drop shadows.
- Slow fades out of blur on an expo-out curve; full stillness under reduced motion.

## Colors

A warm monochrome of charred black, bone and stone, lit by one ember.

### Primary
- **Ember** (`ember`): the single accent of intent. The solid button's hover fill, the underline of a hovered link, the marker of press-list bullets, the text caret, and the "Broken" tag in the journal. It is the same red as the game's Fire element, so the site's one accent is the game's own fire.

### Tertiary
- **Element Swatches** (`element-wind`, `element-water`, `element-earth`, `element-space`, with Fire carried by `ember`): the game's fixed element colours. Used only inside the mechanic section, as 9px (7px in the loop) round dots beside element and state names. Never as fills, text colour, or backgrounds.

### Neutral
- **Charred Ground** (`ground`): the page, the theme colour, the base of every gradient fade and of the shader's background.
- **Raised Char** (`ground-raised`): the waiting surface behind image slots (capture frame, portrait) before media loads.
- **Hairline** (`hairline`): every 1px rule and border: section rules, list dividers, the quiet button's outline, link underlines at rest.
- **Bone** (`bone`): primary text and the solid button's fill. Also the selection background and focus outline.
- **Stone** (`stone`): secondary copy: ledes, studio paragraphs, nav links at rest, labels, the premise line.
- **Ash Grey** (`ash-grey`): tertiary text: journal dates and kinds, asides, the footer, unavailable links ("Steam, soon").

### Named Rules
**The Light-Is-Colour Rule.** Chromatic colour on the page is emitted light (the pyre shader's blackbody ramp, embers, the opening glow at about 20% opacity) or the ember accent. Static surfaces stay neutral.

**The Elements-Stay-Home Rule.** The five element colours live in the mechanic section only, as small round swatches. They never become a palette for the rest of the site.

## Typography

**Display Font:** Archivo at 125% width (with Helvetica Neue, Arial, sans-serif)
**Body Font:** Archivo at 100% width (same stack)

**Character:** One variable family stretched two ways. Wide, light, generously tracked capitals give the cinematic title-card voice; the same family at normal width and 400 keeps reading plain and warm.

### Hierarchy
- **Display** (250, clamp 2.4rem to 6rem, line-height 1, tracking 0.08em, uppercase, wide): the studio name and the closing "Follow the work." (clamp 2.2rem to 5rem, tracking 0.04em). Trailing tracking is cancelled with a negative right margin equal to the tracking so centred caps sit optically centred.
- **Headline** (300, clamp 1.55rem to 2.75rem, line-height 1.15, tracking 0.06em, uppercase, wide, balanced): every section heading, and the press page title.
- **Title** (300, clamp 1.15rem to 1.6rem, line-height 1.3, tracking 0.08em, uppercase, wide): reaction names and press sub-headings.
- **Statement** (300, clamp 1.35rem to 2.15rem, line-height 1.35, normal width, max 30ch, balanced): the premise and the scene lines that resolve over the fire.
- **Lede** (400, clamp 1.05rem to 1.2rem, line-height 1.65, max 56 to 64ch): the paragraph under a section heading and the studio story.
- **Body** (400, 1.0625rem, line-height 1.65): everything else; measure capped at 58 to 70ch.
- **Label** (500, 0.75rem, tracking 0.14em, uppercase): nav, fact terms, journal dates and kinds, filter toggles, button text (0.8rem), footer.

### Named Rules
**The Wide-Caps-Are-Light Rule.** Anything set at 125% width is uppercase, tracked at least 0.04em, and weight 300 or lighter. Width never pairs with bold.

**The One Family Rule.** Archivo carries every role. Hierarchy comes from width, weight, size and case, never from a second face.

## Layout

Content sits in a centred column of `min(1320px, 100% - 2 * gutter)`, with a fluid gutter (`spacing.gutter`). Sections are separated by large bottom padding (`spacing.section`) instead of dividers or panels. Section anchors keep a 5rem scroll margin for the fixed nav.

The opening is a full `100svh` centred title card. The Unpyred scene is a sticky `100svh` stage on a `420svh` scroll track: the fire fills the stage, the title sits about 13svh from the top, and one statement line at a time resolves around 37svh. Without JavaScript the track collapses and the lines stack statically.

Grids are flat and ruled: three fact columns under a top rule, five element columns divided by vertical hairlines, three reaction columns, each under its own top rule, and a journal of three-column rows (7rem date, text, 6rem kind) separated by hairlines. The studio and press pages use a two-column split (roughly 0.75fr to 1.25fr) that collapses to one column.

Breakpoints: at 1080px the reactions stack with a left hairline; at 860px elements go to two columns and two-column splits collapse; at 640px facts stack, journal rows reflow to date and kind over text, two nav links drop, and display tracking tightens.

## Elevation & Depth

The system is flat. Depth comes from light and from darkness: the WebGL fire, a breathing radial glow below the opening, gradient shades from `ground` that let copy sit above the flame, and a fade to `ground` at the base of the stage. The only blur surface is the nav once scrolled: `ground` at 86% opacity with a 10px backdrop blur and a hairline bottom border.

### Shadow Vocabulary
- **Legibility halo** (`text-shadow: 0 2px 30px rgba(0, 0, 0, 0.95)`): only on statement lines set directly over the fire.

### Named Rules
**The No-Lift Rule.** No box shadows on any element. If something needs separation, give it a hairline or more space.

## Shapes

Every corner is square (`rounded.none`): buttons, toggles, frames, the nav. The only curve in the system is the element swatch, a full circle (`rounded.dot`). Borders are always 1px. The reaction loop's direction is drawn with a 7px rotated hairline chevron, not an icon. The opening's "Now making Unpyred" link trails a 1px by 56px line fading from stone to transparent.

## Components

### Buttons
Quiet, square and lettered like a title card.
- **Shape:** square (0px), 1px border, minimum height 48px, padding 0.8rem 1.6rem.
- **Solid:** `bone` fill with `ground` label text; the one primary action in a view.
- **Hover / Focus:** fill shifts to `ember` over 0.35s on the expo-out curve. Focus is a 1px `bone` outline offset 4px (global).
- **Quiet:** transparent with a `hairline` border and `stone` text; used for actions that are not live yet, marked `aria-disabled`, default cursor.

### Filter Toggles
- **Style:** label type, transparent, 1px transparent border, minimum height 40px, padding 0.5rem 0.9rem.
- **State:** rest is `stone`; hover is `bone`; pressed (`aria-pressed="true"`) is `bone` with a `hairline` border.

### Navigation
- Fixed, transparent at the top with the wordmark hidden; past 60% of the viewport it gains the blurred ground, a hairline border, and the wide-caps wordmark fades in over 0.6s. Links are label type in `stone`, `bone` on hover. On phones only Journal and Press remain.

### Text Links
- Inline and follow links rest on a 1px `hairline` underline (border-bottom) and turn the underline `ember` on hover. Unavailable destinations are plain `ash-grey` text with `aria-disabled`.

### Ruled Lists (Facts, Journal, Press Sheet)
- Term in label type over a value, rows separated by 1px hairlines, no fills. Journal rows carry tabular-number dates in `ash-grey`, a `bone` lead phrase in the text, and a right-aligned kind tag; cut entries strike the lead phrase with a 1px `ash-grey` line.

### Media Slots
- `ground-raised` frame (16:9 with a hairline border for captures, 4:5 for the portrait, shown in full colour by the developer's choice). A slot whose file is missing hides itself or the whole section rather than showing a placeholder image.

### Unpyred Logo
- The game title over the fire is the carved Unpyred logo (`img/unpyred-logo.webp`), up to 44rem wide, with one soft dark shadow so it reads over the flame. It is the only place the serif logo appears on the page; Archivo still carries all text. The tab icon is the studio's own mark, the Harshblade H (`brand/README.md`).

### The Pyre (signature)
- A full-bleed WebGL fire: domain-warped noise shaped into flame, coloured by a blackbody ramp (deep red to orange to yellow-white), a cracked glowing bed, charred wood with ember rim light, and embers rising. Paired on the opening with a 2D canvas of drifting ash (bone-grey flakes, about 7% warm embers with a soft glow). Both pause off screen and hold one still frame under reduced motion.

### Motion
- Easing is a single expo-out curve. Reveals fade from 25% opacity and 8px down over 0.9s; scene lines resolve from 8px blur and 14px down over 0.9s. Hover colour changes run 0.3 to 0.35s. The opening glow breathes on a 7s cycle. Reduced motion removes all of it.

## Do's and Don'ts

### Do:
- **Do** keep the ground `ground` and let colour arrive as light: shader, embers, glow.
- **Do** use `ember` only for intent: hover on the primary action, link underlines on hover, list markers, the caret.
- **Do** set display and headings in Archivo at 125% width, weight 300 or lighter, uppercase, tracked 0.04em to 0.12em, with the trailing tracking cancelled when centred.
- **Do** separate things with 1px `hairline` rules and `spacing.section` of space.
- **Do** fade content in from blur on the expo-out curve, and keep every state legible with motion off.
- **Do** let empty media slots hide themselves until real in-game capture exists.

### Don't:
- **Don't** bring back anything from the matchbox-label world: its colours, fonts, label framing or structure.
- **Don't** build feature cards, boxes, badges, pills or textured panels; this world has no containers.
- **Don't** use the element colours outside the mechanic section, or as anything larger than a swatch.
- **Don't** round corners, other than the circular element swatch.
- **Don't** add box shadows or lift on hover.
- **Don't** add a second typeface or set wide caps in a bold weight.
- **Don't** use bounce, spring or overshoot easing.

## Known gaps

- **Fire realism.** The final review left the pyre shader's realism as an open item; the developer chose to keep the current fire. Treat it as accepted, not as the ceiling.
- **Webfonts.** Archivo loads from Google Fonts (`wdth 62..125, wght 200..700`) until the developer approves self-hosting the files.
