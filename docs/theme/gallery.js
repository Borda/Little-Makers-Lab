const search = document.querySelector("input");
const cards = [...document.querySelectorAll("article")];
const normalize = text => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().trim();
search.hidden = false;
search.addEventListener("input", () => {
  const term = normalize(search.value);
  for (const card of cards) {
    card.hidden = !normalize(card.querySelector("h3").textContent).includes(term);
  }
  document.querySelector("#empty").hidden = cards.some(card => !card.hidden);
});

const dialog = document.querySelector("dialog");
const tabs = dialog.querySelectorAll("[data-kind]");
const sheet = dialog.querySelector(".sheet");
const image = sheet.querySelector("img");
for (const tab of tabs) {
  tab.addEventListener("click", () => {
    for (const option of tabs) option.setAttribute("aria-pressed", String(option === tab));
    image.src = dialog.dataset.image + "-" + tab.dataset.kind + ".jpg";
    image.alt = dialog.querySelector("strong").textContent + " · " + tab.textContent;
    sheet.scrollTop = 0;
  });
}
for (const link of document.querySelectorAll(".sample")) {
  link.addEventListener("click", event => {
    if (!dialog.showModal || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const card = link.closest("article");
    dialog.dataset.image = card.querySelector("[data-image]").dataset.image;
    dialog.querySelector("strong").textContent = card.querySelector("h3").textContent;
    dialog.querySelector("#open").href = link.href;
    tabs[0].click();
    dialog.showModal();
  });
}
dialog.addEventListener("click", event => {
  if (event.target === dialog) dialog.close();
});
