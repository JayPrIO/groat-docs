// Search over a small index that is only fetched when someone searches.
(() => {
  const box = document.querySelector("dialog.search"), input = box.querySelector("input"), list = box.querySelector("ol"), none = box.querySelector(".none");
  const wide = matchMedia("(min-width: 900px)"), menu = document.querySelector(".menu");
  if (menu) { const set = () => { menu.open = wide.matches; }; set(); wide.addEventListener("change", set); }
  let pages, at = 0;

  const open = async () => {
    if (!box.open) box.showModal();
    input.select();
    if (pages) return;
    try { pages = (await (await fetch(box.dataset.index)).json()).map(p => ({ ...p, title: p.t.toLowerCase(), text: `${p.d} ${p.x}`.replace(/\s+/g, " ") })); draw(); }
    catch { none.textContent = "Search could not load. Check your connection and try again."; }
  };
  const score = (p, words) => { let n = 0; const low = p.text.toLowerCase(); for (const w of words) { const k = low.split(w).length - 1; if (p.title.includes(w)) n += 20; else if (!k) return 0; n += Math.min(k, 8); } return n; };
  const part = (p, w) => { const i = Math.max(p.text.toLowerCase().indexOf(w), 0), from = i > 50 ? p.text.indexOf(" ", i - 50) + 1 : 0; return (from ? "…" : "") + p.text.slice(from, from + 130) + "…"; };
  const mark = i => { at = i; [...list.children].forEach((x, k) => x.firstChild.classList.toggle("on", k === i)); list.children[i]?.scrollIntoView({ block: "nearest" }); };
  const draw = () => {
    if (!pages) return;
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    const hits = words.length ? pages.map(p => [score(p, words), p]).filter(h => h[0]).sort((a, b) => b[0] - a[0]).slice(0, 8) : [];
    list.replaceChildren(...hits.map(([, p]) => {
      const li = document.createElement("li"), a = document.createElement("a"), b = document.createElement("b"), s = document.createElement("span");
      a.href = p.u; b.textContent = p.s ? `${p.s}: ${p.t}` : p.t; s.textContent = part(p, words[0]); a.append(b, s); li.append(a); return li;
    }));
    none.textContent = words.length && !hits.length ? "Nothing found. Try a shorter word." : ""; mark(0);
  };

  for (const b of document.querySelectorAll("[data-search]")) { b.hidden = false; b.addEventListener("click", open); }
  input.addEventListener("input", draw);
  box.addEventListener("click", e => { if (e.target === box) box.close(); });
  box.addEventListener("keydown", e => {
    const n = list.children.length;
    if (e.key === "ArrowDown" && n) { e.preventDefault(); mark((at + 1) % n); }
    else if (e.key === "ArrowUp" && n) { e.preventDefault(); mark((at + n - 1) % n); }
    else if (e.key === "Enter" && n && e.target === input) { e.preventDefault(); list.children[at].firstChild.click(); }
  });
  document.addEventListener("keydown", e => {
    const typing = /^(input|textarea|select)$/i.test(e.target.tagName);
    if ((e.key === "/" && !typing && !e.metaKey && !e.ctrlKey) || (e.key.toLowerCase() === "k" && (e.metaKey || e.ctrlKey))) { e.preventDefault(); open(); }
  });
})();
