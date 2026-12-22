# Homepage parts hidden until confirmed

Hidden on 2026-12-22 because the business had not confirmed them. When one is confirmed, put its "Hidden" code back in `index.html` in place of "Shown now", replace the `[CONFIRM]` value with the real one, delete the entry here and run `python3 _build/build.py`. Reviews must be real, with a link to the original. Delete anything that turns out to be untrue.

| Placeholder | What is needed |
| --- | --- |
| `[CONFIRM LICENSE]` | Arizona license number and insurance status |
| `[CONFIRM MINUTES]` | Typical arrival time |
| `[CONFIRM PRICES]` | Own starting prices |
| `[CONFIRM REVIEWS]` | Real customer reviews |
| `[CONFIRM]` | IICRC certification, years, projects, rating, free inspection, same-day service, direct billing |

## Top bar

Hidden:

```html
<span class="topbar-more">Licensed &amp; Insured <span class="tbc">[CONFIRM LICENSE]</span></span>
```

Shown now: 

```html
<span class="topbar-more">Scottsdale and nearby cities</span>
```

## Main menu, before FAQ

Hidden:

```html
      <a href="#reviews">Reviews</a>
```

Shown now: nothing

## Hero text

Hidden:

```html
, with fast response and direct insurance billing.</p>
```

Shown now: 

```html
.</p>
```

## Hero button

Hidden:

```html
>Get Free Inspection</a>
```

Shown now: 

```html
>Request Help</a>
```

## After the hero section

Hidden:

```html
<section class="facts" aria-label="Business credentials">
  <dl class="wrap">
    <div><dt>IICRC Certified</dt><dd class="tbc">[CONFIRM]</dd></div>
    <div><dt>Licensed &amp; Insured</dt><dd class="tbc">[CONFIRM LICENSE]</dd></div>
    <div><dt>Years Experience</dt><dd class="tbc">[CONFIRM]</dd></div>
    <div><dt>Projects</dt><dd class="tbc">[CONFIRM]</dd></div>
    <div><dt>Star Reviews</dt><dd class="tbc">[CONFIRM]</dd></div>
  </dl>
</section>
```

Shown now: nothing

## Emergency strip

Hidden:

```html
We respond fast, 24/7. On site in <span class="tbc">[CONFIRM MINUTES]</span></p>
```

Shown now: 

```html
We are open 24 hours, 7 days a week.</p>
```

## Why choose us, before the Transparent pricing card

Hidden:

```html
      <article><h3>IICRC certified technicians</h3><p>Trained in the industry’s water damage and drying standards. <span class="tbc">[CONFIRM]</span></p></article>
      <article><h3>Licensed &amp; insured</h3><p>License number and proof of insurance, ready for you to check. <span class="tbc">[CONFIRM LICENSE]</span></p></article>
      <article><h3>Direct insurance billing</h3><p>Billing to your insurer, plus dated photos, moisture readings and claim paperwork. <span class="tbc">[CONFIRM]</span></p></article>
      <article><h3>Free inspection</h3><p>We find where the water went before you commit to any work. <span class="tbc">[CONFIRM]</span></p></article>
      <article><h3>Same-day service</h3><p>Extraction and drying start the day you call. <span class="tbc">[CONFIRM]</span></p></article>
```

Shown now: 

```html
      <article><h3>Open 24 hours</h3><p>Water does not wait for office hours. Call at any time, on any day of the week.</p></article>
      <article><h3>Moisture readings</h3><p>Floors, walls and cabinets are measured, not judged by touch, so drying ends when the readings say so.</p></article>
```

## Cost section

Hidden:

```html
<strong>These are not our prices.</strong> Our starting prices: <span class="tbc">[CONFIRM PRICES]</span></p>
```

Shown now: 

```html
<strong>These are not our prices.</strong> Call and describe the damage to talk about yours.</p>
```

## Insurance heading

Hidden:

```html
<h2>Insurance claim help and direct billing</h2>
```

Shown now: 

```html
<h2>Insurance claim help</h2>
```

## Insurance, end of "What your adjuster needs"

Hidden:

```html
        <p>Direct insurance billing <span class="tbc">[CONFIRM]</span></p>
```

Shown now: nothing

## Reviews section

Hidden:

```html
  <div class="wrap reviews">
    <div>
      <h2>Reviews from Scottsdale customers</h2>
      <div class="review-slot"><p class="tbc">[CONFIRM REVIEWS]</p><p>Real customer reviews go here, with first name, neighborhood and a link to the original.</p></div>
    </div>
    <div>
      <h3>Ask any restoration company these before you sign</h3>
      <ul class="asks">
        <li>Will I get the moisture readings in writing before walls are closed?</li>
        <li>Is the rebuild included, or do I need a second contractor?</li>
        <li>How is drying equipment charged, and for how many days?</li>
        <li>What is your Arizona license number, so I can look it up?</li>
      </ul>
    </div>
  </div>
</section>
```

Shown now: 

```html
  <div class="wrap reviews">
    <h2>Ask any restoration company these before you sign</h2>
    <ul class="asks">
      <li>Will I get the moisture readings in writing before walls are closed?</li>
      <li>Is the rebuild included, or do I need a second contractor?</li>
      <li>How is drying equipment charged, and for how many days?</li>
    </ul>
  </div>
</section>
```

## Footer contact list

Hidden:

```html
<li>License: <span class="tbc">[CONFIRM LICENSE]</span></li>
```

Shown now: nothing
