(() => {
  const contact = document.querySelector('#contact');
  const button = contact.querySelector('button');
  const status = contact.querySelector('[role=status]');
  const wrapper = contact.querySelector('#vbtEFWrapper-203855');
  // Mirror the Lite JS validation state without changing its submission rules.
  function labelForm(form) {
    const title = form.querySelector('h1');
    if (title) {
      const heading = document.createElement('h3');
      heading.id = title.id || 'enquiry-form-title';
      heading.tabIndex = -1;
      heading.append(...title.childNodes);
      title.replaceWith(heading);
      form.setAttribute('aria-labelledby', heading.id);
      if (document.activeElement === button) heading.focus();
    }
    for (const field of form.querySelectorAll('input.required:not([type=hidden]), textarea.required')) {
      field.setAttribute('aria-required', 'true');
      field.setAttribute('aria-invalid', String(field.classList.contains('vboutEmbedFormError')));
    }
  }

  button.hidden = false;

  button.addEventListener('click', () => {
    button.setAttribute('aria-disabled', 'true');
    status.textContent = 'Loading contact form…';

    // A downloaded script can still leave an empty form. Allow a late render.
    const observer = new MutationObserver(() => {
      const form = wrapper.querySelector('form');
      if (form) labelForm(form);
      if (button.hidden || !wrapper.querySelector('textarea, input[type=email], iframe')) return;
      clearTimeout(timer);
      button.hidden = true;
      status.textContent = 'Contact form loaded.';
    });
    observer.observe(wrapper, {
      childList: true, subtree: true, attributeFilter: ['class']
    });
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
