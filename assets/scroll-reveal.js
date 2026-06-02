(function () {
  function initReveal() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      return;
    }

    var selectors = [
      "main section",
      ".product-card",
      ".article-card",
      ".benefit-card",
      ".stat-card",
      ".form-card",
      ".contact-card",
      ".article-body > section",
      ".article-body img",
      ".category-card",
      ".faq-item"
    ];

    var items = Array.prototype.slice.call(document.querySelectorAll(selectors.join(",")));

    items = items.filter(function (el) {
      return !el.closest(".site-header") &&
             !el.closest(".language-switcher") &&
             !el.classList.contains("no-reveal");
    });

    items.forEach(function (el, index) {
      el.classList.add("reveal-on-scroll");
      el.classList.add("reveal-delay-" + ((index % 4)));
    });

    if (!("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.12,
      rootMargin: "0px 0px -8% 0px"
    });

    items.forEach(function (el) { observer.observe(el); });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initReveal);
  } else {
    initReveal();
  }
})();