/* Savings calculator. Same formulas as the Ecophoria calculator (ecophoria.in/calculate-savings):
   water: annual = litres/day x 300 days; saved = 50%; energy in that water = 30 kWh per 1,000 litres; CO2 = 0.8 kg per kWh
   power: annual = kWh/month x 12; efficiency measures 15% + renewables 20%; CO2 = saved kWh x 4 (source energy) x 0.8 kg
   Rupees: water saved x your rate per KL, power saved x your rate per unit (defaults are editable). */
(function () {
  var F = { days: 300, waterSave: 0.5, kwhPerKL: 30, co2PerKwh: 0.8, ecm: 0.15, renew: 0.2, sourceFactor: 4 };

  function num(el) { var v = el ? parseFloat(String(el.value).replace(/,/g, "")) : NaN; return isFinite(v) && v > 0 ? v : 0; }
  function indian(n, unit) {
    if (n >= 1e7) return (n / 1e7).toFixed(n >= 1e8 ? 0 : 1) + " crore" + (unit ? " " + unit : "");
    if (n >= 1e5) return (n / 1e5).toFixed(n >= 1e6 ? 0 : 1) + " lakh" + (unit ? " " + unit : "");
    return Math.round(n).toLocaleString("en-IN") + (unit ? " " + unit : "");
  }
  function rupees(n) {
    if (n >= 1e7) return "₹" + (n / 1e7).toFixed(2) + " crore";
    if (n >= 1e5) return "₹" + (n / 1e5).toFixed(1) + " lakh";
    return "₹" + Math.round(n).toLocaleString("en-IN");
  }

  function compute(w, e, wr, pr) {
    var waterYear = w * F.days, waterSaved = waterYear * F.waterSave;
    var waterKwh = waterSaved * F.kwhPerKL / 1000, waterCo2 = waterKwh * F.co2PerKwh;
    var powerYear = e * 12, ecm = powerYear * F.ecm, ren = powerYear * F.renew, powerSaved = ecm + ren;
    var powerCo2 = powerSaved * F.sourceFactor * F.co2PerKwh;
    return {
      waterYear: waterYear, waterSaved: waterSaved, waterKwh: waterKwh, waterCo2: waterCo2,
      powerYear: powerYear, ecm: ecm, ren: ren, powerSaved: powerSaved, powerCo2: powerCo2,
      co2Tonnes: (waterCo2 + powerCo2) / 1000,
      money: (waterSaved / 1000) * wr + powerSaved * pr, waterMoney: (waterSaved / 1000) * wr, powerMoney: powerSaved * pr
    };
  }

  document.querySelectorAll("[data-calc]").forEach(function (box) {
    var q = function (k) { return box.querySelector('[data-in="' + k + '"]'); };
    var outs = box.querySelectorAll("[data-out]");
    var more = box.querySelector("[data-more]");
    var note = box.querySelector("[data-note]");
    var params = new URLSearchParams(location.search);
    if (params.get("w") && q("w")) q("w").value = params.get("w");
    if (params.get("e") && q("e")) q("e").value = params.get("e");

    function update() {
      var w = num(q("w")), e = num(q("e"));
      var wr = q("wr") ? num(q("wr")) : 100, pr = q("pr") ? num(q("pr")) : 10;
      var r = compute(w, e, wr, pr);
      var fmt = {
        waterSaved: w ? indian(r.waterSaved, "litres") : "–",
        waterYear: w ? indian(r.waterYear, "litres") : "–",
        waterKwh: w ? indian(r.waterKwh, "kWh") : "–",
        waterCo2: w ? indian(r.waterCo2, "kg") : "–",
        powerYear: e ? indian(r.powerYear, "kWh") : "–",
        ecm: e ? indian(r.ecm, "kWh") : "–",
        ren: e ? indian(r.ren, "kWh") : "–",
        powerSaved: e ? indian(r.powerSaved, "kWh") : "–",
        powerCo2: e ? indian(r.powerCo2, "kg") : "–",
        co2: (w || e) ? (r.co2Tonnes >= 1 ? Math.round(r.co2Tonnes).toLocaleString("en-IN") + " tonnes" : Math.round(r.co2Tonnes * 1000) + " kg") : "–",
        money: (w || e) ? rupees(r.money) : "–",
        waterMoney: w ? rupees(r.waterMoney) : "–",
        powerMoney: e ? rupees(r.powerMoney) : "–"
      };
      outs.forEach(function (o) { o.textContent = fmt[o.getAttribute("data-out")]; });
      box.classList.toggle("has-result", !!(w || e));
      if (more) more.href = "calculator.html?w=" + (w || "") + "&e=" + (e || "") + "#calc";
      if (note) note.hidden = !(w && w < 50000);
    }
    box.addEventListener("input", update);
    update();
  });
})();
