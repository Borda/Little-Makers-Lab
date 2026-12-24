for (const finder of document.querySelectorAll(".finder")) {
  const form = finder.querySelector("form");
  const fields = form.elements;
  const count = finder.querySelector(".finder-count strong");
  const empty = finder.querySelector(".finder-count span");
  const more = finder.querySelector("[data-more]");
  const PAGE = 24;
  let shown = PAGE;
  const normalize = text => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().trim();
  const words = input => normalize(input.value).split(/\s+/);

  // Index once. Keep material matches separate so tools cannot satisfy the material filter.
  const cards = Array.from(finder.querySelectorAll("li"), card => {
    const { material, tools } = card.dataset;
    const title = card.querySelector("strong").textContent;
    const chapter = card.querySelector("small").textContent;
    return { card, material: normalize(material), text: normalize([title, chapter, material, tools].join(" ")) };
  });

  let matches = [];

  function filterLabs() {
    const query = words(fields.query);
    const materials = words(fields.material);
    const chapter = fields.chapter?.value;
    const collection = fields.collection?.value;
    const age = Number(fields.age.value);
    const minutes = Number(fields.minutes.value);
    const difficulty = fields.difficulty.value;
    matches = [];
    for (const { card, material, text } of cards) {
      const lab = card.dataset;
      const rejected = Boolean(
        (chapter && chapter !== lab.chapter) ||
        (collection && !lab.collections.split(" ").includes(collection)) ||
        (age && (age < Number(lab.ageMin) || age > Number(lab.ageMax))) ||
        (minutes && Number(lab.minutes) > minutes) ||
        (difficulty && difficulty !== lab.difficulty) ||
        !materials.every(word => material.includes(word)) ||
        !query.every(word => text.includes(word))
      );
      if (!rejected) matches.push(card);
      card.hidden = rejected || matches.length > shown;
    }
    count.textContent = matches.length;
    empty.hidden = matches.length > 0;
    more.hidden = matches.length <= shown;
  }

  // The return link must work even after following several step anchors inside a guide.
  finder.addEventListener("click", event => {
    if (!event.target.closest(".finder-grid a")) return;
    const filters = Object.fromEntries(new FormData(form));
    history.replaceState({ filters, shown }, "");
    try {
      sessionStorage.setItem(location.pathname, JSON.stringify({ filters, shown }));
    } catch {
      // Browser Back still restores history state when storage is disabled.
    }
  });
  const selects = [...form.querySelectorAll("select")];
  const catalogue = Boolean(fields.collection);

  function update() {
    filterLabs();
    if (!catalogue) return;

    // Share only validated choices. Free-text searches stay in the current tab.
    const url = new URL(location.href);
    const selected = new URLSearchParams();
    for (const field of selects) {
      if (field.value) {
        selected.set(field.name, field.value);
        url.searchParams.set(field.name, field.value);
      } else {
        url.searchParams.delete(field.name);
      }
    }
    if (url.href !== location.href) history.replaceState(null, "", url);
    for (const note of finder.querySelectorAll("[data-selection]")) {
      note.hidden = ![fields.minutes.value, fields.collection.value].includes(note.dataset.selection);
    }
    for (const link of document.querySelectorAll(".languages a")) link.search = selected.toString();
    const address = document.querySelector(".share input");
    const shared = new URL(address.defaultValue);
    shared.search = selected.toString();
    address.value = shared.href;
  }

  // Every new selection starts with a short page again.
  form.addEventListener("input", () => {
    shown = PAGE;
    update();
  });
  more.addEventListener("click", () => {
    const first = matches[shown];
    shown += PAGE;
    update();
    first.querySelector("a").focus();
  });

  function surprise() {
    const card = matches[Math.floor(Math.random() * matches.length)];
    if (card) card.querySelector("a").click();
  }

  form.querySelector("[data-surprise]").addEventListener("click", surprise);
  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("reset", () => {
    shown = PAGE;
    const url = new URL(location.href);
    if (url.hash === "#results") url.hash = "";
    history.replaceState(null, "", url);
    requestAnimationFrame(update);
  });
  window.addEventListener("pageshow", update);

  const params = new URLSearchParams(location.search);
  let saved = history.state;
  if (!saved?.filters && location.hash === "#results" && !params.size) {
    try {
      saved = JSON.parse(sessionStorage.getItem(location.pathname));
      sessionStorage.removeItem(location.pathname);
    } catch {
      // A direct visit or blocked storage starts with the complete catalogue.
    }
  }
  for (const [name, value] of Object.entries(saved?.filters || {})) {
    if (fields.namedItem(name)) fields.namedItem(name).value = value;
  }
  shown = saved?.shown || PAGE;
  if (catalogue) {
    // The homepage form hands over free text once. The address then drops it, so shared links and
    // visit counts never contain what somebody typed.
    if (params.has("query")) {
      fields.query.value = params.get("query");
      const url = new URL(location.href);
      url.searchParams.delete("query");
      history.replaceState(null, "", url);
    }
    for (const field of selects) {
      const value = params.get(field.name);
      if ([...field.options].some(option => option.value === value)) field.value = value;
    }
  }
  form.hidden = false;
  form.querySelector("details").open = ["collection", "difficulty", "material"].some(name => fields[name].value);
  update();
  if (location.hash === "#surprise") {
    // Return from the surprise to the catalogue, never to another surprise.
    history.replaceState(null, "", location.pathname + location.search);
    surprise();
  }
}
