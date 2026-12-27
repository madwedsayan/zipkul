(function () {
  "use strict";

  /* Tabs */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  function select(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { select(t); history.replaceState(null, "", "#" + t.getAttribute("aria-controls")); });
    t.addEventListener("keydown", function (e) {
      var n = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : null;
      if (n === null) return;
      e.preventDefault();
      select(tabs[(n + tabs.length) % tabs.length], true);
    });
  });
  var hash = location.hash.slice(1);
  tabs.forEach(function (t) { if (t.getAttribute("aria-controls") === hash) select(t); });

  /* Helpers */
  function val(form, id) {
    var raw = form.querySelector("#" + id).value.replace(/[,₹\s]/g, "");
    if (raw === "") return 0;
    var n = Number(raw);
    return isNaN(n) ? NaN : n;
  }
  function rs(n) { return (n < 0 ? "−" : "") + "₹" + Math.abs(n).toLocaleString("en-IN", { maximumFractionDigits: 2 }); }
  function pct(n) { return n.toLocaleString("en-IN", { maximumFractionDigits: 1 }) + "%"; }
  function show(id, html) { var el = document.getElementById(id); el.innerHTML = html; el.hidden = false; }
  function row(label, value, note) { return '<div class="r"><span>' + label + '</span><b>' + value + '</b>' + (note ? '<small>' + note + '</small>' : "") + '</div>'; }
  var cta = '<p class="result-cta">Want a second pair of eyes on these numbers? <a class="text-link" href="contact.html?service=unsure">Talk to Zipkul</a></p>';

  var SAMPLE = {
    margin: { "m-price": 799, "m-cost": 300, "m-pack": 15, "m-fee": 12, "m-fixed": 20, "m-ship": 70, "m-ad": 40, "m-ret": 10, "m-retship": 70, "m-unrec": 30, "m-units": 200 },
    ads: { "a-spend": 10000, "a-orders": 60, "a-price": 799, "a-cost": 300, "a-fee": 12, "a-ship": 70 }
  };
  document.querySelectorAll("[data-sample]").forEach(function (b) {
    b.addEventListener("click", function () {
      var form = b.closest("form"), set = SAMPLE[form.dataset.calc];
      Object.keys(set).forEach(function (k) { form.querySelector("#" + k).value = set[k]; });
      var out = document.getElementById(form.dataset.calc + "-out");
      out.innerHTML = '<p class="sample-note">Sample numbers only. Replace them with your own, then press Work it out.</p>';
      out.hidden = false;
    });
  });
  document.querySelectorAll("form.calc").forEach(function (f) {
    f.addEventListener("reset", function () { var o = document.getElementById(f.dataset.calc + "-out"); o.hidden = true; o.innerHTML = ""; });
  });

  /* Margin */
  var mf = document.querySelector('[data-calc="margin"]');
  mf.addEventListener("submit", function (e) {
    e.preventDefault();
    var P = val(mf, "m-price"), L = val(mf, "m-cost"), K = val(mf, "m-pack"), f = val(mf, "m-fee") / 100, X = val(mf, "m-fixed"),
        S = val(mf, "m-ship"), A = val(mf, "m-ad"), r = val(mf, "m-ret") / 100, RS = val(mf, "m-retship"), u = val(mf, "m-unrec") / 100, N = val(mf, "m-units");
    var all = [P, L, K, f, X, S, A, r, RS, u, N];
    if (all.some(isNaN) || all.some(function (v) { return v < 0; })) return show("margin-out", '<p class="err">Please use numbers only, and no negative values.</p>');
    if (!P) return show("margin-out", '<p class="err">Please enter your selling price.</p>');
    if (f >= 1 || r >= 1 || u > 1) return show("margin-out", '<p class="err">Fee and return rate must be below 100%, and the unrecoverable share cannot be above 100%.</p>');
    var kept = (1 - r) * (P - L - f * P - X);
    var returned = r * (-RS - u * L);
    var profit = kept + returned - K - S - A;
    var be = ((K + S + A + r * (RS + u * L)) / (1 - r) + L + X) / (1 - f);
    show("margin-out",
      row("Profit per order dispatched", rs(profit), profit < 0 ? "You lose money on each order at these numbers." : "") +
      row("Margin on selling price", pct(profit / P * 100)) +
      row("Break-even selling price", rs(be), "The price at which profit per order is zero.") +
      row("Profit for " + N.toLocaleString("en-IN") + " orders a month", rs(profit * N)) +
      '<details class="how"><summary>How this was worked out</summary><p>Per order dispatched: kept orders earn price − cost − fee − fixed fee. Returned orders lose return shipping plus the unrecoverable share of cost, and we assume the marketplace fee is refunded. Packaging, shipping and ad cost apply to every order. Check how your marketplace treats fees on returns.</p></details>' + cta);
  });

  /* Ads */
  var af = document.querySelector('[data-calc="ads"]');
  af.addEventListener("submit", function (e) {
    e.preventDefault();
    var spend = val(af, "a-spend"), orders = val(af, "a-orders"), P = val(af, "a-price"), L = val(af, "a-cost"), f = val(af, "a-fee") / 100, S = val(af, "a-ship");
    var all = [spend, orders, P, L, f, S];
    if (all.some(isNaN) || all.some(function (v) { return v < 0; })) return show("ads-out", '<p class="err">Please use numbers only, and no negative values.</p>');
    if (!spend || !orders || !P) return show("ads-out", '<p class="err">Please enter ad spend, orders and selling price.</p>');
    if (f >= 1) return show("ads-out", '<p class="err">Fee must be below 100%.</p>');
    var rev = orders * P, roas = rev / spend, acos = spend / rev * 100, contrib = P - L - f * P - S, beAcos = contrib / P * 100, net = orders * contrib - spend;
    show("ads-out",
      row("ROAS", roas.toLocaleString("en-IN", { maximumFractionDigits: 2 }) + "×", "Revenue ÷ ad spend = " + rs(rev) + " ÷ " + rs(spend)) +
      row("ACOS", pct(acos), "Ad spend ÷ revenue") +
      row("Break-even ACOS", pct(beAcos), contrib <= 0 ? "Each order loses money before ads, so no ad spend can pay back." : "Contribution per order before ads, " + rs(contrib) + ", ÷ price") +
      row("Net profit after ads", rs(net), net < 0 ? "These ads are not paying back at these numbers." : "Orders × contribution − ad spend") + cta);
  });

  /* Readiness */
  var rf = document.querySelector('[data-calc="ready"]');
  rf.addEventListener("submit", function (e) {
    e.preventDefault();
    var qs = window.READY_QS || [], yes = 0, gaps = [], unanswered = 0;
    qs.forEach(function (q, i) {
      var c = rf.querySelector('input[name="q' + (i + 1) + '"]:checked');
      if (!c) unanswered++; else if (c.value === "1") yes++; else gaps.push(q);
    });
    if (unanswered) return show("ready-out", '<p class="err">Please answer all eight questions.</p>');
    var head = yes >= 7 ? "You look close to ready." : yes >= 4 ? "A few gaps to close first." : "Start with the basics.";
    var list = gaps.length ? '<p class="muted">Not yet ticked:</p><ul>' + gaps.map(function (g) { return "<li>" + g + "</li>"; }).join("") + "</ul>" : "";
    var text = "Hello Zipkul, I did the readiness check. " + yes + " of " + qs.length + " yes." + (gaps.length ? " Not yet: " + gaps.join(" ") : "");
    show("ready-out", '<p class="r-head">' + head + " (" + yes + " of " + qs.length + ")</p>" + list +
      '<p class="result-cta">This is a self-check, not a verdict. <a class="text-link" href="https://wa.me/917838169219?text=' + encodeURIComponent(text) + '" target="_blank" rel="noopener">Send this to Zipkul on WhatsApp</a></p>');
  });
})();
