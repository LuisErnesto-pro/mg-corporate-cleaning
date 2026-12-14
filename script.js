document.getElementById('year').textContent = new Date().getFullYear();

const toggle = document.querySelector('.menu-toggle');
const nav = document.getElementById('nav');
toggle.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', open);
});
nav.addEventListener('click', e => {
  if (e.target.tagName === 'A') nav.classList.remove('open');
});

// Quote form: sends straight to TO_EMAIL through FormSubmit (free, no account).
// The very first submission sends a one-time "Activate form" email to TO_EMAIL:
// click it, and every quote request after that lands in your inbox automatically.
// If delivery ever fails, the visitor's email app opens with the request ready to send.
const TO_EMAIL = 'info@mgcorporatecleaning.com';
const quoteForm = document.getElementById('quote-form');
quoteForm.addEventListener('submit', async e => {
  e.preventDefault();
  const f = e.target, note = document.getElementById('form-note'), btn = f.querySelector('button[type=submit]');
  if (!f.name.value.trim() || f.phone.value.replace(/\D/g, '').length < 10) {
    note.textContent = 'Please enter your name and a valid phone number.';
    note.className = 'form-note error';
    return;
  }
  if (f._honey.value) return; // spam bot
  const data = {
    Name: f.name.value.trim(),
    Company: f.company.value.trim(),
    Phone: f.phone.value.trim(),
    Email: f.email.value.trim(),
    'Facility type': f.facility.value,
    'Details': f.message.value.trim(),
    _subject: `Free quote request from ${f.name.value.trim()}`,
    _template: 'table',
    _captcha: 'false'
  };
  if (data.Email) data._replyto = data.Email;
  btn.disabled = true;
  note.textContent = 'Sending your request...';
  note.className = 'form-note';
  try {
    const res = await fetch(`https://formsubmit.co/ajax/${TO_EMAIL}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(data)
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok || String(out.success) !== 'true') throw new Error(out.message || res.status);
    quoteForm.innerHTML = '<p class="form-note" role="status" style="font-size:1.15rem">Thank you! Your request was sent. We will be in touch soon to set up your free walkthrough.</p>';
  } catch (err) {
    const body = Object.entries(data).filter(([k]) => !k.startsWith('_')).map(([k, v]) => `${k}: ${v}`).join('\n');
    location.href = `mailto:${TO_EMAIL}?subject=${encodeURIComponent(data._subject)}&body=${encodeURIComponent(body)}`;
    note.textContent = 'Your email app should open with your request ready. Just press send.';
    note.className = 'form-note';
    btn.disabled = false;
  }
});

// ---- Reviews ----
(function () {
  const grid = document.getElementById('reviews-grid');
  if (!grid || typeof REVIEWS === 'undefined') return;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  if (REVIEWS.length) {
    grid.innerHTML = REVIEWS.map(r => `
      <figure class="review">
        <div class="review-stars" aria-label="${r.rating} out of 5 stars">${'★'.repeat(r.rating)}${'☆'.repeat(5 - r.rating)}</div>
        <blockquote>“${esc(r.text)}”</blockquote>
        <figcaption><strong>${esc(r.name)}</strong>${r.company ? ', ' + esc(r.company) : ''}</figcaption>
      </figure>`).join('');
  } else {
    grid.innerHTML = [1, 2, 3].map(() => `
      <figure class="review review-empty">
        <div class="review-stars">☆☆☆☆☆</div>
        <blockquote>Your review could be here.</blockquote>
        <figcaption><a href="review.html">Share your experience</a></figcaption>
      </figure>`).join('');
  }
})();
