/* Language picker. Each option carries the path to the same page in that
   language, so switching keeps you where you are. Plain links underneath
   mean it still works without JavaScript. */
(function () {
  'use strict';
  document.addEventListener('DOMContentLoaded', function () {
    var sel = document.getElementById('langPick');
    if (!sel) return;
    sel.addEventListener('change', function () {
      if (sel.value) window.location.href = sel.value;
    });
  });
})();
