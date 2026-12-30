// The light/dark button. A click is handled by the PyData theme, which uses data-mode.
// This script only keeps data-mode on the opposite of the current theme.
(() => {
  const root = document.documentElement;
  // First visit: follow the system before the page shows. The PyData theme does this too, but later.
  if (!["light", "dark"].includes(root.dataset.theme)) {
    root.dataset.theme = matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  const sync = () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    document.querySelectorAll(".theme-toggle").forEach((button) => {
      button.dataset.mode = next;
      button.classList.remove("active");
      button.title = `Switch to ${next} theme`;
      button.setAttribute("aria-label", button.title);
    });
  };
  document.addEventListener("DOMContentLoaded", sync);
  new MutationObserver(sync).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
})();
