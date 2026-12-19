const activity = document.querySelector('.activity');
if (activity) {
  const boxes = Array.from(activity.querySelectorAll('input'));
  const reset = activity.querySelector('button');
  const showProgress = () => {
    const count = boxes.filter(box => box.checked).length;
    activity.querySelector('output').textContent = count === boxes.length
      ? 'Done for today. Ask what they’d like to show you next time.'
      : count + ' of ' + boxes.length + ' steps tried';
  };
  activity.addEventListener('change', showProgress);
  reset.hidden = false;
  reset.addEventListener('click', () => {
    boxes.forEach(box => { box.checked = false; });
    showProgress();
    boxes[0].focus();
  });
  showProgress();
} else {
  document.querySelectorAll('blockquote').forEach((item, index) => {
    const button = document.createElement('button');
    button.type = 'button';
    const label = item.dataset?.label || (document.querySelectorAll('blockquote').length === 1
      ? 'Copy note for parents' : 'Copy week ' + (index + 1) + ' text');
    button.textContent = label;
    button.setAttribute('aria-live', 'polite');
    let manual;
    let timer;
    button.addEventListener('click', async () => {
      clearTimeout(timer);
      try {
        await navigator.clipboard.writeText(item.innerText);
        button.textContent = 'Copied';
      } catch {
        if (!manual) {
          manual = document.createElement('textarea');
          manual.readOnly = true;
          manual.rows = 5;
          manual.setAttribute('aria-label', label + ' manually');
          button.after(manual);
        }
        manual.value = item.innerText;
        manual.focus();
        manual.select();
        button.textContent = 'Copy blocked. Use your device’s Copy command.';
        return;
      }
      manual?.remove();
      manual = null;
      timer = setTimeout(() => { button.textContent = label; }, 3500);
    });
    item.after(button);
  });
}
