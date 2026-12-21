# Water Damage Restoration Scottsdale

Homepage for waterdamagerestorationinscottsdaleaz.com. Plain HTML, CSS and JavaScript with no build step.

Preview: `python3 -m http.server 8000`, then open http://localhost:8000

## Before it goes live

Replace every placeholder. `grep -rn "CONFIRM" index.html` should return nothing.

| Placeholder | What is needed |
| --- | --- |
| `[CONFIRM BRAND]` | Business name (page, title and schema) |
| `[CONFIRM PHONE]` and `tel:CONFIRM-PHONE` | Phone number as shown, and in `tel:+1…` form |
| `[CONFIRM HOURS]` | Hours. "24/7" is also in the title and top bar, so remove it if untrue |
| `[CONFIRM LICENSE]` | Arizona license number and insurance status |
| `[CONFIRM ADDRESS]` | Street address, or "service area business" |
| `[CONFIRM MINUTES]` | Typical arrival time |
| `[CONFIRM PRICES]` | Own starting prices |
| `[CONFIRM REVIEWS]` | Real customer reviews only |
| `[CONFIRM]` | IICRC certification, years, projects, rating, free inspection, same-day service, direct billing |

Anything that is not true should be deleted, not filled in.

The request forms do not send yet. Set `FORM_ENDPOINT` in `assets/js/main.js`.

The FAQ answers appear in both the page and the JSON-LD block in `<head>`. Change both together.

## Later pages

Service cards link to the request form and the area names are plain text until those pages exist.

## Fonts

Manrope and DM Sans, self-hosted under the SIL Open Font License (`assets/fonts`).
