// Card hover, on every page: tells the CSS where the mouse is, so the soft glow can follow it.
(function () {
  if (!matchMedia('(hover: hover)').matches) return;
  const cards = '.pg-cards article,.quote,.stats div,.vs article,.faq details,.related a';
  addEventListener('pointermove', e => {
    const card = e.target.closest && e.target.closest(cards);
    if (!card) return;
    const r = card.getBoundingClientRect();
    card.style.setProperty('--mx', e.clientX - r.left + 'px');
    card.style.setProperty('--my', e.clientY - r.top + 'px');
  }, { passive: true });
})();
