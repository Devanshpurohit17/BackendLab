// Workbench theme switch (Devansh Purohit, CSFS3008P).
// Source: tools/design/workbench.js. Any element with data-wb-theme toggles light/dark.
// The choice is saved under the "theme" key, the same key the main site uses.
(function () {
  var root = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem("theme"); } catch (e) { /* storage blocked */ }
  if (saved === "dark" || saved === "light") root.setAttribute("data-theme", saved);

  function isDark() {
    var t = root.getAttribute("data-theme");
    return t ? t === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function label() {
    document.querySelectorAll("[data-wb-theme]").forEach(function (b) {
      b.setAttribute("aria-label", isDark() ? "Switch to light theme" : "Switch to dark theme");
      b.setAttribute("aria-pressed", String(isDark()));
    });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-wb-theme]");
    if (!b) return;
    var next = isDark() ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("theme", next); } catch (err) { /* ignore */ }
    label();
  });
  document.addEventListener("DOMContentLoaded", label);
})();
