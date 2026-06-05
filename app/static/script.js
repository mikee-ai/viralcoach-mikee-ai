// Tiny progressive enhancement: focus the email field if the URL has #download
document.addEventListener('DOMContentLoaded', () => {
  if (window.location.hash === '#download') {
    const el = document.querySelector('#download input[type=email]');
    if (el) el.focus();
  }

  // Disable double-submit
  document.querySelectorAll('form.optin').forEach((form) => {
    form.addEventListener('submit', () => {
      const btn = form.querySelector('button');
      if (btn) {
        btn.disabled = true;
        btn.textContent = 'Sending…';
      }
    });
  });
});
