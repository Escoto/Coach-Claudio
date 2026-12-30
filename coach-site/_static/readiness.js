// The readiness check on the home page. Without this script, the page shows a fixed example.
// The limits come from the thresholds.readiness and thresholds.acwr cards. conf.py checks that they still match.
(() => {
  const box = document.querySelector(".readiness-check");
  if (!box) return;
  const [ready, load] = box.querySelectorAll(".gauge input");
  const verdict = box.querySelector(".check-verdict p");

  // [zone number, words beside the value, color]
  const readyZone = (v) =>
    v < 40 ? [0, "below 40: easy at most", "stop"] :
    v < 60 ? [1, "40-60: reduce", "care"] :
    v <= 80 ? [2, "60-80: go", "go"] : [3, "above 80: go", "go"];
  const loadZone = (v) =>
    v < 0.8 ? [0, "below 0.8: low", "care"] :
    v <= 1.3 ? [1, "0.8-1.3: on target", "go"] :
    v <= 1.5 ? [2, "1.3-1.5: caution", "care"] : [3, "above 1.5: warning", "stop"];

  // Readiness decides. The load ratio never decides alone, so it only adds a check.
  const decide = (r, l) => {
    if (r === 0) return ["Easy at most", "A short, easy session or rest. You choose.", "stop"];
    if (r === 1) return ["Reduce", "Replace the threshold session with an easy one.", "care"];
    if (l === 3) return ["Check first", "Is pain, recovery or your longest session a problem? Then reduce the load.", "care"];
    if (l === 2) return ["Execute", "Do the session as planned. Watch pain and recovery.", "go"];
    if (l === 0) return ["Execute", "Do the session as planned. Your recent load is low.", "go"];
    return ["Execute", r === 3 ? "A good day for hard work." : "Do the session as planned.", "go"];
  };

  const show = (input, digits, zone) => {
    const [number, words, color] = zone;
    const value = Number(input.value).toFixed(digits);
    const gauge = input.parentElement;
    const line = input.closest(".check-row").querySelector("p");
    gauge.dataset.color = color;
    gauge.querySelector("b").style.left = `${(100 * input.value) / input.max}%`;
    gauge.querySelectorAll("i").forEach((part, n) => part.classList.toggle("on", n === number));
    line.querySelector("strong").textContent = value;
    line.querySelector("em").textContent = words;
    input.setAttribute("aria-valuetext", `${value}, ${words}`);
    return number;
  };

  const update = () => {
    const r = show(ready, 0, readyZone(Number(ready.value)));
    const l = show(load, 2, loadZone(Number(load.value)));
    const [word, text, color] = decide(r, l);
    verdict.parentElement.dataset.color = color;
    verdict.querySelector("strong").textContent = word;
    verdict.querySelector("em").textContent = text;
  };

  verdict.setAttribute("role", "status");
  box.addEventListener("input", update);
  update();
})();
