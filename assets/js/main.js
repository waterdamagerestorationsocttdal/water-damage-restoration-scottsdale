// Requests are emailed through formsubmit.co. The first request triggers an
// activation email to this address, and nothing is delivered until it is confirmed.
const FORM_ENDPOINT = 'https://formsubmit.co/ajax/waterdamagerestorationsocttdal@gmail.com';

const menuBtn = document.querySelector('.menu-btn');
const nav = document.getElementById('nav');
function setMenu(open) {
  nav.classList.toggle('open', open);
  menuBtn.setAttribute('aria-expanded', String(open));
}
menuBtn.addEventListener('click', () => setMenu(!nav.classList.contains('open')));

const drops = [...nav.querySelectorAll('.drop')];
const wideNav = window.matchMedia('(min-width:961px)');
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
