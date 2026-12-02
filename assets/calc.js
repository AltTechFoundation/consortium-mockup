/* Savings calculator.
   Water (client workings, "241120 | Ecophoria Calculator" sheet 3): KLD x 360 days a year; 40% saved;
          energy in that water = 3 kWh per KL (pumping and treatment, pump efficiency 60–70%); CO2 = 0.8 kg per kWh; rupees = KL saved x rate per KL.
   Power (AltTech rule of thumb): the monthly power bill in rupees. Savings run from 15% (efficiency measures)
          to 35% (with rooftop solar; anything above 15% needs solar). Units = bill / rate per unit;
          CO2 = units saved x 4 (source energy) x 0.8 kg. */
(function () {
  var F = { waterSave: 0.4, kwhPerKL: 3, co2PerKwh: 0.8, powerLow: 0.15, powerHigh: 0.35, sourceFactor: 4 };
  var LIMITS = { w: 100000, e: 500000000, wr: 5000, pr: 100 };          // sanity ceilings
  var DEFAULTS = { wr: 100, pr: 10, days: 360 };
  var HINTS = { w: "1 KLD = 1,000 litres a day", e: "The total on your monthly power bill", wr: "Tanker or municipal rate", pr: "Turns your bill into units, for the carbon figure" };
  var FORM_WATER_FIELD = "entry.627196070";                               // Google Form: "Daily water demand"

  var group = function (n, digits) { return n.toLocaleString("en-IN", { maximumFractionDigits: digits }); };
  function indian(n, unit) {
    var u = unit ? " " + unit : "";
    if (n >= 1e7) return group(n / 1e7, n >= 1e9 ? 0 : 1) + " crore" + u;
    if (n >= 1e5) return group(n / 1e5, n >= 1e6 ? 0 : 1) + " lakh" + u;
    return group(Math.round(n), 0) + u;
  }
  function rupees(n) {
    if (n >= 1e7) return "₹" + group(n / 1e7, n >= 1e9 ? 0 : 2) + " crore";
    if (n >= 1e5) return "₹" + group(n / 1e5, 1) + " lakh";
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
  function tonnes(kg) { var t = kg / 1000; return t >= 1 ? group(Math.round(t), 0) : String(Math.round(kg)) + " kg"; }

  document.querySelectorAll("[data-calc]").forEach(function (box) {
    var q = function (k) { return box.querySelector('[data-in="' + k + '"]'); };
    var outs = box.querySelectorAll("[data-out]");
    var more = box.querySelector("[data-more]");
    var note = box.querySelector("[data-note]");
    var say = box.querySelector("[data-say]");
    var sayTimer;

    // Read one field: returns {v, state}; shows a hint or an error under the field
    function read(k) {
      var el = q(k);
      if (!el) return { v: DEFAULTS[k] || 0, state: "absent" };
      var raw = String(el.value).replace(/,/g, "").trim();
      var hint = box.querySelector('[data-hint="' + k + '"]');
      var setHint = function (msg, bad) {
        el.setAttribute("aria-invalid", bad ? "true" : "false");
        if (hint) { hint.textContent = msg; hint.classList.toggle("is-error", !!bad); }
      };
      if (raw === "") {
        if (k === "wr" || k === "pr") { setHint("Using ₹" + DEFAULTS[k] + (k === "wr" ? " per KL" : " per unit"), false); return { v: DEFAULTS[k], state: "default" }; }
        setHint(HINTS[k] || "", false); return { v: 0, state: "empty" };
      }
      var v = parseFloat(raw);
      if (!isFinite(v) || v <= 0) { setHint("Enter a number above zero", true); return { v: 0, state: "bad" }; }
      if (LIMITS[k] && v > LIMITS[k]) { setHint("That looks too high. Check the units (" + (k === "w" ? "KLD" : "₹") + ")", true); return { v: 0, state: "bad" }; }
      setHint(k === "w" ? "= " + indian(v * 1000, "litres") + " a day" : k === "e" ? "= " + rupees(v * 12) + " a year" : (HINTS[k] || ""), false);
      return { v: v, state: "ok" };
    }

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
      var w0 = !!w, e0 = !!E.v, any = w0 || e0;
      var fmt = {
        waterSaved: w0 ? indian(waterSaved, "litres") : "–", waterYear: w0 ? indian(waterYear, "litres") : "–",
        waterKwh: w0 ? indian(waterKwh, "kWh") : "–", waterCo2: w0 ? indian(waterCo2, "kg") : "–",
        waterMoney: w0 ? rupees(waterMoney) : "–",
        powerYear: e0 ? rupees(billYear) : "–",
        ecm: e0 ? rupees(ecmMoney) : "–", ren: e0 ? "up to " + rupees(solarMoney) : "–",
        powerMoney: e0 ? rupeeRange(lowMoney, highMoney) : "–",
        powerSaved: e0 ? unitRange(lowKwh, highKwh, "kWh") : "–",
        powerCo2: e0 ? unitRange(lowCo2, highCo2, "kg") : "–",
        money: any ? rupeeRange(waterMoney + lowMoney, waterMoney + highMoney) : "–",
        co2: any ? (function () { var a = tonnes(waterCo2 + lowCo2), b = tonnes(waterCo2 + highCo2); return /kg$/.test(b) ? joinRange(a, b) : (a === b ? a : a + "–" + b) + " tonnes"; })() : "–"
      };
      outs.forEach(function (o) { o.textContent = fmt[o.getAttribute("data-out")]; });
      box.classList.toggle("has-result", any);
      if (more) more.href = "calculator.html?w=" + (W.v || "") + "&e=" + (E.v || "") + "#calc";
      if (note) note.hidden = !(W.state === "ok" && W.v < 50);
      // carry the daily water figure into the questionnaire ("Daily water demand" field)
      box.querySelectorAll('a[href*="docs.google.com/forms"]').forEach(function (l) {
        var base = l.getAttribute("data-base") || l.getAttribute("href").split("?")[0];
        l.setAttribute("data-base", base);
        l.href = W.state === "ok" ? base + "?usp=pp_url&" + FORM_WATER_FIELD + "=" + encodeURIComponent(W.v + " KLD") : base;
      });
      if (say) {                                            // one short, delayed announcement for screen readers
        clearTimeout(sayTimer);
        sayTimer = setTimeout(function () { say.textContent = any ? "You could save " + fmt.money + " a year." : ""; }, 700);
      }
    }
    box.addEventListener("input", update);
    box.addEventListener("change", update);
    update();
  });
})();
