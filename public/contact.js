const draft = document.querySelector('#contact');
const message = draft.querySelector('textarea');
const statusLine = draft.querySelector('output');
const copy = draft.querySelector('button[type=button]');

// Keep the textarea unnamed and the controls non-submitting even without JS.
draft.addEventListener('submit', event => event.preventDefault());
draft.querySelectorAll('button').forEach(button => { button.hidden = false; });

function clearStatus() {
  statusLine.textContent = '';
  message.setCustomValidity('');
}
message.addEventListener('input', clearStatus);
draft.addEventListener('reset', () => {
  clearStatus();
  message.focus();
});

copy.addEventListener('click', async () => {
  const text = message.value;
  if (!text.trim()) {
    message.setCustomValidity('Write a message before copying.');
    message.reportValidity();
    return;
  }
  try {
    await navigator.clipboard.writeText(text);
    if (message.value === text) statusLine.textContent = 'Copied to your clipboard. Nothing has been sent.';
  } catch {
    if (message.value !== text) return;
    message.focus();
    message.select();
    statusLine.textContent = 'Use your device’s Copy command on the selected text. Nothing has been sent.';
  }
});
