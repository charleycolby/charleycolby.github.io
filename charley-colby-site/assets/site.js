/* Work-page filters, gallery arrows, lightbox, copy-email. No libraries. */
(function () {
  // Filters on the Work page. Remembers choice in the #hash (e.g. work.html#personal).
  const filterBar = document.querySelector(".filters");
  if (filterBar) {
    const tiles = document.querySelectorAll(".tile[data-cat]");
    const apply = (cat) => {
      filterBar.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.filter === cat)));
      tiles.forEach((t) => { t.hidden = cat !== "all" && t.dataset.cat !== cat; });
    };
    filterBar.addEventListener("click", (e) => {
      const b = e.target.closest("button[data-filter]");
      if (!b) return;
      apply(b.dataset.filter);
      try { history.replaceState(null, "", b.dataset.filter === "all" ? location.pathname : "#" + b.dataset.filter); } catch (_) {}
    });
    const start = location.hash.slice(1);
    apply(["personal", "coursework"].includes(start) ? start : "all");
  }

  // Gallery arrows: scroll the strip one photo at a time.
  document.querySelectorAll(".gallery").forEach((g) => {
    const track = g.querySelector(".g-track");
    g.querySelectorAll("[data-dir]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const step = track.querySelector("figure")?.getBoundingClientRect().width || 400;
        track.scrollBy({ left: Number(btn.dataset.dir) * (step + 14), behavior: "smooth" });
      });
    });
  });

  // Lightbox: any element with data-full opens it; arrows / Esc / swipe to navigate.
  const opener = Array.from(document.querySelectorAll("[data-full]"));
  if (opener.length) {
    const lb = document.createElement("div");
    lb.className = "lightbox"; lb.hidden = true;
    lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true"); lb.setAttribute("aria-label", "Photo viewer");
    lb.innerHTML = '<div class="lb-top"><span class="lb-count"></span><button type="button" class="lb-close" aria-label="Close">✕</button></div>' +
      '<div class="lb-stage"><img alt=""></div>' +
      '<div class="lb-bottom"><button type="button" class="lb-prev" aria-label="Previous photo">←</button><span class="lb-cap"></span><button type="button" class="lb-next" aria-label="Next photo">→</button></div>';
    document.body.appendChild(lb);
    const img = lb.querySelector("img"), cap = lb.querySelector(".lb-cap"), count = lb.querySelector(".lb-count");
    let i = 0, last = null;
    const show = (n) => {
      i = (n + opener.length) % opener.length;
      const el = opener[i];
      img.src = el.dataset.full; img.alt = el.dataset.alt || "";
      cap.textContent = el.dataset.alt || ""; count.textContent = (i + 1) + " / " + opener.length;
      const multi = opener.length > 1;
      lb.querySelector(".lb-prev").style.visibility = multi ? "visible" : "hidden";
      lb.querySelector(".lb-next").style.visibility = multi ? "visible" : "hidden";
    };
    const open = (n) => { last = document.activeElement; show(n); lb.hidden = false; document.body.style.overflow = "hidden"; lb.querySelector(".lb-close").focus(); };
    const close = () => { lb.hidden = true; document.body.style.overflow = ""; if (last) last.focus(); };
    opener.forEach((el, n) => el.addEventListener("click", () => open(n)));
    lb.querySelector(".lb-close").addEventListener("click", close);
    lb.querySelector(".lb-prev").addEventListener("click", () => show(i - 1));
    lb.querySelector(".lb-next").addEventListener("click", () => show(i + 1));
    lb.addEventListener("click", (e) => { if (e.target === lb || e.target.classList.contains("lb-stage")) close(); });
    document.addEventListener("keydown", (e) => {
      if (lb.hidden) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(i - 1);
      if (e.key === "ArrowRight") show(i + 1);
    });
    let x0 = null;
    lb.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) show(i + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }

  // Copy email button.
  const copyBtn = document.getElementById("copy-email");
  if (copyBtn) {
    copyBtn.addEventListener("click", () => {
      const text = document.getElementById("email").textContent.trim();
      const done = () => { copyBtn.textContent = "Copied"; setTimeout(() => (copyBtn.textContent = "Copy"), 1600); };
      try { navigator.clipboard.writeText(text).then(done, () => {}); } catch (_) {}
    });
  }
})();
