(function () {
  // Mobile menu
  var btn = document.querySelector(".menu-btn");
  var links = document.querySelector(".nav-links");
  if (btn && links) {
    btn.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.textContent = open ? "Close" : "Menu";
    });
  }

  // Solutions drop-down: click/tap toggles, Escape or outside click closes
  document.querySelectorAll(".dd").forEach(function (dd) {
    var b = dd.querySelector(".dd-btn");
    b.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = dd.classList.toggle("open");
      b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  function closeAll() { document.querySelectorAll(".dd.open").forEach(function (d) { d.classList.remove("open"); d.querySelector(".dd-btn").setAttribute("aria-expanded", "false"); }); }
  document.addEventListener("click", function (e) { if (!e.target.closest(".dd")) closeAll(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeAll(); });

  var reduce = (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) || /[?&]static/.test(location.search);
  // home film: no autoplay for reduce-motion visitors (poster frame stays)
  Array.prototype.forEach.call(document.querySelectorAll("video.film"), function (v) {
    if (reduce) { v.removeAttribute("autoplay"); v.pause(); }
  });

  // Reveal on scroll
  var items = document.querySelectorAll(".card, .pain, .step, .offer-tile, .sector, .big-number, .person, .post, .stage, .ask-card, .cta-row, .offer-card");
  if (!reduce && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el, i) {
      el.classList.add("reveal");
      el.style.transitionDelay = (i % 4) * 70 + "ms";
      io.observe(el);
    });
  }

  // Parallax: each [data-speed] element moves relative to its section as you scroll
  var layers = reduce ? [] : Array.prototype.slice.call(document.querySelectorAll("[data-speed]"));
  var floatCta = document.querySelector(".float-cta");
  var hero = document.querySelector(".hero");
  var ticking = false;
  function update() {
    ticking = false;
    var vh = window.innerHeight;
    layers.forEach(function (el) {
      var host = el.closest("section") || el.parentElement;
      var r = host.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var offset = (r.top + r.height / 2 - vh / 2) * parseFloat(el.getAttribute("data-speed"));
      el.style.transform = "translate3d(0," + (-offset).toFixed(1) + "px,0)";
    });
    if (floatCta && hero) {
      var past = hero.getBoundingClientRect().bottom < 0;
      var nearEnd = window.innerHeight + window.scrollY > document.body.scrollHeight - 500;
      floatCta.classList.toggle("show", past && !nearEnd && !/contact\.html$/.test(location.pathname));
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  update();
})();
