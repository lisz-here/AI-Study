(() => {
  const toolbar = document.querySelector('.course-toolbar');
  if (!toolbar) return;
  const buttons = [...toolbar.querySelectorAll('[data-course-filter]')];
  const cards = [...document.querySelectorAll('[data-course-stage]')];
  toolbar.hidden = false;
  for (const button of buttons) button.addEventListener('click', () => {
    const selected = button.dataset.courseFilter;
    for (const item of buttons) item.setAttribute('aria-pressed', String(item === button));
    let count = 0;
    for (const card of cards) {
      card.hidden = selected !== 'all' && card.dataset.courseStage !== selected;
      if (!card.hidden) count++;
    }
    toolbar.querySelector('.course-count').textContent = `共 ${count} 门课程`;
  });
})();
