# Water Damage Restoration Scottsdale

Website for waterdamagerestorationinscottsdaleaz.com. Plain HTML, CSS and JavaScript. The homepage is edited by hand. The service pages and `sitemap.xml` are generated.

Preview: `python3 -m http.server 8000`, then open http://localhost:8000

## Before it goes live

Replace every placeholder. `grep -rn "CONFIRM" index.html` should return nothing.

| Placeholder | What is needed |
| --- | --- |
| `[CONFIRM LICENSE]` | Arizona license number and insurance status |
| `[CONFIRM PRICES]` | Own starting prices |
| `[CONFIRM REVIEWS]` | Real customer reviews only |
| `[CONFIRM]` | IICRC certification, years, projects, rating, free inspection, same-day service, direct billing |

Anything that is not true should be deleted, not filled in.

"Direct insurance billing" is also in the hero text and the insurance heading, and "Get Free Inspection" is the hero button. Remove those too if untrue.

## Changing the phone number

This updates the visible number, the call links and the schema (GNU sed):

```
sed -i 's/(877) 492-3974/(NPA) NXX-XXXX/g; s/+18774923974/+1NPANXXXXXX/g; s/+1-877-492-3974/+1-NPA-NXX-XXXX/g' index.html _build/build.py
python3 _build/build.py
```

## Request forms

The forms email waterdamagerestorationsocttdal@gmail.com through formsubmit.co. Send one test request from the live site, then open the activation email and confirm. Requests are not delivered before that. FormSubmit then gives a private alias that can replace the address in `FORM_ENDPOINT` in `assets/js/main.js`.

The FAQ answers appear in both the page and the JSON-LD block in `<head>`. Change both together.

## Design

Colors, spacing, corner sizes and fonts are variables at the top of `assets/css/style.css`. `--accent` is the button color. Scroll effects are in `assets/js/main.js`. They are switched off for visitors who ask for reduced motion, and without JavaScript everything is simply visible. After changing the CSS or JS, raise the `?v=` number in `index.html` and run the build.

The before and after slider in the process section uses `assets/img/water-damage-before-scottsdale.webp` and `water-damage-after-scottsdale.webp`, supplied by Haris. Both are cropped to the same frame so the room lines up. They are not confirmed as photos of a real job, so do not caption them as one.

## Service pages

Text lives in `_build/pages/*.txt`. Edit it, then run `python3 _build/build.py` (Python 3, no packages) and commit the result. Do not edit the generated `index.html` files. GitHub Pages does not publish folders that start with an underscore.

Header, footer, call bar and the CSS version come from the homepage, so run the build after changing any of those. Rows with a `[CONFIRM]` value are left out of the service pages until the homepage has the real value.

All 17 pages are written, but only the keys in `LIVE` in `_build/build.py` are built and published. Links to the others are left out of page content until then. To release more, add their keys and run the build. `/services/` is built once all 17 are live. After that, point the homepage "Services overview" menu link to it. `python3 _build/build.py --all` builds everything for a local preview; do not commit that result.

Do not link to other websites. Name a source in plain text instead. The build stops if a page text contains an outside link.

In the text files, `[label](mold)` links to another service by its key, `> mold` at the end of a problem row sets its link, and ` :: ` separates title and text.

### Adding real photos

Every service page has six photo spots, in the same places as the reference design. Until a photo exists the spot shows an illustration. Save the photo as WebP, under 90 KB, with this name, then run the build:

`assets/img/services/<page-folder>-<spot>.webp`

| Spot | Shape | Size |
| --- | --- | --- |
| `hero` | Wide | 1400 x 780 |
| `about` | Portrait | 640 x 800 |
| `process` | Portrait | 640 x 760 |
| `case-1`, `case-2`, `case-3` | Landscape | 720 x 640 |

Example: `assets/img/services/mold-remediation-scottsdale-about.webp`. Update the alt text in the matching `img:` line so it describes the photo. A hero photo needs a `heroalt:` line near the top of its page text, and can have a 900 px wide copy named `<page-folder>-hero-900.webp` for phones.

The "Common situations" rows describe typical jobs. They are not past customers. Replace them with real projects when there are some.

## Later pages

The site already links to the unpublished service pages and the cause, area, cost and main pages in the site structure. Those pages do not exist yet, so the links in the header, footer and homepage return 404 until they are built. Build each page at the URL used in `index.html`.

## Fonts

Outfit (headings), Geist (text) and Geist Mono (small labels), self-hosted under the SIL Open Font License (`assets/fonts`).
