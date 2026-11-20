/* Marks the current page in the navigation. The links are ordinary hrefs to
   separate HTML files, so navigation works with this script disabled. */
(function () {
  'use strict';
  document.addEventListener('DOMContentLoaded', function () {
    var here = window.location.pathname.split('/').pop() || 'about.html';
    var links = document.querySelectorAll('.navlink');
    for (var i = 0; i < links.length; i++) {
      var href = links[i].getAttribute('href') || '';
      if (href.split('/').pop() === here) links[i].classList.add('is-current');
    }
  });
})();
