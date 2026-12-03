/* Optional reading preference. Notes and disclosures also work without JavaScript. */
(function () {
  "use strict";

  function initializeHighlights() {
    var button = document.getElementById("highlight-toggle");
    if (!button) return;

    function render(enabled) {
      document.body.classList.toggle("no-highlights", !enabled);
      button.setAttribute("aria-pressed", String(enabled));
      button.textContent = enabled ? "Highlights on" : "Highlights off";
    }

    render(true);
    button.addEventListener("click", function () {
      render(button.getAttribute("aria-pressed") !== "true");
    });
    document.documentElement.classList.add("umpje-enhanced");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeHighlights, { once: true });
  } else {
    initializeHighlights();
  }
}());
