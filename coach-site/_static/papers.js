// The filters of the paper list on the Research page. Without this script, the page shows all papers.
(() => {
  const search = document.querySelector(".paper-search");
  if (!search) return;
  const rows = [...document.querySelectorAll(".paper-list li")];
  // "Jyväskylä" and "jyvaskyla" are the same word here.
  const plain = (text) => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
  const texts = rows.map((row) => plain(row.textContent));
  const update = () => {
    const topic = document.querySelector('[name="topic"]:checked').value;
    const words = plain(search.value).split(/\s+/).filter(Boolean);
    let shown = 0;
    rows.forEach((row, n) => {
      const match = (!topic || row.dataset.topic === topic) && words.every((word) => texts[n].includes(word));
      row.hidden = !match;
      shown += match;
    });
    document.querySelector(".paper-none").hidden = shown > 0;
  };
  document.querySelector(".papers .library-tools").addEventListener("input", update);
  update();
})();
