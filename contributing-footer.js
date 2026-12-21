/*
 * Contributing footer for the Dify docs.
 *
 * Mintlify auto-includes any .js file in the content directory on every page,
 * after the page becomes interactive. This script injects an "Edit this page"
 * and "Report an issue" bar below the previous/next links, inside the text
 * column, deriving the GitHub edit URL from the current path at runtime. It
 * replaces the per-page sections previously baked in by
 * tools/contributing_in_page.py.
 */
(function () {
  var REPO = "https://github.com/langgenius/dify-docs";
  var BRANCH = "main";
  var ISSUE_URL = REPO + "/issues/new?template=docs.yml";
  var FOOTER_ID = "dify-contributing-footer";

  var LABELS = {
    en: { edit: "Edit this page", report: "Report an issue" },
    zh: { edit: "编辑此页面", report: "提交问题" },
    ja: { edit: "このページを編集する", report: "問題を報告する" }
  };

  // Derive language + GitHub edit URL from the current path, or null to skip.
  function pathInfo() {
    var clean = window.location.pathname.replace(/^\/+|\/+$/g, "");
    if (!clean) return null;
    var segs = clean.split("/");
    if (segs.length < 2) return null; // need a language segment plus a page
    var lang = LABELS[segs[0]] ? segs[0] : "en";
    // API endpoint pages are generated from the OpenAPI spec and have no MDX
    // file to edit, so they get the report link only. The API guides are MDX.
    var generated =
      clean.indexOf("/api-reference/") !== -1 &&
      clean.indexOf("/api-reference/guides/") === -1;
    return {
      lang: lang,
      editUrl: generated ? null : REPO + "/edit/" + BRANCH + "/" + clean + ".mdx"
    };
  }

  // Lucide icons (pen, flag), inline so the bar needs no icon font.
  var ICONS = {
    edit: '<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/>',
    report: '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>'
  };

  function link(href, text, icon) {
    var a = document.createElement("a");
    a.href = href;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    a.innerHTML =
      '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" ' +
      'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
      ICONS[icon] + "</svg>";
    a.appendChild(document.createTextNode(text));
    return a;
  }

  function buildFooter(info) {
    var labels = LABELS[info.lang];
    var bar = document.createElement("div");
    bar.id = FOOTER_ID;
    bar.setAttribute("data-path", window.location.pathname);
    // Styling lives in style.css (#dify-contributing-footer).
    if (info.editUrl) bar.appendChild(link(info.editUrl, labels.edit, "edit"));
    bar.appendChild(link(ISSUE_URL, labels.report, "report"));
    return bar;
  }

  // Idempotent: ensure exactly one bar exists for the current page.
  function ensureFooter() {
    var info = pathInfo();
    var existing = document.getElementById(FOOTER_ID);
    // The bar sits right below the previous/next links, inside the text
    // column. Pages without them (the home pages, the Use and Deploy overview
    // pages, the 404 page) get no bar; the observer re-runs while a page is
    // still rendering them.
    var pagination = document.getElementById("pagination");

    if (!info || !pagination || !pagination.parentNode) {
      if (existing && existing.parentNode) existing.parentNode.removeChild(existing);
      return;
    }
    // Already placed for this path, in the right spot? Leave it (prevents
    // observer loops).
    if (
      existing &&
      existing.getAttribute("data-path") === window.location.pathname &&
      existing.previousElementSibling === pagination
    ) return;
    if (existing && existing.parentNode) existing.parentNode.removeChild(existing);
    pagination.parentNode.insertBefore(buildFooter(info), pagination.nextSibling);
  }

  function debounce(fn, ms) {
    var t;
    return function () {
      clearTimeout(t);
      t = setTimeout(fn, ms);
    };
  }

  function start() {
    ensureFooter();
    // Re-run on any DOM change: covers the initial async render and Mintlify's
    // client-side (SPA) navigation between pages.
    var run = debounce(ensureFooter, 150);
    new MutationObserver(run).observe(document.body, { childList: true, subtree: true });
    // Backup: catch route changes even if they don't trigger a large mutation.
    var lastPath = window.location.pathname;
    setInterval(function () {
      if (window.location.pathname !== lastPath) {
        lastPath = window.location.pathname;
        ensureFooter();
      }
    }, 500);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
