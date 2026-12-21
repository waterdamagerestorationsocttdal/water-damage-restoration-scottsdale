# Water Damage Restoration Scottsdale

Homepage for waterdamagerestorationinscottsdaleaz.com. Plain HTML, CSS and JavaScript with no build step.

Preview: `python3 -m http.server 8000`, then open http://localhost:8000

## Before it goes live

The phone number (480) 555-0136 is in the range reserved for fictional use, so it cannot receive calls. Replace it with the real number.

Replace every placeholder. `grep -rn "CONFIRM" index.html` should return nothing.

| Placeholder | What is needed |
| --- | --- |
| `[CONFIRM HOURS]` | Hours. "24/7" is also in the title, top bar, hero and emergency strip, so remove it if untrue |
| `[CONFIRM LICENSE]` | Arizona license number and insurance status |
| `[CONFIRM ADDRESS]` | Street address, or "service area business" |
| `[CONFIRM MINUTES]` | Typical arrival time |
| `[CONFIRM PRICES]` | Own starting prices |
| `[CONFIRM REVIEWS]` | Real customer reviews only |
| `[CONFIRM]` | IICRC certification, years, projects, rating, free inspection, same-day service, direct billing |

Anything that is not true should be deleted, not filled in.

"Direct insurance billing" is also in the hero text and the insurance heading, and "Get Free Inspection" is the hero button. Remove those too if untrue.

## Changing the phone number

This updates the visible number, the call links and the schema (GNU sed):

```
sed -i 's/(480) 555-0136/(480) NEW-NUMBER/g; s/+14805550136/+1480NEWNUMBER/g; s/+1-480-555-0136/+1-480-NEW-NUMBER/g' index.html
```

## Request forms

Both forms email waterdamagerestorationsocttdal@gmail.com through formsubmit.co. Send one test request from the live site, then open the activation email and confirm. Requests are not delivered before that. FormSubmit then gives a private alias that can replace the address in `FORM_ENDPOINT` in `assets/js/main.js`.

The FAQ answers appear in both the page and the JSON-LD block in `<head>`. Change both together.

## Later pages

The homepage already links to the service, cause, area, cost and main pages in the site structure. Those pages do not exist yet, so the links return 404 until they are built. Build each page at the URL used in `index.html`. The header menu scrolls to homepage sections until the hub pages exist.

## Fonts

Manrope and DM Sans, self-hosted under the SIL Open Font License (`assets/fonts`).
