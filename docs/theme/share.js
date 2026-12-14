const printGuide = document.querySelector("[data-print]");
if (printGuide) {
  printGuide.hidden = false;
  printGuide.onclick = () => window.print();
}
const address = document.querySelector(".share input");
const copy = document.querySelector("[data-copy]");
const share = document.querySelector("[data-share]");
copy.hidden = false;
copy.onclick = async () => {
  try {
    await navigator.clipboard.writeText(address.value);
    copy.querySelector("span").textContent = copy.dataset.done;
  } catch {
    address.hidden = false;
    address.select();
  }
};
if (navigator.share) {
  share.hidden = false;
  share.onclick = async () => {
    try {
      await navigator.share({ title: document.title, url: address.value });
    } catch (error) {
      if (error.name !== "AbortError") address.hidden = false;
    }
  };
}
