// Set this to the form handler URL once the business confirms where leads go.
const FORM_ENDPOINT = '';

const menuBtn = document.querySelector('.menu-btn');
const nav = document.getElementById('nav');
function setMenu(open) {
  nav.classList.toggle('open', open);
  menuBtn.setAttribute('aria-expanded', String(open));
}
menuBtn.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menuBtn.focus(); }
});

// Service links carry their service into the request form.
const requestForm = document.getElementById('request-form');
document.querySelectorAll('[data-service]').forEach((link) => {
  link.addEventListener('click', () => { requestForm.elements.service.value = link.dataset.service; });
});

// Pointing at a cause highlights its number on the house.
document.querySelectorAll('[data-cause]').forEach((row) => {
  const pin = document.querySelector(`[data-pin="${row.dataset.cause}"]`);
  row.addEventListener('mouseenter', () => pin.classList.add('on'));
  row.addEventListener('mouseleave', () => pin.classList.remove('on'));
});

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
      say('Please add your name, phone, 5-digit ZIP and the service you need.');
      firstBad.focus();
      return;
    }
    if (!FORM_ENDPOINT) {
      say('This form is not connected yet, so nothing was sent. Please call instead.');
      return;
    }
    button.disabled = true;
    say('Sending…', true);
    try {
      const res = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) });
      if (!res.ok) throw new Error(res.status);
      form.reset();
      say('Request sent. If water is still running, please call as well.', true);
    } catch {
      say('Your request did not go through. Please call instead.');
    } finally {
      button.disabled = false;
    }
  });
});
