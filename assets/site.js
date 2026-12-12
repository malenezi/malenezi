/* Site behaviour: navigation, on-this-page links, back to top, gentle reveal,
   insight filters, publication filtering. */
(function () {
  "use strict";

  /* ---- mobile navigation ---- */
  var btn = document.querySelector(".menu-btn");
  var nav = document.getElementById("primary-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        nav.classList.remove("open");
        btn.setAttribute("aria-expanded", "false");
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        btn.setAttribute("aria-expanded", "false");
        btn.focus();
      }
    });
  }

  /* ---- "More" menu: click, Escape, outside click, arrow keys ---- */
  var more = document.querySelector(".nav-more");
  if (more) {
    var mbtn = more.querySelector(".nav-more__btn");
    var links = Array.prototype.slice.call(more.querySelectorAll(".nav-sub a"));
    var setMore = function (open) {
      more.classList.toggle("open", open);
      mbtn.setAttribute("aria-expanded", String(open));
    };
    mbtn.addEventListener("click", function () { setMore(!more.classList.contains("open")); });
    document.addEventListener("click", function (e) { if (!more.contains(e.target)) setMore(false); });
    more.addEventListener("focusout", function (e) { if (!more.contains(e.relatedTarget)) setMore(false); });
    more.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { setMore(false); mbtn.focus(); return; }
      if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
      e.preventDefault();
      setMore(true);
      var i = links.indexOf(document.activeElement);
      var next = e.key === "ArrowDown" ? (i + 1) % links.length : (i <= 0 ? links.length - 1 : i - 1);
      links[next].focus();
    });
  }

  /* ---- back to top ---- */
  var top = document.querySelector(".to-top");
  if (top) {
    var onScroll = function () { top.classList.toggle("is-on", window.scrollY > 700); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---- on-this-page navigation: mark the section in view ---- */
  var subLinks = Array.prototype.slice.call(document.querySelectorAll(".subnav a[href^='#']"));
  if (subLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    subLinks.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        subLinks.forEach(function (a) { a.classList.remove("is-active"); a.removeAttribute("aria-current"); });
        var a = byId[entry.target.id];
        if (a) { a.classList.add("is-active"); a.setAttribute("aria-current", "true"); }
      });
    }, { rootMargin: "-25% 0px -65% 0px" });
    Object.keys(byId).forEach(function (id) {
      var el = document.getElementById(id);
      if (el) spy.observe(el);
    });
  }

  /* ---- reveal on scroll (skipped when reduced motion is requested) ---- */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var targets = document.querySelectorAll(".reveal");
  if (!reduce && "IntersectionObserver" in window) {
    /* failsafe: never leave content hidden if the observer never fires */
    setTimeout(function () {
      targets.forEach(function (el) { el.classList.add("is-in"); });
    }, 3000);
  }
  if (reduce || !("IntersectionObserver" in window)) {
    targets.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    targets.forEach(function (el) { io.observe(el); });
  }

  /* ---- copy-to-clipboard buttons (speaker kit) and print button ---- */
  Array.prototype.forEach.call(document.querySelectorAll("[data-copy]"), function (b) {
    var label = b.textContent;
    b.addEventListener("click", function () {
      var el = document.querySelector(b.getAttribute("data-copy"));
      if (!el || !navigator.clipboard) return;
      navigator.clipboard.writeText(el.innerText.trim()).then(function () {
        b.textContent = "Copied";
        setTimeout(function () { b.textContent = label; }, 1600);
      });
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll("[data-print]"), function (b) {
    b.addEventListener("click", function () { window.print(); });
  });

  /* ---- insights: filter by topic and by language ---- */
  var tchips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-theme]"));
  var lchips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-lang]"));
  if (tchips.length || lchips.length) {
    var tcount = document.getElementById("theme-count");
    var tbase = tcount ? tcount.textContent : "";
    var state = { theme: "all", lang: "all" };
    var applyInsights = function () {
      var shown = 0;
      Array.prototype.forEach.call(document.querySelectorAll(".ins-year"), function (group) {
        var any = false;
        Array.prototype.forEach.call(group.querySelectorAll("[data-theme-item]"), function (li) {
          var ok = (state.theme === "all" || li.getAttribute("data-theme-item") === state.theme) &&
                   (state.lang === "all" || li.getAttribute("data-lang-item") === state.lang);
          li.hidden = !ok;
          if (ok) { any = true; shown++; }
        });
        group.hidden = !any;
      });
      if (tcount) {
        tcount.textContent = state.theme === "all" && state.lang === "all"
          ? tbase
          : shown + (shown === 1 ? " essay matches" : " essays match") + " this selection.";
      }
    };
    var wire = function (chips, key, attr) {
      chips.forEach(function (chip) {
        chip.addEventListener("click", function () {
          state[key] = chip.getAttribute(attr);
          chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
          applyInsights();
        });
      });
    };
    wire(tchips, "theme", "data-theme");
    wire(lchips, "lang", "data-lang");
  }

  /* ---- publications: search + filter ---- */
  var list = document.getElementById("pub-list");
  var dataEl = document.getElementById("pub-data");
  if (!list || !dataEl) return;

  var items = [];
  try { items = JSON.parse(dataEl.textContent); } catch (err) { items = []; }

  var LABEL = { journal: "Journal article", conference: "Conference paper", chapter: "Book chapter", preprint: "Working paper" };
  var search = document.getElementById("pub-search");
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-kind]"));
  var countEl = document.getElementById("pub-count");
  var kind = "all";

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function authorMarkup(a) {
    if (!a) return "";
    return esc(a).replace(/Mamdouh Alenezi/g, "<em>Mamdouh Alenezi</em>");
  }

  function render(rows) {
    if (!rows.length) {
      list.innerHTML = '<li class="empty">No publications match that search.</li>';
    } else {
      list.innerHTML = rows.map(function (p) {
        var links = [];
        if (p.doi) links.push('<a href="' + esc(p.doi) + '" rel="noopener" target="_blank">DOI</a>');
        else if (p.url) {
          var label = /arxiv\.org/i.test(p.url) ? "arXiv" : "Publisher";
          links.push('<a href="' + esc(p.url) + '" rel="noopener" target="_blank">' + label + "</a>");
        }
        if (p.pdf) links.push('<a href="' + esc(p.pdf) + '" rel="noopener" target="_blank">PDF</a>');
        var head = p.doi || p.url
          ? '<a href="' + esc(p.doi || p.url) + '" rel="noopener" target="_blank">' + esc(p.title) + "</a>"
          : esc(p.title);
        return '<li class="pub">' +
          '<span class="pub__year">' + (p.year ? esc(p.year) : "&mdash;") + "</span>" +
          "<div><h3 class=\"pub__title\">" + head +
            '<span class="pub__kind' + (p.kind === "preprint" ? " badge--working" : "") + '">' +
            esc(LABEL[p.kind] || p.kind) + "</span></h3>" +
            (p.authors ? '<p class="pub__meta">' + authorMarkup(p.authors) + "</p>" : "") +
            (p.venue ? '<p class="pub__meta">' + esc(p.venue) + "</p>" : "") +
            (links.length ? '<p class="pub__links">' + links.join("") + "</p>" : "") +
          "</div></li>";
      }).join("");
    }
    if (countEl) {
      var noun = kind === "all"
        ? (rows.length === 1 ? " work" : " works")
        : " · " + (LABEL[kind] || kind) + (rows.length === 1 ? "" : "s");
      countEl.textContent = rows.length + (kind === "all" ? noun : (rows.length === 1 ? " work" : " works") + noun);
    }
  }

  function apply() {
    var q = (search && search.value || "").trim().toLowerCase();
    var rows = items.filter(function (p) {
      if (kind !== "all" && p.kind !== kind) return false;
      if (!q) return true;
      return (p.title + " " + p.authors + " " + p.venue + " " + (p.year || "")).toLowerCase().indexOf(q) > -1;
    });
    var RANK = { journal: 0, conference: 0, chapter: 0, preprint: 1 };
    rows.sort(function (a, b) {
      return (b.year || 0) - (a.year || 0) ||
             (RANK[a.kind] || 0) - (RANK[b.kind] || 0);
    });
    render(rows);
  }

  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      kind = chip.getAttribute("data-kind");
      chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
      apply();
    });
  });
  if (search) {
    var t;
    search.addEventListener("input", function () {
      clearTimeout(t);
      t = setTimeout(apply, 120);
    });
  }
  apply();
})();
