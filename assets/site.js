(function () {
  // Mobile menu
  var btn = document.querySelector(".menu-btn");
  var links = document.querySelector(".nav-links");
  function setMenu(open) {
    links.classList.toggle("open", open);
    document.documentElement.classList.toggle("menu-open", open);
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
    document.addEventListener("click", function (e) { if (links.classList.contains("open") && !e.target.closest(".nav")) setMenu(false); });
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
  // pause / play icon button: the icon shows what a click will do
  function setFilm(b, playing) { b.setAttribute("data-state", playing ? "playing" : "paused"); b.setAttribute("aria-label", playing ? "Pause film" : "Play film"); }
  Array.prototype.forEach.call(document.querySelectorAll("video.film"), function (v) {
    var toggle = (v.closest(".hero") || v.parentNode).querySelector(".film-toggle");
    var wide = window.matchMedia && window.matchMedia("(min-width: 861px)").matches;
    if (toggle) {
      toggle.hidden = !wide;
      toggle.addEventListener("click", function () {
        if (v.paused) { v.play(); setFilm(toggle, true); } else { v.pause(); setFilm(toggle, false); }
      });
    }
    if (wide && !reduce) {
      // start the film only once the page itself has loaded, so it never competes with the first view
      var start = function () {
        var p = v.play();
        if (p && p.catch) p.catch(function () { if (toggle) setFilm(toggle, false); });
      };
      var later = function () { (window.requestIdleCallback || function (f) { setTimeout(f, 300); })(start); };
      if (document.readyState === "complete") later(); else window.addEventListener("load", later);
    }
    else if (toggle) { setFilm(toggle, false); }
  });

  // Jump bar: highlight the section in view and keep its chip visible
  var jump = document.querySelector(".jump-links");
  if (jump) {
    var fade = function () { jump.classList.toggle("more", jump.scrollWidth - jump.scrollLeft - jump.clientWidth > 4); };
    jump.addEventListener("scroll", fade, { passive: true }); window.addEventListener("resize", fade); fade();
  }
  var chipFor = {}, spyTargets = [], current = null;
  if (jump) {
    jump.querySelectorAll("a").forEach(function (a) {
      var id = a.getAttribute("href").slice(1), t = document.getElementById(id);
      if (t) { chipFor[id] = a; spyTargets.push(t); }
    });
  }
  var navEl = document.querySelector(".nav");
  function spy() {
    if (!spyTargets.length) return;
    var line = Math.max(Math.max(jump.getBoundingClientRect().bottom, navEl ? navEl.getBoundingClientRect().bottom : 0) + 24, window.innerHeight * 0.3), active = null;
    spyTargets.forEach(function (t) { if (t.getBoundingClientRect().top <= line) active = t.id; });
    if (active === current) return;
    current = active;
    jump.querySelectorAll("a.on").forEach(function (a) { a.classList.remove("on"); a.removeAttribute("aria-current"); });
    var a = active && chipFor[active];
    if (a) {
      a.classList.add("on"); a.setAttribute("aria-current", "location");
      jump.scrollTo({ left: a.offsetLeft - jump.offsetLeft - 24, behavior: reduce ? "auto" : "smooth" });
    }
  }


  // Reveal on scroll
  var items = document.querySelectorAll(".card, .step, .offer-tile, .sector, .big-number, .person, .post, .stage, .offer-card");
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
  var rivals = Array.prototype.filter.call(document.querySelectorAll("main .btn-sun, main .ask-card, main [data-calc], main .calc-actions, main .calc-results, main .calc-out, main .split-cta, main .promise"), function (el) { return !el.closest(".float-cta"); });
  var rivalsInView = 0;
  if (floatCta && "IntersectionObserver" in window) {
    var seen = new Map();
    var watch = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { seen.set(e.target, e.isIntersecting); });
      rivalsInView = 0; seen.forEach(function (v) { if (v) rivalsInView++; });
      onScroll();
    });
    rivals.forEach(function (el) { watch.observe(el); });
  }
  var closingSec = document.querySelector("section.closing");
  var hero = document.querySelector(".hero");
  var ticking = false, lastShow = null;
  function update() {
    ticking = false;
    var vh = window.innerHeight, moves = [], showIt = false;
    // reads
    layers.forEach(function (el) {
      var host = el.closest("section") || el.parentElement;
      var r = host.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      moves.push([el, (r.top + r.height / 2 - vh / 2) * parseFloat(el.getAttribute("data-speed"))]);
    });
    if (floatCta && hero) {
      var past = hero.getBoundingClientRect().bottom < 0;
      var nearEnd = vh + window.scrollY > document.body.scrollHeight - 500;
      var atClose = closingSec && closingSec.getBoundingClientRect().top < vh;
      var typing = document.activeElement && document.activeElement.matches && document.activeElement.matches("[data-calc] input");
      showIt = window.innerWidth <= 860 && past && !nearEnd && !atClose && !typing && rivalsInView === 0 && !/contact\.html$/.test(location.pathname);
    }
    // writes
    moves.forEach(function (m) { m[0].style.transform = "translate3d(0," + (-m[1]).toFixed(1) + "px,0)"; });
    if (floatCta && hero && showIt !== lastShow) {
      lastShow = showIt;
      document.body.classList.toggle("float-on", showIt);
      floatCta.classList.toggle("show", showIt);
      if (showIt) floatCta.removeAttribute("tabindex"); else floatCta.setAttribute("tabindex", "-1");
      floatCta.setAttribute("aria-hidden", showIt ? "false" : "true");
    }
  }
  var jumpBar = document.querySelector(".jump"), lastY = window.scrollY;
  var holdTuck = 0;
  if (jumpBar) jumpBar.addEventListener("click", function (e) { if (e.target.closest("a")) holdTuck = Date.now() + 1500; });
  function tuck() {
    if (!jumpBar) return;
    var y = window.scrollY;
    if (Date.now() < holdTuck) { lastY = y; return; }
    if (y > lastY + 6 && y > 600) jumpBar.classList.add("tucked");
    else if (y < lastY - 6 || y < 600) jumpBar.classList.remove("tucked");
    lastY = y;
  }
  if (jumpBar) jumpBar.addEventListener("focusin", function () { jumpBar.classList.remove("tucked"); });
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(function () { update(); spy(); tuck(); }); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  document.addEventListener("focusin", onScroll); document.addEventListener("focusout", function () { setTimeout(onScroll, 0); });
  window.addEventListener("resize", onScroll);
  update(); spy();
})();

/* Calculator links: scroll to the calculator, then put the cursor in the first field */
(function () {
  function focusCalc(id) {
    var box = document.getElementById(id);
    var input = box && box.querySelector("input");
    if (window.matchMedia && window.matchMedia("(pointer: coarse)").matches) return;
    if (input) setTimeout(function () { input.focus({ preventScroll: true }); }, 650);
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href="#s-calculator"], a[href="#calc"]');
    if (a) focusCalc(a.getAttribute("href").slice(1));
  });
  if (location.hash === "#calc" || location.hash === "#s-calculator") window.addEventListener("load", function () { focusCalc(location.hash.slice(1)); });
})();

/* Logo strip: pause / play button; the case carousel is a tab stop only while it scrolls */
(function () {
  var b = document.querySelector(".logo-toggle"), sec = b && b.closest(".clients");
  if (b) b.addEventListener("click", function () {
    var on = sec.classList.toggle("paused");
    b.setAttribute("aria-pressed", on ? "true" : "false");
    b.setAttribute("aria-label", on ? "Play the logos" : "Pause the logos");
  });
  function caseTab() {
    document.querySelectorAll(".case-grid").forEach(function (g) {
      if (g.scrollWidth > g.clientWidth + 4) g.tabIndex = 0; else g.removeAttribute("tabindex");
    });
  }
  caseTab(); window.addEventListener("resize", caseTab);
})();
