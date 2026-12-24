(function () {
  var SKIP_FIRST_HEADERS = new Set([
    "at a glance",
    "quick reference",
    "stat",
    "property",
  ]);

  var EMPTY_VALUES = new Set(["", "-", "—", "------", "none", "n/a"]);

  function parseAcNumber(text) {
    var cleaned = text.trim();
    if (EMPTY_VALUES.has(cleaned.toLowerCase())) {
      return null;
    }
    var pair = cleaned.match(/^([+-]?\d[\d,]*(?:\.\d+)?)\s*(?:C|\/)\s*([+-]?\d[\d,]*(?:\.\d+)?)?$/i);
    if (pair) {
      var first = parseFloat(pair[1].replace(/,/g, ""));
      var second = pair[2] ? parseFloat(pair[2].replace(/,/g, "")) : 0;
      if (!Number.isNaN(first)) {
        return [first, Number.isNaN(second) ? 0 : second];
      }
    }
    var single = cleaned.match(/^([+-]?\d[\d,]*(?:\.\d+)?)(?:\s*C)?$/i);
    if (single) {
      var val = parseFloat(single[1].replace(/,/g, ""));
      if (!Number.isNaN(val)) {
        return [val, 0];
      }
    }
    return null;
  }

  function registerParser() {
    if (typeof Tablesort === "undefined" || Tablesort._acNumberRegistered) {
      return;
    }
    Tablesort._acNumberRegistered = true;
    Tablesort.extend(
      "ac-number",
      function (item) {
        return parseAcNumber(item) !== null;
      },
      function (a, b) {
        var pa = parseAcNumber(a);
        var pb = parseAcNumber(b);
        if (pa === null && pb === null) return 0;
        if (pa === null) return 1;
        if (pb === null) return -1;
        if (pa[0] !== pb[0]) return pa[0] - pb[0];
        return pa[1] - pb[1];
      }
    );
  }

  function initSortableTables() {
    if (typeof Tablesort === "undefined") {
      return;
    }
    registerParser();
    var tables = document.querySelectorAll("article table:not([class])");
    tables.forEach(function (table) {
      if (table.dataset.sortableInit === "1") {
        return;
      }
      var thead = table.querySelector("thead");
      var tbody = table.querySelector("tbody");
      if (!thead || !tbody) {
        return;
      }
      var rows = tbody.querySelectorAll("tr");
      if (rows.length < 2) {
        return;
      }
      var headers = thead.querySelectorAll("th");
      if (!headers.length) {
        return;
      }
      var firstText = headers[0].textContent.trim().toLowerCase();
      if (SKIP_FIRST_HEADERS.has(firstText)) {
        return;
      }
      headers.forEach(function (th) {
        th.setAttribute("role", "columnheader");
      });
      table.classList.add("sortable-table");
      table.dataset.sortableInit = "1";
      new Tablesort(table);
    });
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(initSortableTables);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initSortableTables);
  } else {
    initSortableTables();
  }
})();
