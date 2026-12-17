// Mobile menu toggle, footer year, quote form handling
(function () {
  var btn = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Don't allow past dates (uses the visitor's local date, not UTC)
  var d = document.getElementById('date');
  if (d) {
    var now = new Date();
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    d.min = now.getFullYear() + '-' + pad(now.getMonth() + 1) + '-' + pad(now.getDate());
  }

  // Quote form: clear error messages + "Sending..." feedback
  var form = document.getElementById('quote-form');
  if (form) {
    var err = document.getElementById('form-error');
    var submit = form.querySelector('button[type="submit"]');
    var fields = form.querySelectorAll('input, select, textarea');
    fields.forEach(function (f) {
      f.addEventListener('input', function () { if (f.checkValidity()) f.classList.remove('field-error'); });
      f.addEventListener('change', function () { if (f.checkValidity()) f.classList.remove('field-error'); });
    });
    form.addEventListener('submit', function (e) {
      var firstBad = null;
      fields.forEach(function (f) {
        if (f.type === 'hidden' || f.name === 'botcheck') return;
        if (!f.checkValidity()) { f.classList.add('field-error'); if (!firstBad) firstBad = f; }
        else f.classList.remove('field-error');
      });
      if (firstBad) {
        e.preventDefault();
        if (err) {
          var label = form.querySelector('label[for="' + firstBad.id + '"]');
          var name = label ? label.childNodes[0].textContent.trim() : 'highlighted fields';
          err.textContent = 'Please check the fields highlighted in red (starting with "' + name + '").';
          err.hidden = false;
        }
        firstBad.scrollIntoView({ behavior: 'smooth', block: 'center' });
        setTimeout(function () { firstBad.focus({ preventScroll: true }); }, 400);
        return;
      }
      if (err) err.hidden = true;
      submit.disabled = true;
      submit.textContent = 'Sending...';
    });
    // If the visitor comes back with the browser's Back button, re-enable the button
    window.addEventListener('pageshow', function () {
      if (submit) { submit.disabled = false; submit.textContent = 'Send My Quote Request'; }
    });
  }
})();
