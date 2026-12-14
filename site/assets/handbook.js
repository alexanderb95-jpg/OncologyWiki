(function () {
  "use strict";
  const BOOKMARKS = "med-onc-handbook.bookmarks.v1";
  const NOTES = "med-onc-handbook.notes.v1";
  const script = Array.from(document.scripts).find(function (s) { return /\/handbook\.js(?:\?|$)/.test(s.src); });
  const base = new URL("../", script ? script.src : document.baseURI);
  const article = document.querySelector("article[data-chapter-path]");
  const context = {
    title: article ? article.dataset.chapterTitle : "Handbook-wide review",
    path: article ? article.dataset.chapterPath : "index.html",
    source: article ? article.dataset.chapterSource : "Handbook home",
    url: window.location.href
  };
  const dialog = document.getElementById("review-dialog");
  const input = document.getElementById("review-note");
  const status = document.getElementById("review-status");
  let unsavedSelection = "";

  function read(key) {
    try { const data = JSON.parse(localStorage.getItem(key) || "[]"); return Array.isArray(data) ? data : []; }
    catch (_) { return []; }
  }
  function write(key, data) {
    try { localStorage.setItem(key, JSON.stringify(data)); return true; }
    catch (_) { return false; }
  }
  function announce(message) { if (status) status.textContent = message; }
  function validPath(path) {
    return typeof path === "string" && /^[a-zA-Z0-9_/-]+\.html$/.test(path) && !path.split("/").includes("..");
  }
  function link(path, title) {
    const a = document.createElement("a");
    a.href = new URL(path, base).href;
    a.textContent = title;
    return a;
  }
  function bookmarks() {
    return read(BOOKMARKS).filter(function (item) { return item && validPath(item.path) && typeof item.title === "string"; });
  }
  function renderBookmarks() {
    const all = bookmarks();
    const button = document.getElementById("chapter-save");
    if (button) {
      const saved = all.some(function (x) { return x.path === context.path; });
      button.textContent = saved ? "Saved chapter" : "Save chapter";
      button.setAttribute("aria-pressed", String(saved));
    }
    const list = document.getElementById("saved-chapters-list");
    if (list) {
      list.replaceChildren();
      if (!all.length) {
        const li = document.createElement("li"); li.textContent = "Use “Save chapter” on a chapter to keep it here."; list.appendChild(li);
      }
      all.forEach(function (item) { const li = document.createElement("li"); li.appendChild(link(item.path, item.title)); list.appendChild(li); });
    }
  }
  function notes() {
    return read(NOTES).filter(function (n) { return n && typeof n.id === "string" && typeof n.text === "string" && validPath(n.path); });
  }
  function renderNotes() {
    const list = document.getElementById("review-notes-list"); if (!list) return;
    list.replaceChildren();
    const all = notes();
    if (!all.length) { const li = document.createElement("li"); li.textContent = "No saved review notes yet."; list.appendChild(li); }
    all.forEach(function (note) {
      const li = document.createElement("li");
      const heading = document.createElement("p"); heading.appendChild(link(note.path, note.title || "Chapter"));
      const time = document.createElement("span"); time.className = "meta"; time.textContent = " · " + new Date(note.created).toLocaleDateString(); heading.appendChild(time);
      const body = document.createElement("p"); body.className = "saved-note-text"; body.textContent = note.text;
      const remove = document.createElement("button"); remove.className = "handbook-button"; remove.type = "button"; remove.textContent = "Remove note";
      remove.addEventListener("click", function () {
        if (write(NOTES, notes().filter(function (n) { return n.id !== note.id; }))) { renderNotes(); announce("Note removed."); }
        else announce("Browser storage is unavailable; the note was not removed.");
      });
      li.append(heading, body, remove); list.appendChild(li);
    });
  }
  async function copy(text) {
    try { if (navigator.clipboard && navigator.clipboard.writeText) { await navigator.clipboard.writeText(text); return true; } }
    catch (_) { /* Use the selection-based fallback. */ }
    const field = document.createElement("textarea"); field.value = text; field.setAttribute("readonly", "");
    field.style.position = "fixed"; field.style.opacity = "0";
    (dialog && dialog.open ? dialog : document.body).appendChild(field); field.select();
    let success = false; try { success = document.execCommand("copy"); } catch (_) { /* Report failure. */ }
    field.remove(); return success;
  }
  function editRequest() {
    return "Please revise Alex’s Med-Onc Handbook.\n\nChapter: " + context.title + "\nPage: " + context.url + "\nCanonical source: " + context.source +
      "\n\nRequested change:\n" + input.value.trim() +
      "\n\nPreserve existing content outside this request. Apply the handbook’s primary-source citation standards before changing clinical claims. Verify numbers, population, comparator, endpoint, and supporting passage; label unavailable or abstract-only evidence. Update paired counseling when relevant, record the review scope/date, rebuild, and publish the revised handbook.";
  }
  document.querySelectorAll("[data-review-open]").forEach(function (button) {
    button.addEventListener("click", function () {
      const selected = String(window.getSelection() || "").trim();
      if (selected && selected !== unsavedSelection && !input.value.trim()) { input.value = "Passage:\n“" + selected.slice(0, 10000) + "”\n\nSuggested change:\n"; unsavedSelection = selected; }
      document.getElementById("review-context").textContent = context.title;
      renderNotes(); announce("");
      if (dialog && typeof dialog.showModal === "function") { dialog.showModal(); input.focus(); }
    });
  });
  const save = document.getElementById("review-save");
  if (save) save.addEventListener("click", function () {
    const text = input.value.trim(); if (!text) { announce("Write a note first."); input.focus(); return; }
    const all = notes();
    const note = { id: typeof crypto.randomUUID === "function" ? crypto.randomUUID() : Date.now().toString(36) + Math.random().toString(36).slice(2), title: context.title, path: context.path, source: context.source, url: context.url, text: text, created: new Date().toISOString() };
    if (!write(NOTES, [note].concat(all))) { announce("Browser storage is unavailable. Copy or export your request instead."); return; }
    renderNotes(); announce("Saved in this browser. Copy the request into your handbook chat to apply it.");
  });
  const copyButton = document.getElementById("review-copy");
  if (copyButton) copyButton.addEventListener("click", async function () {
    if (!input.value.trim()) { announce("Write a proposed change first."); input.focus(); return; }
    announce(await copy(editRequest()) ? "Copied. Paste into your handbook chat for revision." : "Could not access the clipboard. Select and copy the note manually.");
  });
  const exportButton = document.getElementById("review-export");
  if (exportButton) exportButton.addEventListener("click", function () {
    const blob = new Blob([JSON.stringify({ handbook: "Alex’s Med-Onc Handbook", exported: new Date().toISOString(), notes: notes() }, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob); const a = document.createElement("a"); a.href = url; a.download = "med-onc-handbook-review-notes.json"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    announce("Exported saved notes. Unsaved text is not included.");
  });
  const saveChapter = document.getElementById("chapter-save");
  if (saveChapter) saveChapter.addEventListener("click", function () {
    let all = bookmarks(); const exists = all.some(function (x) { return x.path === context.path; });
    all = all.filter(function (x) { return x.path !== context.path; });
    if (!exists) all.unshift({ path: context.path, title: context.title });
    if (write(BOOKMARKS, all)) renderBookmarks();
    else { saveChapter.textContent = "Browser storage unavailable"; }
  });
  const print = document.getElementById("chapter-print"); if (print) print.addEventListener("click", function () { window.print(); });
  const nav = document.querySelector(".chapter-navigation"); if (nav && window.matchMedia("(max-width: 800px)").matches) nav.open = false;
  window.addEventListener("storage", function () { renderBookmarks(); renderNotes(); });
  renderBookmarks();
})();
