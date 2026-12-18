"use strict";
/* Accueil « on s'entraîne sur quoi ? » : un thème, un temps, puis un programme à suivre. */
const stepHref = (s) => (s.kind === "lesson" ? "#/lesson/" : "#/exercise/") + s.id;
const STEP_KIND = { lesson: "📚 Cours", exercise: "🧪 Exercice", review: "🔁 Révision" };
const minLeft = () => Math.max(0, Math.ceil((S.programEnd - Date.now()) / 60000));
const leftText = () => minLeft() ? `⏱ ${minLeft()} min restantes` : "⏰ Temps écoulé";

/* petit rappel dans la barre de gauche */
function programMini() {
  const p = S.program;
  if (!p) return "";
  const cur = p.steps[p.current], done = p.steps.filter((s) => s.status !== "todo").length;
  return `<div style="border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:10px">
    <div><b>🎯 ${esc(p.title)}</b> · ${done}/${p.steps.length}</div>
    ${cur ? `<div class="muted" data-left>${leftText()}</div><a class="btn sm" style="display:block;margin-top:8px;text-align:center" href="${stepHref(cur)}">▶ ${esc(cur.title)}</a>`
      : '<a href="#/program">✅ Programme terminé !</a>'}</div>`;
}
setInterval(() => { if (S && S.program) document.querySelectorAll("[data-left]").forEach((e) => { e.textContent = leftText(); }); }, 15000);

/* affiché sous le verdict quand une étape vient d'être réussie */
function programNext() {
  const cur = S.program.steps[S.program.current];
  return `<div class="tipbox">🎯 <b>Ton programme</b> — ${cur ? `étape suivante : <a class="btn sm" href="${stepHref(cur)}">▶ ${esc(cur.title)}</a> <span class="muted">${leftText()}</span>`
    : 'terminé, bravo ! <a class="btn sm" href="#/program">Voir le bilan</a>'}</div>`;
}

function viewProgram() { return S.program ? showProgram() : askProgram(); }

function askProgram() {
  let theme = null;
  const cards = [{ id: "auto", icon: "🎲", title: "Choisis pour moi", desc: "La suite de ton parcours, là où tu t'es arrêté." },
    ...S.themes, { id: "review", icon: "🔁", title: "Réviser", desc: "Refaire ce que tu as validé il y a longtemps." }];
  $("#main").innerHTML = `<h1>Alors, on s'entraîne sur quoi ?</h1>
    <p class="muted">Choisis un thème, puis ton temps : je te prépare un programme à suivre.</p>
    <div class="grid g3">${cards.map((t) => `
      <button class="card lesson pick" data-t="${t.id}" aria-pressed="false">
        <span class="lic">${t.icon}</span><b>${esc(t.title)}</b><span class="muted">${esc(t.desc)}</span>
        ${t.total ? `<span class="bar" style="margin-top:auto"><i style="width:${100 * t.solved / t.total}%"></i></span><span class="muted small">${t.solved}/${t.total} validés</span>` : ""}
      </button>`).join("")}</div>
    <div id="time" class="card hidden" style="margin-top:18px"><h2>Tu as combien de temps ?</h2>
      <div class="filters">${[15, 30, 45, 60, 90, 120].map((m) => `<button class="chip" data-m="${m}">${m < 60 ? m + " min" : m / 60 + " h"}</button>`).join("").replace("1.5 h", "1 h 30")}</div></div>
    <p><a href="#/">Plus tard, aller au tableau de bord →</a></p>${FOOT}`;
  document.querySelectorAll("[data-t]").forEach((b) => b.onclick = () => {
    theme = b.dataset.t;
    document.querySelectorAll("[data-t]").forEach((x) => x.setAttribute("aria-pressed", x === b));
    $("#time").classList.remove("hidden");
    $("#time").scrollIntoView({ behavior: "smooth", block: "center" });
  });
  document.querySelectorAll("[data-m]").forEach((b) => b.onclick = async () => {
    try { await api("program/start", { theme, minutes: +b.dataset.m }); route(); }
    catch (e) { toast("⚠️ " + esc(e.message), "err"); }
  });
}

function showProgram() {
  const p = S.program, cur = p.steps[p.current], total = p.steps.reduce((n, s) => n + s.minutes, 0);
  const done = p.steps.filter((s) => s.status === "done").length;
  $("#main").innerHTML = `<div class="pagehead"><div><h1>🎯 ${cur ? "Ton programme" : "Programme terminé !"}</h1>
      <p class="muted">${esc(p.title)} · ${p.minutes} min prévues · ${cur ? `<span data-left>${leftText()}</span>` : `${done}/${p.steps.length} étapes réussies`}</p></div></div>
    ${cur && total > p.minutes ? '<div class="tipbox">💡 C\'est un gros morceau : il peut dépasser ton temps. Ton code est gardé, tu pourras continuer la prochaine fois.</div>' : ""}
    <div class="card">${p.steps.map((s, i) => `
      <div class="row" style="padding:12px 0;${i ? "border-top:1px solid var(--line);" : ""}${s.status === "todo" ? "" : "opacity:.6"}">
        <span style="width:28px;text-align:center">${s.status === "done" ? "✅" : s.status === "skipped" ? "⏭" : i + 1}</span>
        <div class="sp"><a href="${stepHref(s)}"><b>${esc(s.title)}</b></a><div class="muted small">${STEP_KIND[s.kind]} · ~${s.minutes} min${s.kind === "lesson" ? " · quiz sans faute pour valider" : ""}</div></div>
        ${i === p.current ? `<a class="btn" href="${stepHref(s)}">▶ C'est parti</a>` : ""}
        ${s.status === "todo" ? `<button class="btn ghost sm" data-skip="${i}">Passer</button>` : ""}
      </div>`).join("")}</div>
    <div class="row" style="margin-top:16px"><button class="btn ${cur ? "ghost" : ""}" id="newProg">${cur ? "Changer de programme" : "🎯 Nouveau programme"}</button><a href="#/">Tableau de bord →</a></div>${FOOT}`;
  document.querySelectorAll("[data-skip]").forEach((b) => b.onclick = async () => {
    const s = p.steps[+b.dataset.skip];
    try { await api("program/skip", { kind: s.kind, id: s.id }); route(); } catch (e) { toast("⚠️ " + esc(e.message), "err"); }
  });
  $("#newProg").onclick = async () => { await api("program/stop", {}); route(); };
}
