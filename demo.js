'use strict';
(() => {
  const message = 'Demo: esta acción está deshabilitada';
  const notice = document.getElementById('demo-aviso');
  let timer;
  function showNotice() {
    clearTimeout(timer);
    notice.hidden = false;
    notice.textContent = message;
    timer = setTimeout(() => { notice.hidden = true; }, 5000);
  }
  document.querySelectorAll('form').forEach(form => { form.noValidate = true; });
  document.addEventListener('submit', event => {
    event.preventDefault();
    showNotice();
  }, true);
  document.addEventListener('click', event => {
    const menu = event.target.closest('.menu-button');
    if (menu) {
      const nav = document.getElementById('mobile-menu');
      if (nav) { nav.hidden = !nav.hidden; menu.setAttribute('aria-expanded', String(!nav.hidden)); }
      return;
    }
    const action = event.target.closest('[data-demo-action], button[type="button"], button:not([type])');
    if (action && !action.closest('form')) { event.preventDefault(); showNotice(); }
    else if (action?.matches('[data-demo-action]')) { event.preventDefault(); showNotice(); }
  });
})();
