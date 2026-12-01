// Landing page search and filters.
(function () {
  const cards = [...document.querySelectorAll(".site-card")];
  const q = document.getElementById("q");
  const tech = document.getElementById("tech");
  const liveOnly = document.getElementById("liveOnly");
  const buttons = [...document.querySelectorAll(".site-filters button")];
  let section = "all";

  function apply() {
    const term = q.value.trim().toLowerCase();
    let shown = 0;
    cards.forEach((c) => {
      const ok = c.dataset.search.includes(term)
        && (section === "all" || c.dataset.section === section)
        && (!tech.value || c.dataset.tags.split("|").includes(tech.value))
        && (!liveOnly.checked || c.dataset.live === "1");
      c.hidden = !ok;
      if (ok) shown++;
    });
    document.querySelectorAll(".site-dir[data-dir]").forEach((d) => { d.hidden = !d.querySelector(".site-card:not([hidden])"); });
    document.getElementById("empty").hidden = shown > 0;
    document.getElementById("count").textContent = shown + " of " + cards.length + " shown";
  }

  q.addEventListener("input", apply);
  tech.addEventListener("change", apply);
  liveOnly.addEventListener("change", apply);
  buttons.forEach((b) => b.addEventListener("click", () => {
    section = b.dataset.f;
    buttons.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    apply();
  }));
  document.getElementById("reset").addEventListener("click", () => {
    q.value = ""; tech.value = ""; liveOnly.checked = false; section = "all";
    buttons.forEach((x) => x.setAttribute("aria-pressed", String(x.dataset.f === "all")));
    apply();
  });
  apply();
})();

// Keep the sticky filter bar right under the top bar, whatever its height.
(function () {
  const top = document.querySelector(".wb-top");
  const set = () => document.documentElement.style.setProperty("--site-top", top.offsetHeight + "px");
  set();
  window.addEventListener("resize", set);
})();
