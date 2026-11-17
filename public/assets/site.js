// Menu mobile
const t = document.querySelector('.menu-toggle');
const n = document.getElementById('nav');
if (t && n) t.addEventListener('click', () => {
  const o = n.classList.toggle('open');
  t.setAttribute('aria-expanded', o);
  t.textContent = o ? 'Fermer' : 'Menu';
});

// Filtres des actualités
const fb = document.querySelectorAll('.filtres button');
fb.forEach(b => b.addEventListener('click', () => {
  fb.forEach(x => x.setAttribute('aria-pressed', x === b));
  const f = b.dataset.f;
  document.querySelectorAll('.grille-actus .carte').forEach(c => {
    c.hidden = !(f === 'tout' || c.dataset.cat === f);
  });
}));
