document.getElementById('year').textContent = new Date().getFullYear();

const LANG = document.documentElement.lang === 'es' ? 'es' : 'en';
const MSG = {
  en: {
    quoteInvalid: 'Please enter your name and a valid phone number.',
    sending: 'Sending your request...',
    quoteThanks: 'Thank you! Your request was sent. We will be in touch soon to set up your free walkthrough.',
    quoteMail: 'Your email app should open with your request ready. Just press send.',
    quoteSubject: n => `Free quote request from ${n}`,
    reviewInvalid: 'Please choose a star rating and fill in your name and review.',
    reviewSending: 'Sending your review...',
    reviewThanks: 'Thank you! Your review was sent. We really appreciate you taking the time.',
    reviewMail: 'Your email app should open with your review ready. Just press send. Thank you!',
    emptyReview: 'Your review could be here.',
    emptyLink: 'Share your experience'
  },
  es: {
    quoteInvalid: 'Escriba su nombre y un número de teléfono válido.',
    sending: 'Enviando su solicitud...',
    quoteThanks: '¡Gracias! Su solicitud fue enviada. Nos comunicaremos pronto para agendar su visita gratuita.',
    quoteMail: 'Su aplicación de correo se abrirá con la solicitud lista. Solo presione enviar.',
    quoteSubject: n => `Solicitud de cotización (español) de ${n}`,
    reviewInvalid: 'Elija una calificación y escriba su nombre y su reseña.',
    reviewSending: 'Enviando su reseña...',
    reviewThanks: '¡Gracias! Su reseña fue enviada. Apreciamos mucho su tiempo.',
    reviewMail: 'Su aplicación de correo se abrirá con la reseña lista. Solo presione enviar. ¡Gracias!',
    emptyReview: 'Su reseña podría estar aquí.',
    emptyLink: 'Comparta su experiencia'
  }
}[LANG];

const toggle = document.querySelector('.menu-toggle');
const nav = document.getElementById('nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });
  nav.addEventListener('click', e => {
    if (e.target.tagName === 'A') nav.classList.remove('open');
  });
}

// Forms send straight to TO_EMAIL through FormSubmit (free, no account).
// The very first submission sends a one-time "Activate form" email to TO_EMAIL:
// click it, and every submission after that lands in your inbox automatically.
// If delivery ever fails, the visitor's email app opens with the message ready to send.
const TO_EMAIL = 'info@mgcorporatecleaning.com';

async function send(form, data, note, thanks, mailMsg) {
  const btn = form.querySelector('button[type=submit]');
  btn.disabled = true;
  try {
    const res = await fetch(`https://formsubmit.co/ajax/${TO_EMAIL}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(data)
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok || String(out.success) !== 'true') throw new Error(out.message || res.status);
    form.innerHTML = `<p class="form-note" role="status" style="font-size:1.15rem">${thanks}</p>`;
  } catch (err) {
    const body = Object.entries(data).filter(([k]) => !k.startsWith('_')).map(([k, v]) => `${k}: ${v}`).join('\n');
    location.href = `mailto:${TO_EMAIL}?subject=${encodeURIComponent(data._subject)}&body=${encodeURIComponent(body)}`;
    note.textContent = mailMsg;
    note.className = 'form-note';
    btn.disabled = false;
  }
}

const quoteForm = document.getElementById('quote-form');
if (quoteForm) quoteForm.addEventListener('submit', e => {
  e.preventDefault();
  const f = e.target, note = document.getElementById('form-note');
  if (!f.name.value.trim() || f.phone.value.replace(/\D/g, '').length < 10) {
    note.textContent = MSG.quoteInvalid;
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
    City: f.city ? f.city.value.trim() : '',
    Details: f.message.value.trim(),
    Language: LANG === 'es' ? 'Spanish' : 'English',
    Page: location.pathname,
    _subject: MSG.quoteSubject(f.name.value.trim()),
    _template: 'table',
    _captcha: 'false'
  };
  if (data.Email) data._replyto = data.Email;
  note.textContent = MSG.sending;
  note.className = 'form-note';
  send(f, data, note, MSG.quoteThanks, MSG.quoteMail);
});

const reviewForm = document.getElementById('review-form');
if (reviewForm) reviewForm.addEventListener('submit', e => {
  e.preventDefault();
  const f = e.target, note = document.getElementById('review-note');
  const rating = f.rating.value;
  if (!rating || !f.name.value.trim() || !f.text.value.trim()) {
    note.textContent = MSG.reviewInvalid;
    note.className = 'form-note error';
    return;
  }
  if (f._honey.value) return; // spam bot
  const data = {
    Rating: `${rating}/5`,
    Name: f.name.value.trim(),
    Company: f.company.value.trim(),
    'OK to publish on website': f.permission.checked ? 'YES' : 'NO',
    Review: f.text.value.trim(),
    Language: LANG === 'es' ? 'Spanish' : 'English',
    _subject: `New ${rating}-star review from ${f.name.value.trim()}`,
    _template: 'table',
    _captcha: 'false'
  };
  note.textContent = MSG.reviewSending;
  note.className = 'form-note';
  send(f, data, note, MSG.reviewThanks, MSG.reviewMail);
});

// ---- Reviews (home page) ----
(function () {
  const grid = document.getElementById('reviews-grid');
  if (!grid || typeof REVIEWS === 'undefined') return;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  if (REVIEWS.length) {
    grid.innerHTML = REVIEWS.map(r => `
      <figure class="review">
        <div class="review-stars" aria-label="${r.rating}/5">${'★'.repeat(r.rating)}${'☆'.repeat(5 - r.rating)}</div>
        <blockquote>“${esc(r.text)}”</blockquote>
        <figcaption><strong>${esc(r.name)}</strong>${r.company ? ', ' + esc(r.company) : ''}</figcaption>
      </figure>`).join('');
  } else {
    grid.innerHTML = [1, 2, 3].map(() => `
      <figure class="review review-empty">
        <div class="review-stars">☆☆☆☆☆</div>
        <blockquote>${MSG.emptyReview}</blockquote>
        <figcaption><a href="review.html">${MSG.emptyLink}</a></figcaption>
      </figure>`).join('');
  }
})();

// ---- Building-type switcher (home page) ----
(function () {
  const tabs = [...document.querySelectorAll('.show-tab')];
  if (!tabs.length) return;
  const select = tab => {
    tabs.forEach(t => {
      const on = t === tab;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).classList.toggle('is-active', on);
    });
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', e => {
      const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      e.preventDefault();
      const next = tabs[(i + d + tabs.length) % tabs.length];
      select(next); next.focus();
    });
  });
})();

// ---- Hero background follows "Type of facility" in the quote form ----
(function () {
  const sel = document.querySelector('#quote-form select[name=facility]');
  const hero = document.querySelector('.hero');
  if (!sel || !hero) return;
  const scenes = [...hero.querySelectorAll('.hero-scene')];
  const tabs = [...document.querySelectorAll('.show-tab')];
  sel.addEventListener('change', () => {
    const n = sel.selectedIndex - 1; // first option is "Choose one"
    const has = n >= 0 && n < scenes.length;
    scenes.forEach((s, i) => s.classList.toggle('is-on', has && i === n));
    hero.classList.toggle('scene-on', has);
    if (has && tabs[n]) tabs[n].click(); // keep the "Who we serve" switcher in step
  });
})();
