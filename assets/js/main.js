// Requests are emailed through formsubmit.co. The first request triggers an
// activation email to this address, and nothing is delivered until it is confirmed.
const FORM_ENDPOINT = 'https://formsubmit.co/ajax/waterdamagerestorationsocttdal@gmail.com';

const menuBtn = document.querySelector('.menu-btn');
const nav = document.getElementById('nav');
const header = document.querySelector('.header');
function setMenu(open) {
  nav.classList.toggle('open', open);
  header.classList.toggle('menu-open', open);
  document.documentElement.style.overflow = open ? 'hidden' : '';
  menuBtn.setAttribute('aria-expanded', String(open));
}
menuBtn.addEventListener('click', () => setMenu(!nav.classList.contains('open')));

const drops = [...nav.querySelectorAll('.drop')];
const wideNav = window.matchMedia('(min-width:1100px)');
wideNav.addEventListener('change', () => { closeDrops(); setMenu(false); });
function setDrop(drop, open) {
  drop.classList.toggle('open', open);
  drop.querySelector('button').setAttribute('aria-expanded', String(open));
}
function closeDrops(except) {
  drops.forEach((drop) => { if (drop !== except) setDrop(drop, false); });
}
drops.forEach((drop) => {
  let hovering = false;
  drop.addEventListener('pointerenter', (e) => {
    if (e.pointerType !== 'mouse' || !wideNav.matches) return;
    hovering = true;
    closeDrops(drop);
    setDrop(drop, true);
  });
  drop.addEventListener('pointerleave', () => {
    if (hovering) setDrop(drop, false);
    hovering = false;
  });
  drop.querySelector('button').addEventListener('click', (e) => {
    // A mouse click on a menu that hovering already opened must not close it.
    const open = (hovering && e.detail > 0) || !drop.classList.contains('open');
    closeDrops(drop);
    setDrop(drop, open);
  });
  drop.addEventListener('focusout', (e) => {
    if (wideNav.matches && e.relatedTarget && !drop.contains(e.relatedTarget)) setDrop(drop, false);
  });
});

nav.addEventListener('click', (e) => {
  if (e.target.closest('a')) { closeDrops(); setMenu(false); }
});
document.addEventListener('click', (e) => { if (!e.target.closest('.drop')) closeDrops(); });
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  const openDrop = drops.find((drop) => drop.classList.contains('open'));
  if (openDrop) {
    if (openDrop.contains(document.activeElement)) openDrop.querySelector('button').focus();
    closeDrops();
  } else if (nav.classList.contains('open')) {
    setMenu(false);
    menuBtn.focus();
  }
});

// Pointing at a cause highlights its number on the house.
document.querySelectorAll('[data-cause]').forEach((row) => {
  const pin = document.querySelector(`[data-pin="${row.dataset.cause}"]`);
  row.addEventListener('mouseenter', () => pin.classList.add('on'));
  row.addEventListener('mouseleave', () => pin.classList.remove('on'));
});

// Service pages: the card on the process photo follows the open step.
const stepCard = document.querySelector('.step-card');
if (stepCard) {
  const steps = [...document.querySelectorAll('.steps-list details')];
  steps.forEach((step, i) => step.addEventListener('toggle', () => {
    if (!step.open) return;
    stepCard.querySelector('small').textContent = `Step ${i + 1} of ${steps.length}: you get`;
    stepCard.querySelector('strong').textContent = step.dataset.get;
    stepCard.querySelector('i').style.width = `${((i + 1) / steps.length) * 100}%`;
  }));
}

/* ---------- Motion ---------- */
const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const finePointer = window.matchMedia('(min-width:1024px) and (pointer: fine)').matches;
const clamp = (n, min, max) => Math.min(max, Math.max(min, n));

// Wraps every word so that it can rise from behind its own line.
function splitWords(el) {
  let count = 0;
  const walk = (node) => [...node.childNodes].forEach((child) => {
    if (child.nodeType === Node.ELEMENT_NODE) { walk(child); return; }
    if (child.nodeType !== Node.TEXT_NODE || !child.textContent.trim()) return;
    const parts = document.createDocumentFragment();
    child.textContent.split(/(\s+)/).forEach((part) => {
      if (!part) return;
      if (!part.trim()) { parts.append(' '); return; }
      const word = document.createElement('span');
      word.className = 'w';
      const inner = document.createElement('span');
      inner.style.setProperty('--i', count++);
      inner.textContent = part;
      word.append(inner);
      parts.append(word);
    });
    child.replaceWith(parts);
  });
  walk(el);
}

if (!calm) {
  const belowScreen = (el) => el.getBoundingClientRect().top > window.innerHeight * 0.9;
  // [what to watch, class while waiting, class that plays the effect]
  const seen = new IntersectionObserver((entries) => entries.forEach(({ target, isIntersecting }) => {
    if (!isIntersecting) return;
    seen.unobserve(target);
    target.classList.replace(`wait${target.dataset.fx}`, `in${target.dataset.fx}`);
  }), { rootMargin: '0px 0px -13% 0px' });
  const reveal = (el, fx = '') => {
    if (!belowScreen(el)) return;
    el.dataset.fx = fx;
    el.classList.add(`wait${fx}`);
    seen.observe(el);
  };

  document.querySelectorAll('main .section h2, main .callband h2').forEach((h) => {
    if (h.closest('.card-form') || !belowScreen(h)) return;
    splitWords(h);
    reveal(h, '-words');
  });
  document.querySelectorAll('.services, .links, .why, .cards4, .cover, .proof, .rel, .places, .zips, .causes, .steps, .asks, .probs ol, .facts dl').forEach((group) => {
    [...group.children].forEach((el, i) => { el.style.setProperty('--i', i % 4); reveal(el); });
  });
  document.querySelectorAll('.eyebrow, .intro > p, .split > div:not(.shot) > :not(h2, .eyebrow, .first), .callband .say, .callband .btn, .callband .contact, .callband .card-form, .cutaway, .table-wrap, .source, .own-price, .proc-media, .review-slot, .qa, .steps-list, .case > div:not(.shot), .faq > div > p, .faq .btn, .pick').forEach((el) => {
    if (!el.closest('.page-hero, .wait')) reveal(el);
  });
  document.querySelectorAll('.shot').forEach((el) => reveal(el, '-mask'));
  document.querySelectorAll('.map').forEach((el) => reveal(el, '-map'));
  document.querySelectorAll('main .split .first').forEach((el) => {
    splitWords(el);
    el.classList.add('scrub');
  });
  // Tabbing to something that has not appeared yet shows it at once.
  document.addEventListener('focusin', (e) => {
    for (let el = e.target; el; el = el.parentElement) {
      if (el.dataset.fx !== undefined) el.classList.remove(`wait${el.dataset.fx}`);
    }
  });
}

// One scroll loop drives the header, progress line, parallax and step rails.
const progress = document.querySelector('.progress i');
const heroSection = document.querySelector('.hero, .page-hero');
const heroArt = heroSection?.querySelector('.hero-art');
const heroCopy = heroSection?.querySelector('.wrap');
const parallax = [...document.querySelectorAll('[data-parallax]')];
const scrubs = [...document.querySelectorAll('.scrub')].map((el) => [el, [...el.querySelectorAll('.w')]]);
const railList = document.querySelector('.probs ol');
const railRows = railList ? [...railList.children] : [];
const rail = document.createElement('li');
rail.className = 'rail';
rail.setAttribute('aria-hidden', 'true');
railList?.append(rail);

function onScroll() {
  const y = window.scrollY;
  const vh = window.innerHeight;
  header.classList.toggle('scrolled', y > 24);
  progress.style.transform = `scaleX(${clamp(y / (document.documentElement.scrollHeight - vh || 1), 0, 1)})`;
  if (railList) {
    const box = railList.getBoundingClientRect();
    rail.style.transform = `scaleY(${clamp((vh * 0.6 - box.top) / box.height, 0, 1)})`;
    railRows.forEach((row) => {
      const r = row.getBoundingClientRect();
      row.classList.toggle('active', r.top < vh * 0.62 && r.bottom > vh * 0.62);
    });
  }
  if (calm) return;
  if (heroSection && y < heroSection.offsetHeight) {
    const t = y / heroSection.offsetHeight;
    if (heroArt) heroArt.style.transform = `translateY(${t * 18}%)`;
    heroCopy.style.transform = `translateY(${t * -60}px)`;
    heroCopy.style.opacity = 1 - t * 0.85;
  }
  parallax.forEach((el) => {
    const box = el.parentElement.getBoundingClientRect();
    if (box.bottom < 0 || box.top > vh) return;
    el.style.transform = `translateY(${-10 * clamp((vh - box.top) / (vh + box.height), 0, 1)}%)`;
  });
  scrubs.forEach(([el, words]) => {
    const t = clamp((vh * 0.9 - el.getBoundingClientRect().top) / (vh * 0.42), 0, 1);
    words.forEach((word, i) => word.classList.toggle('lit', i < t * words.length));
  });
}
let queued = false;
const queueScroll = () => {
  if (queued) return;
  queued = true;
  requestAnimationFrame(() => { queued = false; onScroll(); });
};
window.addEventListener('scroll', queueScroll, { passive: true });
window.addEventListener('resize', queueScroll);
onScroll();

// Cards tilt a little toward the mouse, and main buttons follow it.
if (finePointer && !calm) {
  document.querySelectorAll('.svc').forEach((card) => {
    card.addEventListener('mousemove', (e) => {
      const box = card.getBoundingClientRect();
      card.style.setProperty('--ry', `${((e.clientX - box.left) / box.width - 0.5) * 5}deg`);
      card.style.setProperty('--rx', `${((e.clientY - box.top) / box.height - 0.5) * -5}deg`);
    });
    card.addEventListener('mouseleave', () => {
      card.style.setProperty('--ry', '0deg');
      card.style.setProperty('--rx', '0deg');
    });
  });
  document.querySelectorAll('main .btn[href^="tel:"], .header-call').forEach((btn) => {
    let x = 0;
    let y = 0;
    btn.addEventListener('mousemove', (e) => {
      const box = btn.getBoundingClientRect();
      x = (e.clientX - (box.left - x + box.width / 2)) * 0.18;
      y = (e.clientY - (box.top - y + box.height / 2)) * 0.28;
      btn.style.translate = `${x}px ${y}px`;
    });
    btn.addEventListener('mouseleave', () => {
      x = 0;
      y = 0;
      btn.animate([{ translate: btn.style.translate }, { translate: '0 0' }], { duration: 500, easing: 'cubic-bezier(.23,1,.32,1)' });
      btn.style.translate = '';
    });
  });
}

// Before and after slider. The line moves once by itself to show it can be dragged.
document.querySelectorAll('.ba').forEach((ba) => {
  const range = ba.querySelector('input');
  const set = (value) => ba.style.setProperty('--pos', `${value}%`);
  let touched = false;
  range.addEventListener('input', () => { touched = true; set(range.value); });
  if (calm) return;
  const stops = [[0, 50], [700, 32], [1600, 64], [2300, 50]];
  new IntersectionObserver(([entry], io) => {
    if (!entry.isIntersecting) return;
    io.disconnect();
    let start;
    const move = (now) => {
      start ??= now;
      const t = now - start;
      if (touched) return;
      const i = stops.findIndex(([at]) => at > t);
      if (i < 1) { set(50); return; }
      const [[t0, v0], [t1, v1]] = [stops[i - 1], stops[i]];
      const p = (t - t0) / (t1 - t0);
      set(v0 + (v1 - v0) * (p < 0.5 ? 2 * p * p : 1 - 2 * (1 - p) ** 2));
      requestAnimationFrame(move);
    };
    requestAnimationFrame(move);
  }, { threshold: 0.6 }).observe(ba);
});

// Moving place names slow down under the mouse and can be paused.
const marquee = document.querySelector('.marquee');
if (marquee) {
  const speed = (rate) => marquee.getAnimations({ subtree: true }).forEach((a) => a.updatePlaybackRate(rate));
  marquee.addEventListener('mouseenter', () => speed(0.2));
  marquee.addEventListener('mouseleave', () => speed(1));
  document.querySelector('.pause').addEventListener('click', (e) => {
    const off = marquee.classList.toggle('off');
    e.currentTarget.setAttribute('aria-pressed', String(off));
  });
}

// The phone call bar steps aside while another call button is on screen.
const callbar = document.querySelector('.callbar');
const callsInView = new Set();
const callWatch = new IntersectionObserver((entries) => {
  entries.forEach((e) => callsInView[e.isIntersecting ? 'add' : 'delete'](e.target));
  callbar.classList.toggle('away', callsInView.size > 0);
}, { threshold: 0.95, rootMargin: '-72px 0px 0px 0px' });
document.querySelectorAll('main .btn[href^="tel:"], main .card-form .btn').forEach((el) => callWatch.observe(el));

// The desktop call pill never covers a form that is being filled in.
const callFloat = document.querySelector('.call-float');
const formsInView = new Set();
const formWatch = new IntersectionObserver((entries) => {
  entries.forEach((e) => formsInView[e.isIntersecting ? 'add' : 'delete'](e.target));
  callFloat.classList.toggle('away', formsInView.size > 0);
}, { rootMargin: '-30% 0px -20% 0px' });
document.querySelectorAll('.js-form').forEach((form) => formWatch.observe(form));

document.querySelectorAll('.js-form').forEach((form) => {
  const status = form.querySelector('.form-status');
  const button = form.querySelector('button');
  const say = (text, ok = false) => { status.textContent = text; status.classList.toggle('ok', ok); };

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fields = [...form.elements].filter((el) => el.name);
    fields.forEach((el) => el.setAttribute('aria-invalid', String(!el.checkValidity())));
    const firstBad = fields.find((el) => !el.checkValidity());
    if (firstBad) {
      say('Please add your name, phone and 5-digit ZIP.');
      firstBad.focus();
      return;
    }
    button.disabled = true;
    say('Sending…', true);
    try {
      const res = await fetch(FORM_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ _subject: 'New website request', _template: 'table', ...Object.fromEntries(new FormData(form)) }),
      });
      // The service can answer 200 and still report a failure in the body.
      const result = await res.json();
      if (!res.ok || String(result.success) !== 'true') throw new Error(result.message || res.status);
      form.reset();
      say('Request sent. If water is still running, please call as well.', true);
    } catch {
      say('Your request did not go through. Please call instead.');
    } finally {
      button.disabled = false;
    }
  });
});
