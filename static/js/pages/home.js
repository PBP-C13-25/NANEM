(() => {
  const landing = document.querySelector('.home-landing');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  if (!landing || reducedMotion.matches || !('IntersectionObserver' in window)) return;

  const hero = landing.querySelector('.home-hero');
  const cta = landing.querySelector('.home-cta');
  const lifecycle = new AbortController();
  const counters = new Map();
  const scoreDuration = 1050;
  let frameId = 0;
  let previousFrame = null;
  let heroVisible = false;
  let ctaVisible = false;

  const revealObserver = new IntersectionObserver((entries) => {
    for (const { target, isIntersecting } of entries) {
      if (isIntersecting) reveal(target);
    }
  }, { threshold: 0.15, rootMargin: '0px 0px -10% 0px' });

  function reveal(element) {
    element.classList.add('is-revealed');
    revealObserver.unobserve(element);
  }

  function finishCounter(score, counter) {
    score.textContent = counter.finalText;
    score.style.minInlineSize = '';
    counters.delete(score);
  }

  function updateScores(time) {
    frameId = 0;
    const delta = previousFrame === null ? 0 : time - previousFrame;
    previousFrame = time;

    for (const [score, counter] of counters) {
      counter.elapsed += delta;
      const fraction = Math.min(counter.elapsed / scoreDuration, 1);
      if (fraction === 1) {
        finishCounter(score, counter);
      } else {
        const value = Math.round(counter.value * (1 - (1 - fraction) ** 3));
        const text = `${value}%`;
        if (score.textContent !== text) score.textContent = text;
      }
    }
    syncScoreFrame();
  }

  function syncScoreFrame() {
    if (counters.size && !hero.classList.contains('is-paused')) {
      if (!frameId) frameId = window.requestAnimationFrame(updateScores);
    } else {
      window.cancelAnimationFrame(frameId);
      frameId = 0;
      previousFrame = null;
    }
  }

  function syncVisibility() {
    hero.classList.toggle('is-paused', document.hidden || !heroVisible);
    cta.classList.toggle('is-paused', document.hidden || !ctaVisible);
    syncScoreFrame();
  }

  const visibilityObserver = new IntersectionObserver((entries) => {
    for (const { target, isIntersecting, intersectionRatio } of entries) {
      const visible = isIntersecting && intersectionRatio > 0;
      if (target === hero) heroVisible = visible;
      else ctaVisible = visible;
    }
    syncVisibility();
  });

  const { signal } = lifecycle;

  hero.addEventListener('animationstart', (event) => {
    if (event.animationName !== 'home-example-in') return;
    const score = event.target.querySelector('.home-example__score');
    const finalText = score.textContent;
    const value = Number.parseInt(finalText, 10);
    if (!Number.isFinite(value)) return;

    score.style.minInlineSize = `${score.getBoundingClientRect().width}px`;
    counters.set(score, { value, finalText, elapsed: 0 });
    score.textContent = '0%';
    syncScoreFrame();
  }, { signal });

  landing.addEventListener('focusin', (event) => {
    const element = event.target.closest('[data-home-reveal]');
    if (element) reveal(element);
  }, { signal });

  document.addEventListener('visibilitychange', syncVisibility, { signal });
  reducedMotion.addEventListener('change', (event) => {
    if (!event.matches) return;
    landing.classList.remove('js-motion');
    lifecycle.abort();
    revealObserver.disconnect();
    visibilityObserver.disconnect();
    for (const [score, counter] of counters) finishCounter(score, counter);
    syncScoreFrame();
  }, { signal });

  for (const item of landing.querySelectorAll('[data-home-reveal]')) {
    revealObserver.observe(item);
  }

  visibilityObserver.observe(hero);
  visibilityObserver.observe(cta);
  syncVisibility();
  landing.classList.add('js-motion');
})();
