/* Savings calculator.
   Water (client workings, "241120 | Ecophoria Calculator" sheet 3): KLD x 360 days a year; 40% saved;
          energy in that water = 3 kWh per KL (pumping and treatment, pump efficiency 60–70%); CO2 = 0.8 kg per kWh; rupees = KL saved x rate per KL.
   Power (AltTech rule of thumb): the monthly power bill in rupees. Savings run from 15% (efficiency measures)
          to 35% (with rooftop solar; anything above 15% needs solar). Units = bill / rate per unit;
          CO2 = units saved x 0.8 kg (India grid emission factor). */
(function () {
  var F = { waterSave: 0.4, kwhPerKL: 3, co2PerKwh: 0.8, powerLow: 0.15, powerHigh: 0.35, sourceFactor: 1 };
  var LIMITS = { w: 100000, e: 500000000, wr: 5000, pr: 100 };          // sanity ceilings
  var DEFAULTS = { wr: 100, pr: 10, days: 360 };
  var HINTS = { w: "1 KLD = 1,000 litres a day", e: "The total on your monthly power bill", wr: "Tanker or municipal rate", pr: "Turns your bill into units, for the carbon figure" };
  var FORM_WATER_FIELD = "entry.627196070";                               // Google Form: "Daily water demand"

  var group = function (n, digits) { return n.toLocaleString("en-IN", { maximumFractionDigits: digits }); };
  function indian(n, unit) {
    var u = unit ? " " + unit : "";
    if (n >= 1e5 && n < 1e7) { var d = n >= 1e6 ? 0 : 1, l = +(n / 1e5).toFixed(d); if (l < 100) return group(l, d) + "\u00a0lakh" + u; n = 1e7; }
    if (n >= 1e7) return group(n / 1e7, n >= 1e9 ? 0 : 1) + "\u00a0crore" + u;
    return group(Math.round(n), 0) + u;
  }
  function rupees(n) {
    if (n >= 1e5 && n < 1e7) { var l = +(n / 1e5).toFixed(1); if (l < 100) return "₹" + group(l, 1) + "\u00a0lakh"; n = 1e7; }
    if (n >= 1e7) return "₹" + group(n / 1e7, n >= 1e9 ? 0 : 1) + "\u00a0crore";
    return "₹" + group(Math.round(n), 0);
  }
  // "₹27 lakh to ₹63 lakh"; a single figure when both ends match
  // ranges: "₹42–78 lakh" when both ends share a unit, "₹90 lakh to ₹1.2 crore" when they don't
  function joinRange(x, y) {
    if (x === y) return x;
    var mx = x.match(/^(₹?)([\d.,]+)(\s.*)$/), my = y.match(/^(₹?)([\d.,]+)(\s.*)$/);
    if (mx && my && mx[3] === my[3]) return mx[1] + mx[2] + "–" + my[2] + mx[3];
    return x + " to " + y;
  }
  function rupeeRange(a, b) { return joinRange(rupees(a), rupees(b)); }
  function unitRange(a, b, unit) { return joinRange(indian(a, unit), indian(b, unit)); }
  // carbon is always shown in tonnes: "12 tonnes", "0.4 tonnes", "120–280 tonnes"
  function tonnes(kg) { var t = kg / 1000; return t >= 10 ? group(Math.round(t), 0) : group(t, 1); }
  function tonneRange(a, b) { var x = tonnes(a), y = tonnes(b); return (x === y ? x : x + "–" + y) + " tonnes"; }

  document.querySelectorAll("[data-calc]").forEach(function (box) {
    var q = function (k) { return box.querySelector('[data-in="' + k + '"]'); };
    var outs = box.querySelectorAll("[data-out]");
    var more = box.querySelector("[data-more]");
    var note = box.querySelector("[data-note]");
    var say = box.querySelector("[data-say]");
    var rates = box.querySelector("[data-rates]");
    var sayTimer;

    // Read one field: returns {v, state}; shows a hint or an error under the field
    function read(k) {
      var el = q(k);
      if (!el) return { v: DEFAULTS[k] || 0, state: "absent" };
      var hint = box.querySelector('[data-hint="' + k + '"]');
      var setHint = function (msg, bad, html, warn) {
        el.setAttribute("aria-invalid", bad ? "true" : "false");
        if (hint) { if (html) hint.innerHTML = msg; else hint.textContent = msg; hint.classList.toggle("is-error", !!(bad || warn)); }
      };
      // "₹5 lakh per month", "100 kld", "5000 litres a day", "1 lakh", "2.5 crore litres", "50k"
      var t = String(el.value).toLowerCase().replace(/[,₹]/g, "").replace(/\b(rs\.?|inr|rupees?)(?=\s|$)/g, "")
        .replace(/\s*(?:\/|\bper\b|\ba\b|\bevery\b)\s*(?:day|month|mo)\b|\b(?:monthly|daily|pm|pd)\b/g, "").trim();
      if (t === "") {
        if (k === "wr" || k === "pr") { setHint("Using ₹" + DEFAULTS[k] + (k === "wr" ? " per KL" : " per unit"), false); return { v: DEFAULTS[k], state: "default" }; }
        setHint(HINTS[k] || "", false); return { v: 0, state: "empty" };
      }
      var m = t.match(/^(\d*\.?\d+)\s*(lakhs?|lacs?|crores?|cr|k|thousand)?\s*(kld|kl|litres?|liters?|ltrs?|l)?$/);
      var bad = k === "w" ? "Type KLD, e.g. 100 or “100 kld”, or litres, e.g. “1 lakh litres”" : "Type a number, e.g. 5,00,000 or “5 lakh”";
      if (!m) { setHint(bad, true); return badOrDefault(k); }
      var mult = m[2] ? (/^la/.test(m[2]) ? 1e5 : /^cr/.test(m[2]) ? 1e7 : 1e3) : 1, unit = m[3] || "";
      if (!m[2] && unit === "l") { mult = 1e5; unit = ""; }          // "5 L" = 5 lakh
      var n = parseFloat(m[1]) * mult, v = n;
      if (!isFinite(n) || n <= 0) { setHint("Enter a number above zero", true); return badOrDefault(k); }
      if (k === "w") {
        if (unit === "kld" || unit === "kl") v = n;
        else if (unit || m[2]) v = n / 1000;                          // litres: "1 lakh" means 1 lakh litres a day
        else if (n >= 10000) {                                         // a big plain number is litres: "1,00,000" = 100 KLD
          v = n / 1000;
          setHint("Read as litres: = " + group(v, 1) + " KLD (" + indian(n, "litres") + " a day)", false);
          return { v: v, state: "ok" };
        } else if (n > 5000) {                                         // 5,001-9,999: could be either, so ask
          var x = group(n, 0);
          setHint('Is that KLD or litres? <button type="button" class="pick" data-pick="' + n + ' kld">' + x + ' KLD</button> <button type="button" class="pick" data-pick="' + n + ' litres">' + x + ' litres (' + group(n / 1000, 1) + ' KLD)</button>', true, true);
          return { v: 0, state: "bad" };
        }
        if (v > 5000) { setHint("= " + indian(v * 1000, "litres") + " a day. That is city scale: check the unit", false, false, true); return { v: v, state: "ok" }; }
      } else if (unit) { setHint(bad, true); return badOrDefault(k); }
      if (LIMITS[k] && v > LIMITS[k]) { setHint("That looks too high. Check the units (" + (k === "w" ? "KLD" : "₹") + ")", true); return badOrDefault(k); }
      setHint(k === "w" ? "= " + indian(v * 1000, "litres") + " a day" : k === "e" ? "= " + rupees(v * 12) + " a year" : (HINTS[k] || ""), false);
      return { v: v, state: "ok" };
    }

    // a bad rate falls back to its default so the results stay usable; a bad site figure counts as empty
    function badOrDefault(k) { return (k === "wr" || k === "pr") ? { v: DEFAULTS[k], state: "bad" } : { v: 0, state: "bad" }; }

    var params = new URLSearchParams(location.search);
    if (params.get("w") && q("w")) q("w").value = params.get("w");
    if (params.get("e") && q("e")) q("e").value = params.get("e");

    function update() {
      var W = read("w"), E = read("e"), WR = read("wr"), PR = read("pr");
      var days = DEFAULTS.days;
      // water
      var w = W.v * 1000;                                   // litres a day
      var waterYear = w * days, waterSaved = waterYear * F.waterSave;
      var waterKwh = waterSaved * F.kwhPerKL / 1000, waterCo2 = waterKwh * F.co2PerKwh;
      var waterMoney = (waterSaved / 1000) * WR.v;
      // power: from the bill
      var billYear = E.v * 12, units = PR.v ? billYear / PR.v : 0;
      var ecmMoney = billYear * F.powerLow, solarMoney = billYear * (F.powerHigh - F.powerLow);
      var lowMoney = billYear * F.powerLow, highMoney = billYear * F.powerHigh;
      var lowKwh = units * F.powerLow, highKwh = units * F.powerHigh;
      var lowCo2 = lowKwh * F.sourceFactor * F.co2PerKwh, highCo2 = highKwh * F.sourceFactor * F.co2PerKwh;
      var small = W.state === "ok" && W.v < 50;
      if (small) { waterSaved = waterKwh = waterCo2 = waterMoney = 0; }
      var w0 = !!w && !small, e0 = !!E.v, any = w0 || e0;
      var fmt = {
        waterSaved: w0 ? indian(waterSaved, "litres") : "–", waterYear: w0 ? indian(waterYear, "litres") : "–",
        waterKwh: w0 ? indian(waterKwh, "kWh") : "–", waterCo2: w0 ? tonneRange(waterCo2, waterCo2) : "–",
        waterMoney: w0 ? rupees(waterMoney) : "–",
        powerYear: e0 ? rupees(billYear) : "–",
        ecm: e0 ? rupees(ecmMoney) : "–", ren: e0 ? "up to " + rupees(solarMoney) : "–",
        powerMoney: e0 ? rupeeRange(lowMoney, highMoney) : "–",
        powerSaved: e0 ? unitRange(lowKwh, highKwh, "kWh") : "–",
        powerCo2: e0 ? tonneRange(lowCo2, highCo2) : "–",
        money: any ? rupeeRange(waterMoney + lowMoney, waterMoney + highMoney) : "–",
        co2: any ? tonneRange(waterCo2 + lowCo2, waterCo2 + highCo2) : "–"
      };
      outs.forEach(function (o) { o.textContent = fmt[o.getAttribute("data-out")]; });
      box.classList.toggle("has-result", any);
      if (more) more.href = "calculator.html?w=" + (W.v || "") + "&e=" + (E.v || "") + "#calc";
      if (note) note.hidden = !small;
      if (rates) rates.textContent = "₹" + group(WR.v, 2) + " per kilolitre · ₹" + group(PR.v, 2) + " per unit";
      // carry the daily water figure into the questionnaire ("Daily water demand" field)
      document.querySelectorAll('a[href*="docs.google.com/forms"]').forEach(function (l) {
        var base = l.getAttribute("data-base") || l.getAttribute("href").split("?")[0];
        l.setAttribute("data-base", base);
        l.href = W.state === "ok" ? base + "?usp=pp_url&" + FORM_WATER_FIELD + "=" + encodeURIComponent(W.v + " KLD") : base;
      });
      if (say) {                                            // one short, delayed announcement for screen readers
        clearTimeout(sayTimer);
        var errs = Array.prototype.map.call(box.querySelectorAll(".calc-hint.is-error"), function (h) { return h.textContent; }).join(" ");
        sayTimer = setTimeout(function () { say.textContent = (errs ? errs + " " : "") + (any ? "You could save " + fmt.money + " a year. " : "") + (small ? "We work with sites using 50 KLD or more." : ""); }, 700);
      }
    }
    box.addEventListener("input", update);
    box.addEventListener("click", function (e) {
      var p = e.target.closest && e.target.closest("[data-pick]");
      if (!p || !q("w")) return;
      q("w").value = p.getAttribute("data-pick"); q("w").focus(); update();
    });
    box.addEventListener("focusout", function (e) {
      var el = e.target;
      if (el.getAttribute("data-in") !== "e") return;
      var r = read("e");  // "5 lakh" becomes 5,00,000
      if (r.state === "ok") el.value = Math.round(r.v).toLocaleString("en-IN");
    });
    box.addEventListener("change", update);
    update();
  });
})();
