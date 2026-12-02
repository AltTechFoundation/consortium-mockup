(function () {
  // Mobile menu
  var btn = document.querySelector(".menu-btn");
  var links = document.querySelector(".nav-links");
  function setMenu(open) {
    links.classList.toggle("open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.querySelector(".menu-label").textContent = open ? "Close" : "Menu";
    btn.classList.toggle("is-open", open);
    // keep the open menu inside the screen: it scrolls if it is taller than the space below the header
    if (open) {
      var top = links.getBoundingClientRect().top;
      links.style.maxHeight = Math.max(200, window.innerHeight - top) + "px";
    } else { links.style.maxHeight = ""; }
  }
  if (btn && links) {
    btn.addEventListener("click", function () { setMenu(!links.classList.contains("open")); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && links.classList.contains("open")) { setMenu(false); btn.focus(); }
    });
    // close the menu when keyboard focus leaves the button and the menu
    var header = btn.closest(".nav");
    header.addEventListener("focusout", function (e) {
      if (links.classList.contains("open") && e.relatedTarget && e.relatedTarget !== btn && !links.contains(e.relatedTarget)) setMenu(false);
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
  // keyboard: close the Solutions panel when focus moves out of it
  document.querySelectorAll(".dd").forEach(function (dd) {
    dd.addEventListener("focusout", function (e) {
      if (!dd.contains(e.relatedTarget)) { dd.classList.remove("open"); dd.querySelector(".dd-btn").setAttribute("aria-expanded", "false"); }
    });
  });
  function closeAll() { document.querySelectorAll(".dd.open").forEach(function (d) { d.classList.remove("open"); d.querySelector(".dd-btn").setAttribute("aria-expanded", "false"); }); }
  document.addEventListener("click", function (e) { if (!e.target.closest(".dd")) closeAll(); });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    closeAll();
    // also dismiss a panel opened by hovering, until the pointer leaves it
    document.querySelectorAll(".dd:hover").forEach(function (d) {
      d.classList.add("dismissed");
      d.addEventListener("mouseleave", function () { d.classList.remove("dismissed"); }, { once: true });
    });
  });

  var reduce = (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) || /[?&]static/.test(location.search);
  // home film: no autoplay for reduce-motion visitors (poster frame stays)
  // Desktop only, and never for reduce-motion visitors: phones keep the still frame and skip the 4 MB download
  Array.prototype.forEach.call(document.querySelectorAll("video.film"), function (v) {
    var toggle = v.parentNode.querySelector(".film-toggle");
    var wide = window.matchMedia && window.matchMedia("(min-width: 861px)").matches;
    if (toggle) {
      toggle.hidden = !wide;
      toggle.addEventListener("click", function () {
        if (v.paused) { v.play(); toggle.textContent = "Pause film"; } else { v.pause(); toggle.textContent = "Play film"; }
      });
    }
    if (wide && !reduce) {
      // start the film only once the page itself has loaded, so it never competes with the first view
      var start = function () {
        var p = v.play();
        if (p && p.catch) p.catch(function () { if (toggle) toggle.textContent = "Play film"; });
      };
      var later = function () { (window.requestIdleCallback || function (f) { setTimeout(f, 300); })(start); };
      if (document.readyState === "complete") later(); else window.addEventListener("load", later);
    }
    else if (toggle) { toggle.textContent = "Play film"; }
  });

  // Jump bar: highlight the section in view and keep its chip visible
  var jump = document.querySelector(".jump-links");
  if (jump) {
    var fade = function () { jump.classList.toggle("more", jump.scrollWidth - jump.scrollLeft - jump.clientWidth > 4); };
    jump.addEventListener("scroll", fade, { passive: true }); window.addEventListener("resize", fade); fade();
  }
  if (jump && "IntersectionObserver" in window) {
    var chips = {};
    jump.querySelectorAll("a").forEach(function (a) { chips[a.getAttribute("href").slice(1)] = a; });
    var targets = Object.keys(chips).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        jump.querySelectorAll("a.on").forEach(function (a) { a.classList.remove("on"); a.removeAttribute("aria-current"); });
        var a = chips[e.target.id];
        if (a) {
          a.classList.add("on"); a.setAttribute("aria-current", "location");
          jump.scrollTo({ left: a.offsetLeft - jump.offsetLeft - 24, behavior: reduce ? "auto" : "smooth" });
        }
      });
    }, { rootMargin: "-160px 0px -60% 0px" });
    targets.forEach(function (t) { spy.observe(t); });
  }

  // Reveal on scroll
  var items = document.querySelectorAll(".card, .step, .offer-tile, .sector, .big-number, .person, .post, .stage, .ask-card, .cta-row, .offer-card");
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
      var showIt = past && !nearEnd && !/contact\.html$/.test(location.pathname);
      floatCta.classList.toggle("show", showIt);
      if (showIt) floatCta.removeAttribute("tabindex"); else floatCta.setAttribute("tabindex", "-1");
      floatCta.setAttribute("aria-hidden", showIt ? "false" : "true");
    }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  update();
})();
