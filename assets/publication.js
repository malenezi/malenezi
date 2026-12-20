/* Reference rail: mark the section in view. No dependencies. */
(function () {
  var rail = document.querySelector('.ref-rail');
  if (!rail || !('IntersectionObserver' in window)) return;
  var links = Array.prototype.slice.call(rail.querySelectorAll('a[href^="#"]'));
  var byId = {};
  links.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      links.forEach(function (a) { a.removeAttribute('aria-current'); });
      var a = byId[e.target.id];
      if (a) a.setAttribute('aria-current', 'true');
    });
  }, { rootMargin: '-30% 0px -60% 0px' });
  Object.keys(byId).forEach(function (id) { var s = document.getElementById(id); if (s) seen.observe(s); });
})();
