for (const viewer of document.querySelectorAll("[data-step-viewer]")) {
  const steps = Array.from(viewer.querySelectorAll(".lab-steps > li"));
  const groups = viewer.querySelectorAll("[data-step-group]");
  const controls = viewer.querySelector("[data-step-controls]");
  const navigation = viewer.querySelector("[data-step-nav]");
  const previous = viewer.querySelector("[data-step-prev]");
  const next = viewer.querySelector("[data-step-next]");
  const progress = viewer.querySelector("[data-step-progress]");
  const toggle = viewer.querySelector("[data-step-toggle]");
  let current = 0;
  let showAll = false;

  // Keep the entire sequence in the document so links and printing can still use it.
  function renderSteps() {
    steps.forEach((step, index) => {
      step.toggleAttribute("data-step-inactive", !showAll && index !== current);
      if (!showAll && index === current) step.setAttribute("aria-current", "step");
      else step.removeAttribute("aria-current");
    });
    for (const group of groups) {
      group.toggleAttribute("data-step-inactive", !showAll && !group.contains(steps[current]));
    }
    previous.setAttribute("aria-disabled", current === 0);
    next.setAttribute("aria-disabled", current === steps.length - 1);
    progress.textContent = `${current + 1} / ${steps.length}`;
    navigation.hidden = showAll;
    toggle.textContent = showAll ? toggle.dataset.stepByStep : toggle.dataset.showAll;
  }

  // Reveal the destination before following a troubleshooting link to a hidden step.
  function revealLinkedStep(scroll) {
    const index = steps.findIndex((step) => `#${step.id}` === location.hash);
    if (index < 0) return;
    const wasHidden = steps[index].hasAttribute("data-step-inactive");
    current = index;
    renderSteps();
    if (scroll && wasHidden) steps[current].scrollIntoView();
  }

  if (steps.length < 2) continue;

  previous.addEventListener("click", () => {
    if (current === 0) return;
    current -= 1;
    renderSteps();
  });
  next.addEventListener("click", () => {
    if (current === steps.length - 1) return;
    current += 1;
    renderSteps();
  });
  toggle.addEventListener("click", () => {
    showAll = !showAll;
    renderSteps();
  });
  window.addEventListener("hashchange", () => revealLinkedStep(true));
  document.addEventListener("click", (event) => {
    const link = event.target.closest('a[href^="#"]');
    if (link?.hash === location.hash) revealLinkedStep(false);
  });

  revealLinkedStep(false);
  renderSteps();
  controls.hidden = false;
}
