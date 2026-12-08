/* Odometer counters (.tz-odo): roll each digit up to its value when the figure scrolls into view.
   Without this script the numbers simply show. Respects reduced motion (handled in CSS). */
(function () {
  var els = document.querySelectorAll('.tz-odo');
  if (!els.length || !('IntersectionObserver' in window)) return;
  els.forEach(function (el) { el.classList.add('tz-odo-wait'); });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0.6 });
  els.forEach(function (el) { io.observe(el); });
})();
