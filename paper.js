/* Light or dark paper. A saved choice wins, then ?mode=dark|light, then the visitor's system setting.
   Loaded in <head> without defer so the paper is set before the page paints. */
(function () {
  var root = document.documentElement, m = null;
  try { m = localStorage.getItem('paper'); } catch (e) {}
  var q = new URLSearchParams(location.search).get('mode');
  if (q === 'dark' || q === 'light') m = q;
  if (!m && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches) m = 'dark';
  if (m === 'dark') root.setAttribute('data-mode', 'dark');

  document.addEventListener('DOMContentLoaded', function () {
    var btns = document.querySelectorAll('[data-paper-toggle]');
    function sync() {
      var dark = root.getAttribute('data-mode') === 'dark';
      btns.forEach(function (b) {
        b.textContent = dark ? 'Light paper' : 'Dark paper';
        b.setAttribute('aria-pressed', dark ? 'true' : 'false');
      });
    }
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var dark = root.getAttribute('data-mode') !== 'dark';
        if (dark) root.setAttribute('data-mode', 'dark'); else root.removeAttribute('data-mode');
        try { localStorage.setItem('paper', dark ? 'dark' : 'light'); } catch (e) {}
        if (location.search) history.replaceState(null, '', location.pathname + location.hash);
        sync();
      });
    });
    sync();

    /* Click-to-enlarge pictures */
    var lb = document.getElementById('lightbox');
    if (lb) {
      var img = lb.querySelector('img');
      document.querySelectorAll('[data-full]').forEach(function (btn) {
        btn.addEventListener('click', function () {
          img.src = btn.getAttribute('data-full');
          img.alt = btn.querySelector('img').alt;
          lb.showModal();
        });
      });
      lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
    }
  });
})();
