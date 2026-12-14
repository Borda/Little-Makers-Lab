(() => {
  const key = "little-makers-lab-language";
  const switcher = document.querySelector(".languages");
  const links = new Map();
  for (const link of switcher.querySelectorAll("a[lang]")) {
    links.set(link.lang, link);
    // Keep ordinary link navigation working even when browser storage is disabled.
    const rememberLanguage = event => {
      if (event.defaultPrevented || (event.type === "auxclick" && event.button !== 1)) return;
      try {
        window.localStorage.setItem(key, link.lang);
      } catch {
        // The link still takes the reader to the requested language.
      }
    };
    link.addEventListener("click", rememberLanguage);
    link.addEventListener("auxclick", rememberLanguage);
  }

  if (!switcher.hasAttribute("data-language-entry")) return;
  let savedLanguage;
  try {
    savedLanguage = window.localStorage.getItem(key);
  } catch {
    // Browser preferences are still available when storage is disabled.
  }
  const languages = navigator.languages?.length ? navigator.languages : [navigator.language || ""];
  const browserLanguage = languages
    .map(language => language.toLowerCase())
    .map(code => links.get(code) || links.get(code.split("-")[0]))
    .find(Boolean);
  const choice = links.get(savedLanguage) || browserLanguage || links.get(document.documentElement.lang);
  const destination = new URL(choice.href);
  destination.search = location.search;
  destination.hash = location.hash;
  location.replace(destination.href);
})();
