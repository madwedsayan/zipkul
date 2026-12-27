(function () {
  "use strict";

  var WA_NUMBER = "917838169219";

  /* Header shadow on scroll */
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (header) header.classList.toggle("scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Mobile menu */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  function setMenu(open) {
    if (!toggle || !nav) return;
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.querySelector(".nav-toggle-text").textContent = open ? "Close" : "Menu";
    nav.classList.toggle("open", open);
    document.body.classList.toggle("nav-open", open);
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      setMenu(toggle.getAttribute("aria-expanded") !== "true");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        setMenu(false);
        toggle.focus();
      }
    });
    window.matchMedia("(min-width: 1000px)").addEventListener("change", function (mq) {
      if (mq.matches) setMenu(false);
    });
  }

  /* Gentle scroll reveal */
  var items = document.querySelectorAll(".reveal, .reveal-stagger, .unlock");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  /* Unlock sequence: each block lights up in order, restarting the order for blocks that scroll in later */
  var blocks = document.querySelectorAll(".unlock > *");
  if ("IntersectionObserver" in window) {
    var io2 = new IntersectionObserver(function (entries) {
      var hits = entries.filter(function (e) { return e.isIntersecting; }).map(function (e) { return e.target; });
      hits.sort(function (a, b) { return a.compareDocumentPosition(b) & 4 ? -1 : 1; });
      hits.forEach(function (el, k) {
        el.style.setProperty("--i", k);
        el.classList.add("in");
        io2.unobserve(el);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.15 });
    blocks.forEach(function (el) { io2.observe(el); });
  } else {
    blocks.forEach(function (el) { el.classList.add("in"); });
  }

  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Reading progress bar */
  if (!reduce) {
    var bar = document.createElement("div");
    bar.className = "progress";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    var ticking = false;
    var setBar = function () {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = "scaleX(" + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ")";
      ticking = false;
    };
    window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(setBar); } }, { passive: true });
    setBar();
  }

  /* Count-up for the founder numbers (9+, 10+, ₹7 Cr) */
  if (!reduce && "IntersectionObserver" in window) {
    var counters = document.querySelectorAll(".stats .big");
    var io3 = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        io3.unobserve(entry.target);
        var el = entry.target, text = el.textContent;
        var m = text.match(/\d+/);
        if (!m) return;
        var end = parseInt(m[0], 10), start = performance.now(), dur = 1400;
        el.setAttribute("aria-label", text);
        (function tick(now) {
          var t = Math.min(1, (now - start) / dur);
          var eased = 1 - Math.pow(1 - t, 3);
          el.textContent = text.replace(m[0], String(Math.round(end * eased)));
          if (t < 1) requestAnimationFrame(tick); else el.textContent = text;
        })(start);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { io3.observe(el); });
  }

  /* Consultation prompt: appears after a few seconds, stays away once dismissed */
  var consult = document.getElementById("consult");
  if (consult) {
    var KEY = "zipkul-consult-dismissed";
    var dismissed = false;
    try { dismissed = sessionStorage.getItem(KEY) === "1"; } catch (e) {}
    if (!dismissed) {
      window.setTimeout(function () { consult.hidden = false; }, 12000);
    }
    consult.querySelector(".consult-later").addEventListener("click", function () {
      consult.hidden = true;
      try { sessionStorage.setItem(KEY, "1"); } catch (e) {}
    });
  }

  /* Contact form → WhatsApp */
  var form = document.getElementById("contact-form");
  if (!form) return;

  var serviceSelect = form.querySelector("#service");
  var params = new URLSearchParams(window.location.search);
  var wanted = params.get("service");
  if (wanted && serviceSelect) {
    Array.prototype.forEach.call(serviceSelect.options, function (opt) {
      if (opt.dataset.key === wanted) serviceSelect.value = opt.value;
    });
  }

  function showError(input, message) {
    var err = document.getElementById(input.id + "-error");
    input.setAttribute("aria-invalid", message ? "true" : "false");
    if (err) {
      err.textContent = message || "";
      err.classList.toggle("show", !!message);
    }
  }

  function validate() {
    var ok = true;
    var name = form.elements.name;
    var phone = form.elements.phone;
    var email = form.elements.email;

    if (!name.value.trim()) { showError(name, "Please tell us your name."); ok = false; }
    else showError(name, "");

    var digits = phone.value.replace(/\D/g, "");
    if (!digits) { showError(phone, "Please add a phone number so we can reach you."); ok = false; }
    else if (digits.length < 10 || digits.length > 13) { showError(phone, "Please check the phone number. It should have 10 digits."); ok = false; }
    else showError(phone, "");

    var ev = email.value.trim();
    if (ev && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(ev)) { showError(email, "Please check the email address."); ok = false; }
    else showError(email, "");

    return ok;
  }

  ["name", "phone", "email"].forEach(function (n) {
    form.elements[n].addEventListener("blur", function () {
      if (this.getAttribute("aria-invalid") === "true") validate();
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validate()) {
      var firstBad = form.querySelector('[aria-invalid="true"]');
      if (firstBad) firstBad.focus();
      return;
    }

    var f = form.elements;
    var lines = ["Hello Zipkul, I'd like to talk about growing my business online.", ""];
    lines.push("Name: " + f.name.value.trim());
    if (f.business.value.trim()) lines.push("Business name: " + f.business.value.trim());
    lines.push("Phone: " + f.phone.value.trim());
    if (f.email.value.trim()) lines.push("Email: " + f.email.value.trim());
    if (f.service.value) lines.push("Service needed: " + f.service.value);
    if (f.message.value.trim()) { lines.push(""); lines.push("Message: " + f.message.value.trim()); }

    var url = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));

    var status = document.getElementById("form-status");
    var fallback = document.getElementById("wa-fallback");
    if (fallback) fallback.href = url;
    if (status) {
      status.classList.add("show");
      status.focus();
    }

    /* Send the details to Zipkul by email (Netlify Forms), whatever happens with WhatsApp */
    try {
      var body = new URLSearchParams(new FormData(form)).toString();
      fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: body, keepalive: true }).catch(function () {});
    } catch (err) {}

    var win = window.open(url, "_blank");
    if (win) win.opener = null;
    else window.location.href = url;
  });
})();
