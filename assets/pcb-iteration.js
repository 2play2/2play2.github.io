(() => {
  const figure = document.querySelector('[data-pcb-iteration]');
  if (!figure) return;
  const diagram = figure.querySelector('.pcb-iter-diagram');
  const update = () => {
    const revised = figure.querySelector('input[name="pcb-design"]:checked').value === 'revised';
    figure.classList.toggle('is-revised', revised);
    diagram.setAttribute('aria-label', revised ? 'Top view of all thirteen components with the original spreader over U3 and a second spreader over the two U2 microcontrollers.' : 'Top view of all thirteen components with the original heat spreader over U3.');
    figure.querySelector('[data-u3]').textContent = revised ? '73.11°C' : '73.38°C';
    figure.querySelector('[data-u2]').textContent = revised ? '62.92°C' : '100.13°C';
    figure.querySelector('[data-status]').textContent = revised ? '18.14°C below limit' : '19.07°C above limit';
    figure.querySelector('[data-path-note]').textContent = revised ? 'The new spreader gives both U2 microcontrollers a direct heat-transfer path to the enclosure.' : 'The original design removes heat directly from the U3 region.';
  };
  figure.addEventListener('change', update);
  update();
})();
