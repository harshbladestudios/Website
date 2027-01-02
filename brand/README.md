# The Harshblade logo (chosen 2 Jan 2027)

Three slashes make an H. The red one is the blade.

| File | Use it for |
|---|---|
| `Harshblade_Profile_Picture` | Every account. Safe in a round crop |
| `Harshblade_Mark_*` | The H alone |
| `Harshblade_Logo_Wide_*` | H and name side by side: site headers, video ends |
| `Harshblade_Logo_Stacked_*` | Name under the H: posters, splash screens |
| `Harshblade_Mark_3D.png` | The carved version for intros and the game's start screen. Clear background, 2592 wide |
| `Harshblade_Small_Icon` | 32 px and smaller. Wider gaps, thicker shapes |

- **Endings:** `Colour` for dark backgrounds, `Colour_for_light` for light ones, `White` and `Black` for one colour.
- **Colours:** bone `#ece6db`, ember `#e8452c`, near-black `#0b0a09`.
- **Space:** keep clear space around it as wide as one post of the H. On busy pictures, put a soft dark shadow behind it.
- **Don't** tilt it, recolour the blade, or put the Unpyred logo's gold on it.
- **Lettering:** drawn by hand as shapes. No font is used, so there is no font licence.
- **Made from scratch** in code (`source/`). No stock art, no image generator.
- **Lookalikes:** a quick web image search on 2 Jan 2027 found none. It wasn't a trademark search.

**To remake it:** in `source/`, `python final.py out` writes the SVG files. The PNGs were exported from those with Chrome. For the 3D one: `python relief.py`, then Blender with `render3d.py`, then `check.py` cuts it out.
