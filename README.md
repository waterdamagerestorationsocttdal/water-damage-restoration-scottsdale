# Water Damage Restoration Scottsdale

Website for waterdamagerestorationinscottsdaleaz.com. Plain HTML, CSS and JavaScript. The homepage is edited by hand. The service pages, area pages, pricing page, FAQ page, contact page and `sitemap.xml` are generated.

Preview: `python3 -m http.server 8000`, then open http://localhost:8000

## Business claims

Haris confirmed these on 2026-12-22: licensed and insured, IICRC certified, direct insurance billing, free inspection, same-day service. Years of experience, project count, rating, own prices, reviews and a license number were never supplied, so the site does not state them.

## Changing the phone number

The number is (480) 919-2278 since 2026-12-23. To change it, set `NUMBER` near the top of `_build/build.py`, then run `python3 _build/build.py`. That fills every page: visible number, call links, descriptions and schema. Set it to `''` to have no number: its places are then blank and nothing can be dialed.

- In HTML, `data-phone="Call {}"` marks a spot for the number. `data-blank="..."` is the text shown there without a number, linked to the request form.
- In `_build` texts, `{{with a number||without one}}` picks the wording, `{phone}` is the number and `[...](phone)` its call link.

## Request forms

The forms email waterdamagerestorationsocttdal@gmail.com through formsubmit.co. Send one test request from the live site, then open the activation email and confirm. Requests are not delivered before that. FormSubmit then gives a private alias that can replace the address in `FORM_ENDPOINT` in `assets/js/main.js`.

The FAQ answers appear in both the page and the JSON-LD block in `<head>`. Change both together.

## Design

Colors, spacing, corner sizes and fonts are variables at the top of `assets/css/style.css`. `--accent` is the button color. Scroll effects are in `assets/js/main.js`. They are switched off for visitors who ask for reduced motion, and without JavaScript everything is simply visible. After changing the CSS or JS, raise the `?v=` number in `index.html` and run the build.

The before and after slider in the process section uses `assets/img/living-room-with-muddy-water.webp` and `living-room-clean-and-dry.webp`, supplied by Haris. Both are cropped to the same frame so the room lines up. They are not confirmed as photos of a real job, so do not caption them as one.

## Service pages

Text lives in `_build/pages/*.txt`. Edit it, then run `python3 _build/build.py` (Python 3, no packages) and commit the result. Do not edit the generated `index.html` files. GitHub Pages does not publish folders that start with an underscore.

Header, footer, call bar and the CSS version come from the homepage, so run the build after changing any of those.

All 17 pages and the `/services/` hub are published. To hold a page back, set `LIVE` in `_build/build.py` to the keys that should be published; links to the others are then left out of page content, and the hub is not rebuilt.

Do not link to other websites. The only exceptions are the Instagram and Facebook logos in the footer. Name a source in plain text instead. The build stops if a page text contains an outside link.

In the text files, `[label](mold)` links to another service by its key, `> mold` at the end of a problem row sets its link, and ` :: ` separates title and text.

`title:` and `desc:` under each page are its meta title (60 characters at most) and meta description (155 at most). Start both with the page’s main keyword. The build stops if one is too long. The services hub keeps its pair in `_build/build.py`, and the homepage in `index.html`.

### Adding real photos

Every service page has six photo spots, in the same places as the reference design. Name each photo after what it shows, in plain words, not after the page or its keyword: `technician-measuring-stained-wall-moisture.webp`. Save it as WebP, under 90 KB, in `assets/img/services/`. Then put its name, without `.webp`, at the end of the matching line in the page text and run the build:

`img: <illustration> :: <alt text> :: <photo name>`

Until that file exists the spot shows the illustration. The same photo can be used on several pages, so do not save copies.

| Spot | Shape | Size | Name ends in |
| --- | --- | --- | --- |
| Hero | Wide | 1400 x 780 | `-wide` |
| `about` | Portrait | 640 x 800 | `-tall` |
| `process` | Portrait | 640 x 760 | `-portrait` |
| `cases` (three) | Landscape | 720 x 640 | nothing |

A hero photo goes in a `heroimg: <alt text> :: <photo name>` line near the top of the page text, and can have a 900 px wide copy named `<photo name>-900.webp` for phones. If the service has a card in the homepage services section, use that 900 px copy on the card too.

Alt text says what is happening in the photo, in one natural phrase. Do not start it with a keyword, and do not name Scottsdale unless the photo is confirmed to be from there.

The "Common situations" rows describe typical jobs. They are not past customers. Replace them with real projects when there are some.

## Area pages

Text for the 15 area pages lives in `_build/areas/*.txt`, and the questions on `/areas-we-serve/` in `_build/areas/hub.txt`. The build writes them with the service pages. The map and Scottsdale ZIP codes on `/areas-we-serve/` come from the homepage.

`photos:` lists the six photos in page order (hero, about, process, three situations). They are service photos, named `<service key>/<spot>`, so the file and alt text come from that service. `related:` lists nearby areas by key. `place:` overrides the place name in the main heading. The `offer` section is optional.

Keep every area page different: local buildings, water supply, flood history and contacts. City figures and project dates in these pages were checked in December 2026 and need a yearly look.

## FAQ page

Questions and answers for `/faq/` live in `_build/main/faq.txt`. The build writes both the page and its schema from that file, and stops if a question appears twice. A new topic also needs its key in `FAQ_TOPICS` in `_build/build.py`. Keep answers different from the homepage FAQ. Checked on 2026-12-23, recheck yearly:

- Mold: EPA "A Brief Guide to Mold, Moisture and Your Home", CDC facts about Stachybotrys, CDC mold cleanup guide.
- Water categories: Northern Arizona University water damage guideline and Restoration & Remediation Magazine, both explaining IICRC S500.
- Drywall and floors: Gypsum Association (via Walls & Ceilings), Wood Floor Business, Pacific Northwest National Laboratory flood drying guide.
- Asbestos: Maricopa County asbestos pamphlet. Contractor license threshold: Arizona Registrar of Contractors.
- Pressure, freezing, shut-off valve, meter test, sewer line: City of Scottsdale. Water heater life: Rheem. Air mover power use: Jon-Don.
- Insurance: Arizona Department of Insurance and Financial Institutions (homeowners FAQ, storm and repair handouts), FEMA flood insurance fact sheet, United Policyholders and Texas Department of Insurance (CLUE).
- Home sales: Nolo on Arizona seller disclosure, Arizona Realtors seller disclosure form. Costs: see the pricing page.

## Blog

Posts live in `_build/blog/*.txt`, read in file name order. `BLOG_START` and `PER_DAY` in `_build/build.py` set each post's date: from the start date, that many posts a day, in file order. A post gets its page only when its date (Phoenix time) has come, so changing `PER_DAY` moves the posts that are not out yet and also re-dates the ones that are.

`.github/workflows/blog.yml` runs the build every morning at about 7 AM Phoenix time, commits the new posts and asks GitHub Pages to publish. It can also be started by hand under Actions. To pause the blog, disable that workflow.

    python3 _build/build.py                         # posts due by today
    BLOG_DATE=2027-01-10 python3 _build/build.py    # as it would be on that day
    python3 _build/build.py --all                   # every post, for a preview only; do not commit

A post starts with `=== slug | topic | photo | headline`, then `title:` (60 characters at most), `desc:` (155 at most), `lead:` and `rel:` (service or area keys for the sidebar). The description and the lead start with the post's main keyword. Add `updated: YYYY-MM-DD` after a real change. In the body:

- `## heading`, `- bullet`, `1. step`, `**bold**`
- `| cell | cell` for a table row; the first row is the header and no cell may be empty
- `? question :: answer` for the questions at the end
- `source: ...` names sources in plain text, without a link
- `[label](drying)` links to a service or area page, `[label](blog:slug)` to another post; that one stays plain text until the other post is out

Checked in December 2026, recheck yearly: City of Scottsdale (water hardness, pressure, freeze advice, shut-off, WaterSmart, permits, native plants, rental license, sandbags), Arizona statutes and A.A.C. R20-6-801, Registrar of Contractors, Arizona insurance department, EPA mold guide, HomeGuide prices, City-Data counts, event dates for January and February 2027.

## Contact page

Text for `/contact-us/` lives in `_build/main/contact.txt`. The form is the same one as on the other pages, and the map and ZIP codes come from the homepage. Checked on 2026-12-23, recheck yearly: Scottsdale Water 480-312-5650 (City of Scottsdale), Southwest Gas 877-860-6020 (Southwest Gas safety page).

## Pricing page

Text and prices for `/water-damage-restoration-cost-scottsdale/` live in `_build/main/pricing.txt`. The "What that means for your floor" table is calculated from the national column of the water type table. None of the figures are the business's own prices. Checked on 2026-12-23, recheck yearly:

- HomeAdvisor (project range and average), Angi (full span), HomeGuide (per square foot, repairs, mold, sewage, ceiling), Fixr (rooms, dated January 2025).
- Phoenix-area restorers: azwaterdamagerestoration.com (tiers, per square foot, typical job), lotusservicesaz.com, phoenixwaterdamagerestore.com, disasterrecoveryrestoration.com, binghamrestoration.com.
- Equipment day rates: waterdamagerepair.now, quoting price lists from Iowa and Michigan.
- Insurance Information Institute (average claim), Arizona insurance department FAQ, EPA mold guide, A.R.S. 32-1158.

## Homepage facts to recheck

Checked in December 2026, recheck yearly:

- Scottsdale Water, 480-312-5650, answers water emergencies 24 hours; owner's shut-off beside the meter box; sewer main and lateral split (City of Scottsdale). Stormwater office 480-312-2500.
- June 22, 1972 flood (National Weather Service Phoenix); 1973 bond and 1985 dedication (Scottsdale Progress); 11-mile Greenbelt (City of Scottsdale).
- What can be saved: EPA mold remediation guide, Table 1 (clean water only). Safety list: EPA and CDC flood cleanup pages.
- Restaurants: Maricopa County adopted the 2017 FDA Food Code, sections 8-404.11 and 8-404.12. Medical offices: CDC guidance on reopening health facilities.

## AI assistants

The build writes these files, so change them in `_build/build.py`:

- `robots.txt` names the AI crawlers that are welcome (`AI_BOTS`).
- `llms.txt` is a summary of the site for AI assistants.
- `.well-known/ai-catalog.json` lists one resource, `agent-skills/request-water-damage-help/SKILL.md`: how an AI agent should put someone in touch with us. The source is `SKILL.txt`, because GitHub Pages would turn a `.md` file into a web page. `_config.yml` makes GitHub Pages publish `.well-known`.

PageSpeed Insights checks them under Agentic Browsing.

## Later pages

The site already links to the cause and main pages in the site structure. Those pages do not exist yet, so the links in the header, footer and homepage return 404 until they are built. Build each page at the URL used in `index.html`.

## Fonts

Outfit (headings), Geist (text) and Geist Mono (small labels), self-hosted under the SIL Open Font License (`assets/fonts`).
