'use strict';
const html = document.documentElement;
const header = document.querySelector('#header');
const theme = document.querySelector('#theme');
const menu = document.querySelector('#menu');
const nav = document.querySelector('#nav');
const routes = [...document.querySelectorAll('[data-lang]')];
const sections = [...document.querySelectorAll('main > section')];
const entries = [...nav.querySelectorAll('a')];

function syncTheme() {
  const light = html.dataset.theme === 'light';
  const label = light ? theme.dataset.dark : theme.dataset.light;
  theme.setAttribute('aria-label', label);
  theme.title = label;
  document.querySelector('meta[name="theme-color"]').content = light ? '#fcfcfd' : '#0d1113';
}
theme.addEventListener('click', () => {
  html.dataset.theme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  syncTheme();
  try { localStorage.setItem('rc-theme', html.dataset.theme); } catch {}
});
syncTheme();

function setMenu(open) {
  header.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.addEventListener('click', () => {
  const open = !header.classList.contains('open');
  setMenu(open);
  if (open) entries[0].focus({preventScroll:true});
});
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener('focusin', event => {
  if (!header.contains(event.target)) setMenu(false);
});
window.addEventListener('keydown', event => {
  if (event.key === 'Escape' && header.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
window.matchMedia('(max-width:50rem)').addEventListener('change',() => setMenu(false));

let current = '';
let queued = false;
function updateNavigation() {
  queued = false;
  const cutoff = Math.min(window.innerHeight * .33, 210);
  const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 4;
  const visible = sections.filter(s => s.getBoundingClientRect().top <= cutoff);
  const id = atEnd ? 'contact' : (visible.at(-1)?.id || 'home');
  header.classList.toggle('scrolled', window.scrollY > 26);
  if (id === current) return;
  current = id;
  for (const a of entries) {
    if (a.hash === '#' + id) a.setAttribute('aria-current', 'location');
    else a.removeAttribute('aria-current');
  }
  // Keep a deep link to the visible section when the visitor switches languages.
  for (const a of routes) a.hash = id === 'home' ? '' : id;
}
function scheduleUpdate() {
  if (!queued) requestAnimationFrame(updateNavigation);
  queued = true;
}
window.addEventListener('scroll', scheduleUpdate, {passive:true});
window.addEventListener('resize', scheduleUpdate);
window.addEventListener('pageshow', scheduleUpdate);
document.fonts.ready.then(scheduleUpdate);
updateNavigation();

const preview = document.querySelector('#preview');
const picture = preview.querySelector('img');
document.querySelectorAll('[data-demo]').forEach(control => {
  control.addEventListener('click', () => {
    picture.src = control.dataset.demo;
    picture.alt = control.dataset.title;
    preview.querySelector('strong').textContent = control.dataset.title;
    preview.showModal();
  });
});
preview.addEventListener('click', event => {
  if (event.target === preview) preview.close();
});
preview.addEventListener('close', () => picture.removeAttribute('src'));
