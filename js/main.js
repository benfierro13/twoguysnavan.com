// Mobile menu toggle + footer year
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
  // Don't allow past dates on the booking form
  var d = document.getElementById('date');
  if (d) d.min = new Date().toISOString().split('T')[0];
})();
