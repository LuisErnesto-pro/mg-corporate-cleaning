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

// Quote form: opens the visitor's email app with the details pre-filled.
// Replace with a form service (Formspree, Netlify Forms, etc.) for real submissions.
const TO_EMAIL = 'info@mgcorporatecleaning.com';
document.getElementById('quote-form').addEventListener('submit', e => {
  e.preventDefault();
  const f = e.target, note = document.getElementById('form-note');
  if (!f.name.value.trim() || f.phone.value.replace(/\D/g, '').length < 10) {
    note.textContent = 'Please enter your name and a valid phone number.';
    note.className = 'form-note error';
    return;
  }
  const body = [
    `Name: ${f.name.value}`, `Phone: ${f.phone.value}`,
    `Email: ${f.email.value}`, '', f.message.value
  ].join('\n');
  location.href = `mailto:${TO_EMAIL}?subject=${encodeURIComponent('Free quote request from ' + f.name.value)}&body=${encodeURIComponent(body)}`;
  note.textContent = 'Thanks! Your email app should open with your request ready to send.';
  note.className = 'form-note';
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
