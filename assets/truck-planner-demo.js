(() => {
  const root = document.querySelector('[data-truck-planner]');
  if (!root) return;
  const input = root.querySelector('input');
  const poses = Array.from(root.querySelectorAll('[data-primitive-pose]'));
  const paths = Array.from(root.querySelectorAll('[data-primitive]'));
  function update() {
    const index = Number(input.value);
    poses.forEach((pose, i) => {
      pose.toggleAttribute('hidden', i !== index);
      pose.style.display = i === index ? '' : 'none';
    });
    paths.forEach((path, i) => path.classList.toggle('selected', i === index));
    const data = poses[index].dataset;
    root.querySelector('[data-steering-angle]').textContent = (Number(data.angle)>0 ? '+' : '') + data.angle + '°';
    root.querySelector('[data-hitch-angle]').textContent = 'Articulation: ' + data.articulation + '°';
    root.querySelector('[data-steering-status]').textContent = data.status;
    root.querySelector('[data-steering-status]').classList.toggle('rejected', poses[index].classList.contains('rejected'));
    input.setAttribute('aria-valuetext', data.angle + ' degrees, ' + data.status);
  }
  input.addEventListener('input', update);
  update();
})();
