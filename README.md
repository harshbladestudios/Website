# harshblade.com

The website of Harshblade, a one-person game studio, and its first game, Unpyred. It's static HTML, CSS and JavaScript with no build step.

- `docs/` is the website. GitHub Pages serves this folder.
- `PRODUCT.md` and `.impeccable/` are design notes. They live outside `docs/`, so they're never published.

## Preview locally

```powershell
cd "D:\Game Dev\Latest Projects\harshblade-site\docs"
python -m http.server 8765
```

Then open http://localhost:8765.

## Add your real material

Drop files into `docs/img/` with these exact names. The placeholders disappear by themselves.

| File | What | Size |
|---|---|---|
| `harsh.jpg` | Your photo for the matchbox cartouche | 4:5 portrait, about 960×1200 |
| `harsh-2.jpg` | A second photo, ideally at your desk | 4:5, about 800×1000 |
| `capture-firestorm.jpg` | In-game capture (Capture Kit Shot 01) | 1920×1080 |
| `notebook-1.jpg` | A real notebook page | 4:3, about 1200×900 |
| `press-1.jpg` to `press-3.jpg` | Press screenshots (from the game only) | 1920×1080 |

Keep each image under about 300 KB (JPEG, quality 80) so the site loads fast on mobile data.

Some changes need a small HTML edit. Ask Claude:
- the Steam link, once the page is live
- turning on Discord
- swapping the press slots for real images

## Publish on GitHub Pages

1. Create a GitHub repository, for example `harshblade-site`. It can be public or private; private repositories need a paid GitHub plan to use Pages.
2. Push this folder to it.
3. On GitHub, go to **Settings**, then **Pages**. Under **Build and deployment**, set the source to **Deploy from a branch**, the branch to `main`, and the folder to `/docs`. Save.
4. Still on that page, under **Custom domain**, enter `harshblade.com` and save. `docs/CNAME` already contains it.
5. In Hostinger, open **Domains**, then **harshblade.com**, then **DNS records**:
   - Delete any existing **A** records for `@` (Hostinger's parking page).
   - Add four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
   - Add a **CNAME** record: name `www`, pointing to `<your-github-username>.github.io`.
   - **Leave the MX and TXT records for ImprovMX alone.** They keep `contact@harshblade.com` working.
6. Wait for DNS to update (minutes to a few hours). Then, back in GitHub Pages, tick **Enforce HTTPS**.

## Fonts

The site loads Alfa Slab One, Big Shoulders Display and Hind from Google Fonts, all under the SIL Open Font License. Self-hosting them in `docs/fonts/` would make the site faster and more private, but that means downloading the font files first.
