/* Light / dark toggle. Applies the saved choice before paint where possible,
   remembers it in localStorage, and degrades silently if storage is blocked. */
(function () {
  'use strict';
  var KEY = 'theme';
  var root = document.documentElement;

  function read() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function write(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  function apply(mode, btn) {
    if (mode === 'dark') root.setAttribute('data-theme', 'dark');
    else root.removeAttribute('data-theme');
    if (btn) {
      btn.textContent = btn.getAttribute(mode === 'dark' ? 'data-label-light' : 'data-label-dark');
      btn.setAttribute('aria-pressed', mode === 'dark' ? 'true' : 'false');
    }
  }

  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.getElementById('themeBtn');
    apply(read() || 'light', btn);
    if (!btn) return;
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      apply(next, btn);
      write(next);
    });
  });
})();
