// The Projects hub's facets (layouts/projects/list.html): Show, Hub, and
// You can take, one choice each, combined. Every count says what pressing
// that choice would show given the other two; a choice that would show
// nothing dims and ignores the press, and pressing a chosen one again
// releases it. Cards carry data-show, data-category (the hub), and
// data-take; each year is a [data-filter-group], hidden once emptied; the
// head rail's count follows. The state lives in ?show=, ?hub=, and ?take=
// (an older ?category= link means ?hub=).
//
// The facets render twice, in the rail and in the phone sheet (a <dialog>
// behind the Filter key under the dek); both sets of buttons stay in step.
// Under the key, a chip for each choice removes it.
// docs/styleguide.md, Page by Page: Projects hub.
(() => {
  const root = document.querySelector("[data-facets-root]");
  if (!root) return;

  const FACETS = ["show", "hub", "take"];
  const controls = Array.from(root.querySelectorAll("button[data-facet]"));
  const groups = Array.from(root.querySelectorAll("[data-filter-group]"));
  const items = Array.from(root.querySelectorAll(".card[data-show]")).map((el) => ({
    el,
    show: el.dataset.show,
    hub: el.dataset.category || "",
    take: (el.dataset.take || "").split(" ").filter(Boolean),
  }));

  // The values each facet offers, and the words for its chips.
  const labels = {};
  FACETS.forEach((facet) => (labels[facet] = {}));
  controls.forEach((c) => (labels[c.dataset.facet][c.dataset.value] = c.dataset.label));

  const state = { show: "", hub: "", take: "" };

  const matches = (item, s) =>
    (!s.show || item.show === s.show) && (!s.hub || item.hub === s.hub) && (!s.take || item.take.includes(s.take));

  const noun = (shown) => {
    const concepts = shown.filter((item) => item.show === "concepts").length;
    const n = shown.length;
    if ((n && concepts === n) || state.show === "concepts") return n === 1 ? "concept" : "concepts";
    if (!items.some((item) => item.show === "concepts") || concepts === 0) return n === 1 ? "project" : "projects";
    return "projects and concepts";
  };

  const sheet = root.querySelector(".facets-sheet");
  const bar = root.querySelector("[data-facets-bar]");
  const chips = root.querySelector("[data-facets-chips]");
  const keyCount = root.querySelector(".facets-key-count");
  const result = root.querySelector("[data-facets-result]");
  const empty = root.querySelector("[data-facets-empty]");

  const render = () => {
    const shown = items.filter((item) => matches(item, state));
    const visible = new Set(shown.map((item) => item.el));
    items.forEach((item) => (item.el.hidden = !visible.has(item.el)));
    groups.forEach((group) => {
      group.hidden = !Array.from(group.querySelectorAll(".card[data-show]")).some((el) => visible.has(el));
    });
    // A card's hub (.filter-key) steps aside while one hub is chosen.
    document.documentElement.toggleAttribute("data-filtered", Boolean(state.hub));

    controls.forEach((c) => {
      const facet = c.dataset.facet;
      const value = c.dataset.value;
      const n = items.filter((item) => matches(item, { ...state, [facet]: value })).length;
      const on = state[facet] === value;
      c.setAttribute("aria-pressed", on ? "true" : "false");
      c.setAttribute("aria-disabled", n === 0 && !on ? "true" : "false");
      c.querySelector(".n").textContent = n;
    });

    const words = noun(shown);
    root.querySelectorAll(".count[data-singular]").forEach((count) => {
      count.innerHTML = `<span class="n">${shown.length}</span> ${words}`;
    });
    if (result) result.textContent = `Show ${shown.length} ${words}`;
    if (empty) empty.hidden = shown.length > 0;

    const chosen = FACETS.filter((facet) => state[facet]);
    root.querySelectorAll("[data-facet-clear]").forEach((clear) => {
      if (clear.closest("[data-facets-empty]")) return;
      clear.hidden = chosen.length === 0;
    });
    root.querySelectorAll("[data-door]").forEach((door) => (door.hidden = door.dataset.door !== state.hub));
    if (keyCount) keyCount.innerHTML = chosen.length ? ` · <span class="n">${chosen.length}</span>` : "";
    if (chips) {
      chips.replaceChildren(
        ...chosen.map((facet) => {
          const chip = document.createElement("button");
          chip.type = "button";
          chip.className = "facets-chip";
          chip.dataset.remove = facet;
          chip.setAttribute("aria-label", `Remove ${labels[facet][state[facet]]}`);
          chip.innerHTML = `${labels[facet][state[facet]]}<span aria-hidden="true"> ×</span>`;
          return chip;
        })
      );
    }
  };

  const save = () => {
    const url = new URL(window.location.toString());
    url.searchParams.delete("category");
    FACETS.forEach((facet) => {
      if (state[facet]) url.searchParams.set(facet, state[facet]);
      else url.searchParams.delete(facet);
    });
    window.history.replaceState({}, "", url);
  };

  const set = (facet, value) => {
    state[facet] = value;
    save();
    render();
  };

  // The address's choices, where the page offers them.
  const params = new URLSearchParams(window.location.search);
  FACETS.forEach((facet) => {
    const value = params.get(facet) ?? (facet === "hub" ? params.get("category") : null);
    if (value && value in labels[facet]) state[facet] = value;
  });
  if (params.has("category")) save();
  render();
  if (bar) bar.hidden = false;
  // The head count changes as the facets do; say so.
  root.querySelectorAll(".count[data-singular]").forEach((count) => count.setAttribute("aria-live", "polite"));

  root.addEventListener("click", (event) => {
    const control = event.target.closest("button[data-facet]");
    if (control) {
      if (control.getAttribute("aria-disabled") === "true") return;
      const facet = control.dataset.facet;
      const value = control.dataset.value;
      set(facet, state[facet] === value && value ? "" : value);
      return;
    }
    const chip = event.target.closest("button[data-remove]");
    if (chip) {
      set(chip.dataset.remove, "");
      return;
    }
    if (event.target.closest("[data-facet-clear]")) {
      FACETS.forEach((facet) => (state[facet] = ""));
      save();
      render();
      return;
    }
    if (sheet && event.target.closest(".facets-key")) {
      sheet.showModal();
      return;
    }
    if (sheet && (event.target.closest("[data-sheet-close]") || event.target === sheet)) {
      sheet.close();
    }
  });
})();
