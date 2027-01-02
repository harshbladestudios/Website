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
| `harsh.jpg` | Your photo, beside "Harshblade is one person." | 4:5 portrait, about 960×1200 |
| `capture-firestorm.jpg` | In-game capture (Capture Kit Shot 01) | 1920×1080 |
| `firstlook.mp4` (optional) | A 10–20 s in-game clip for First look: muted, looping, H.264, under about 5 MB. The JPEG above is its poster frame | 1920×1080 or 1280×720 |
| `firstlook-portrait.mp4` and `capture-firestorm-portrait.jpg` | The vertical cut and its still, shown on phones (640px wide and under) | 1080×1920 |
| `og-unpyred.jpg` (already made) | The share image link previews show: the ghat render with the Unpyred logo. `og.png` is the old one, kept for links already shared. Give a new image a new name, or apps keep showing the old one | 1200×630 |
| `unpyred-logo.webp`, `logo/` | The game title and the press downloads. They come from `unpyred/Docs/Marketing/Logo` | |
| `favicon.svg`, `icon-64.png`, `icon-180.png` | The tab and phone icons: the Harshblade H, from `brand/` | |

Keep each image under about 300 KB (JPEG, quality 80) so the site loads fast on mobile data.

Some changes need a small HTML edit. Ask Claude:
- the Steam link, once the page is live
- changing the Discord invite (it lives only in `docs/discord/index.html`, behind `harshblade.com/discord`)
- adding a press screenshots and logo download section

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

## Search and AI answers

- `docs/unpyred/index.html` is the page meant to answer "Unpyred". The home page answers "Harshblade".
- Each page has a canonical link and a JSON-LD block (studio, website, game). When a fact changes, change the visible text and the JSON-LD together.
- When the Steam page is live: add its link to `sameAs` in the game's JSON-LD on both pages, and update the Unpyred page's questions.
- `docs/sitemap.xml`: add new pages, and update `lastmod` only when a page really changes.
- `docs/8ebeee4ea5d77b107432b21c92855371.txt` is the IndexNow key, which lets Bing be told about changes. It is meant to be public. Don't delete it.
- There is no `llms.txt` on purpose: Google says it doesn't use one.
- Google Search Console needs the site owner to verify it. Its **Settings > Search generative AI** must stay on **Include**.

## Fonts

The site loads Alfa Slab One, Big Shoulders Display and Hind from Google Fonts, all under the SIL Open Font License. Self-hosting them in `docs/fonts/` would make the site faster and more private, but that means downloading the font files first.

Original full-size captures and photos live in `media-source/`, which git ignores. The site uses web-sized copies made from them.
