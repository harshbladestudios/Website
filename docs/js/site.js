/* Harshblade: nav state, reveals and the journal filter. */
(() => {
  /* Nav darkens once the opening has scrolled away. */
  const nav = document.getElementById("nav");
  const onScroll = () => nav && nav.classList.toggle("is-scrolled", window.scrollY > window.innerHeight * 0.6);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* Reveal each line as it enters. Content is visible without JS (the .js class gates it). */
  const items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.15 });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add("in"));
  }

  /* The Unpyred scene: the stage holds while the story plays one line at a time. */
  const track = document.getElementById("track");
  const lines = Array.from(document.querySelectorAll(".scene__line"));
  if (track && lines.length) {
    let current = -2;
    const step = () => {
      const r = track.getBoundingClientRect();
      const span = r.height - window.innerHeight;
      const p = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 1;
      const idx = p < 0.08 ? -1 : Math.min(lines.length - 1, Math.floor((p - 0.08) / (0.92 / lines.length)));
      if (idx !== current) {
        current = idx;
        lines.forEach((l, i) => l.classList.toggle("is-on", i === idx));
      }
    };
    step();
    window.addEventListener("scroll", step, { passive: true });
    window.addEventListener("resize", step);
  }

  /* Journal filter. */
  const buttons = Array.from(document.querySelectorAll(".filter button"));
  const entries = Array.from(document.querySelectorAll(".entries li"));
  buttons.forEach((b) => b.addEventListener("click", () => {
    buttons.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    entries.forEach((e) => { e.hidden = b.dataset.show !== "all" && e.dataset.kind !== b.dataset.show; });
  }));
})();
