(() => {
  const contact = document.querySelector('#contact');
  const button = contact.querySelector('button');
  const status = contact.querySelector('[role=status]');
  const wrapper = contact.querySelector('#vbtEFWrapper-203855');
  button.hidden = false;

  button.addEventListener('click', () => {
    button.setAttribute('aria-disabled', 'true');
    status.textContent = 'Loading contact form…';

    // A downloaded script can still leave an empty form. Allow a late render.
    const observer = new MutationObserver(() => {
      if (!wrapper.querySelector('textarea, input:not([type=hidden]), iframe')) return;
      observer.disconnect();
      clearTimeout(timer);
      button.hidden = true;
      status.textContent = 'Contact form loaded.';
    });
    observer.observe(wrapper, { childList: true, subtree: true });
    const timer = setTimeout(() => {
      status.textContent = 'The form is taking longer than expected. You can email us instead.';
    }, 12000);

    const script = document.importNode(contact.querySelector('template').content, true);
    script.querySelector('script').addEventListener('error', () => {
      clearTimeout(timer);
      observer.disconnect();
      if (document.activeElement === button) contact.querySelector('a[href^="mailto:"]').focus();
      status.textContent = 'The form couldn’t load. Please use the email address above.';
      button.hidden = true;
    });
    contact.append(script);
  }, { once: true });
})();
