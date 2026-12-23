// Fades content in as it scrolls into view, on every page.
// Without this script, or with reduced motion switched on, everything is simply visible.
(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // Items that arrive one after another, then everything else inside a section.
  const groups = ['.proof .wrap > div', '.sec-head', '.case', '.svc article', '.be-copy > *', '.be-visual', '.steps li', '.direct', '#contactForm',
    '.pg-cards > *', '.quotes > *', '.vs > *', '.stats > *', '.faq > *', '.plain-steps > li', '.related > li',
    'main section:not(.hero):not(.pg-hero) .wrap > *'];
  const items = [];
  groups.forEach(sel => {
    let i = 0, parent = null;
    document.querySelectorAll(sel).forEach(el => {
      // Never fade a block whose parts already fade by themselves, or the reverse.
      if (el.closest('.reveal') || el.querySelector('.reveal')) return;
      if (el.parentElement !== parent) { parent = el.parentElement; i = 0; }
      el.classList.add('reveal');
      el.style.setProperty('--d', Math.min(i++, 5) * 90 + 'ms');
      items.push(el);
    });
  });
  const done = el => { el.classList.remove('reveal', 'in'); el.style.removeProperty('--d'); };
  // Whatever is on screen already stays put, so nothing blinks as the page opens.
  const onScreen = items.filter(el => { const r = el.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; });
  onScreen.forEach(done);
  let waiting = items.filter(el => el.classList.contains('reveal'));
  // Show everything from the top of the page down to just above the bottom edge of the screen,
  // so a fast scroll or a jump to a heading never leaves a gap behind.
  const show = () => {
    const line = innerHeight * .92;
    waiting = waiting.filter(el => {
      if (el.getBoundingClientRect().top >= line) return true;
      el.classList.add('in');
      setTimeout(done, 1300, el); // hand the element back to its normal hover effects
      return false;
    });
    if (!waiting.length) { removeEventListener('scroll', queue); removeEventListener('resize', queue); }
  };
  let queued = false;
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; show(); }); } };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  document.documentElement.classList.add('reveal-on');
})();
