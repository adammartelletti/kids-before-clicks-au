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
} else if (navigator.clipboard) {
  document.querySelectorAll('blockquote').forEach((item, index) => {
    const button = document.createElement('button');
    button.type = 'button';
    const label = item.dataset?.label || (document.querySelectorAll('blockquote').length === 1
      ? 'Copy note for parents' : 'Copy week ' + (index + 1) + ' text');
    button.textContent = label;
    button.setAttribute('aria-live', 'polite');
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(item.innerText);
        button.textContent = 'Copied';
      } catch {
        button.textContent = 'Select and copy the text above';
      }
      setTimeout(() => { button.textContent = label; }, 3500);
    });
    item.after(button);
  });
}
