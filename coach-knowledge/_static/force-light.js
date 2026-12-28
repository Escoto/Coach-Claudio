// Dark theme is switched off for now (see conf.py). This also resets a browser
// that saved "dark" before the switch button was hidden.
localStorage.setItem("mode", "light");
localStorage.setItem("theme", "light");
document.documentElement.dataset.mode = "light";
document.documentElement.dataset.theme = "light";
