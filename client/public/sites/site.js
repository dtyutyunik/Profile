/* Local businesses, brought online: scroll reveals, card tilt, filters,
   auto-scrolling showcase, and a live "peek inside" preview. */
{
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* Top bar turns solid once the hero scrolls away */
  const bar = $(".topbar");
  const hero = $(".hero");
  const onScroll = () => {
    const y = scrollY;
    bar.classList.toggle("solid", y > (hero ? hero.offsetHeight - 80 : 40));
    const deck = $(".deck");
    if (deck && !reduce) deck.classList.toggle("spread", y > 120 && y < hero.offsetHeight);
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Reveal on scroll */
  const revealIO = "IntersectionObserver" in window
    ? new IntersectionObserver((entries) => {
        for (const e of entries) if (e.isIntersecting) { e.target.classList.add("in"); revealIO.unobserve(e.target); }
      }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 })
    : null;
  for (const el of $$(".reveal")) revealIO ? revealIO.observe(el) : el.classList.add("in");

  /* Count up the hero numbers */
  const countIO = "IntersectionObserver" in window && !reduce
    ? new IntersectionObserver((entries) => {
        for (const e of entries) {
          if (!e.isIntersecting) continue;
          countIO.unobserve(e.target);
          const el = e.target, end = +el.dataset.count, t0 = performance.now();
          const step = (t) => {
            const k = Math.min(1, (t - t0) / 1100);
            el.textContent = Math.round(end * (1 - (1 - k) ** 3));
            if (k < 1) requestAnimationFrame(step);
          };
          requestAnimationFrame(step);
        }
      }, { threshold: 0.6 })
    : null;
  if (countIO) for (const el of $$("[data-count]")) { el.textContent = "0"; countIO.observe(el); }

  /* Hero deck follows the pointer a little */
  const deck = $(".deck");
  if (deck && fine && !reduce) {
    hero.addEventListener("pointermove", (e) => {
      const r = hero.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      deck.style.setProperty("--px", (x * 22).toFixed(1) + "px");
      deck.style.setProperty("--py", (y * 18).toFixed(1) + "px");
    });
  }

  /* Showcase windows scroll through the whole site while on screen */
  const talls = $$(".tall");
  const sizeTalls = () => {
    for (const f of talls) {
      const view = $(".win-view", f);
      if (view) f.style.setProperty("--view-h", view.clientHeight + "px");
    }
  };
  sizeTalls();
  addEventListener("resize", sizeTalls);
  if (!reduce && "IntersectionObserver" in window) {
    const playIO = new IntersectionObserver((entries) => {
      for (const e of entries) e.target.classList.toggle("playing", e.isIntersecting);
    }, { threshold: 0.35 });
    for (const f of talls) playIO.observe(f);
  }

  /* Card tilt and glare */
  if (fine && !reduce) {
    for (const hit of $$(".card-hit")) {
      hit.addEventListener("pointermove", (e) => {
        const r = hit.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        hit.classList.add("tilting");
        hit.style.setProperty("--ry", ((x - 0.5) * 10).toFixed(2) + "deg");
        hit.style.setProperty("--rx", ((0.5 - y) * 8).toFixed(2) + "deg");
        hit.style.setProperty("--gx", (x * 100).toFixed(1) + "%");
        hit.style.setProperty("--gy", (y * 100).toFixed(1) + "%");
      });
      hit.addEventListener("pointerleave", () => {
        hit.classList.remove("tilting");
        hit.style.setProperty("--rx", "0deg");
        hit.style.setProperty("--ry", "0deg");
      });
    }
  }

  /* Filter chips */
  const chips = $$(".chip");
  const cards = $$(".card");
  for (const chip of chips) {
    chip.addEventListener("click", () => {
      const f = chip.dataset.filter;
      for (const c of chips) c.setAttribute("aria-pressed", String(c === chip));
      let i = 0;
      for (const card of cards) {
        const show = f === "all" || card.dataset.cat === f;
        card.hidden = !show;
        if (show) {
          card.style.setProperty("--i", i++ % 3);
          if (!reduce) { card.classList.remove("in"); requestAnimationFrame(() => requestAnimationFrame(() => card.classList.add("in"))); }
        }
      }
    });
  }

  /* Peek inside: a live preview on the real site, a large screenshot elsewhere */
  const dlg = $(".peek");
  const live = /(^|\.)dmitriy-tyutyunik\.com$|^localhost$|^127\.0\.0\.1$/.test(location.hostname);
  if (dlg && typeof dlg.showModal === "function") {
    const frame = $("iframe", dlg), img = $(".peek-img", dlg), title = $("#peek-title"), open = $(".peek-open", dlg);
    const sizeBtns = $$(".seg button", dlg);
    const setSize = (size) => {
      dlg.classList.toggle("phone", size === "phone");
      for (const b of sizeBtns) b.setAttribute("aria-pressed", String(b.dataset.size === size));
    };
    for (const b of sizeBtns) b.addEventListener("click", () => setSize(b.dataset.size));
    const show = (hit) => {
      const url = hit.dataset.url, slug = hit.dataset.peek;
      title.textContent = hit.dataset.title;
      setSize(matchMedia("(max-width: 640px)").matches ? "phone" : "desk");
      open.hidden = !url;
      if (url) open.href = url;
      const useFrame = live && url;
      dlg.classList.toggle("no-frame", !useFrame);
      frame.hidden = !useFrame;
      img.hidden = !!useFrame;
      if (useFrame) frame.src = url;
      else { img.src = $("img", hit).currentSrc || $("img", hit).src; img.alt = "Homepage of the website design for " + hit.dataset.title; }
      dlg.showModal();
    };
    for (const hit of $$(".card-hit")) {
      hit.addEventListener("click", (e) => {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;
        e.preventDefault();
        show(hit);
      });
    }
    $(".peek-close", dlg).addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", () => { frame.src = "about:blank"; });
  }
}
