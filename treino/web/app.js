"use strict";
/* Treino Python · Engenharia — interface (roda no navegador, conversa com servidor.py) */

let CURSO = null, PROG = null, HOJE = null;
let EX = {};                 // id -> { ex, mod }
const abertos = new Set();   // módulos abertos no menu
let provaAtual = null;
let timerProva = null;
let timerRascunho = null;

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

/* ------------------------------------------------------------------ utilidades */
function esc(s) {
  return String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
function inline(s) {
  return s
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>")
    .replace(/(^|[^*\w])\*([^*\n]+)\*(?!\w)/g, "$1<i>$2</i>")
    .replace(/\[([^\]]+)\]\((https?:[^)]+)\)/g, '<a href="$2" target="_blank">$1</a>');
}
function dedent(t) {
  const linhas = String(t || "").replace(/\r/g, "").split("\n");
  const ind = linhas.filter(l => l.trim()).map(l => l.match(/^ */)[0].length);
  const m = ind.length ? Math.min(...ind) : 0;
  return linhas.map(l => l.slice(m)).join("\n").trim();
}
function md(texto) {
  const L = dedent(texto).split("\n");
  let h = "", i = 0, par = [];
  const fechaPar = () => { if (par.length) { h += `<p>${inline(esc(par.join(" ")))}</p>`; par = []; } };
  while (i < L.length) {
    const l = L[i];
    if (l.startsWith("```")) {
      fechaPar(); const cod = []; i++;
      while (i < L.length && !L[i].startsWith("```")) cod.push(L[i++]);
      i++; h += `<pre class="codigo cm-s-default" data-py>${esc(cod.join("\n"))}</pre>`; continue;
    }
    let m;
    if ((m = l.match(/^(#{1,3})\s+(.*)$/))) { fechaPar(); const n = m[1].length + 1; h += `<h${n}>${inline(esc(m[2]))}</h${n}>`; i++; continue; }
    if (l.startsWith(">")) {
      fechaPar(); const b = [];
      while (i < L.length && L[i].startsWith(">")) b.push(L[i++].replace(/^>\s?/, ""));
      const txt = b.join("\n");
      const cls = txt.trim().startsWith("🤔") ? ' class="preveja"' : "";
      h += `<blockquote${cls}>${txt.split(/\n\s*\n/).map(p => `<p>${inline(esc(p)).replace(/\n/g, "<br>")}</p>`).join("")}</blockquote>`;
      continue;
    }
    if (l.startsWith("|")) {
      fechaPar(); const rows = [];
      while (i < L.length && L[i].startsWith("|")) rows.push(L[i++]);
      const cel = r => r.replace(/^\||\|$/g, "").split("|").map(c => c.trim());
      let t = "<table><tr>" + cel(rows[0]).map(c => `<th>${inline(esc(c))}</th>`).join("") + "</tr>";
      rows.slice(2).forEach(r => { t += "<tr>" + cel(r).map(c => `<td>${inline(esc(c))}</td>`).join("") + "</tr>"; });
      h += t + "</table>"; continue;
    }
    if (/^\s*[-*]\s+/.test(l) || /^\s*\d+\.\s+/.test(l)) {
      fechaPar(); const ord = /^\s*\d+\./.test(l); const itens = [];
      while (i < L.length && (ord ? /^\s*\d+\.\s+/ : /^\s*[-*]\s+/).test(L[i])) itens.push(L[i++].replace(/^\s*([-*]|\d+\.)\s+/, ""));
      h += `<${ord ? "ol" : "ul"}>` + itens.map(t => `<li>${inline(esc(t))}</li>`).join("") + `</${ord ? "ol" : "ul"}>`; continue;
    }
    if (!l.trim()) { fechaPar(); i++; continue; }
    par.push(l); i++;
  }
  fechaPar();
  return h;
}
function realcar(el) {
  if (!window.CodeMirror || !CodeMirror.runMode) return;
  $$("pre[data-py]", el).forEach(p => { const t = p.textContent; p.textContent = ""; CodeMirror.runMode(t, "python", p); });
}
function aviso(txt, ms = 3200) {
  const a = $("#aviso"); a.textContent = txt; a.classList.add("ver");
  clearTimeout(aviso._t); aviso._t = setTimeout(() => a.classList.remove("ver"), ms);
}
async function api(caminho, corpo) {
  const op = corpo ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) } : {};
  const r = await fetch(caminho, op);
  if (!r.ok) throw new Error(await r.text());
  return r.json();
}
function permitirColar() { try { return localStorage.getItem("treino_colar") === "1"; } catch { return false; } }
function embaralhar(a) { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function dataBR(iso) { if (!iso) return "—"; const [a, m, d] = iso.slice(0, 10).split("-"); return `${d}/${m}/${a}`; }
function diasEntre(isoA, isoB) { return Math.round((new Date(isoB + "T12:00") - new Date(isoA.slice(0, 10) + "T12:00")) / 864e5); }

/* ------------------------------------------------------------------ editor */
function criarEditor(el, valor, op = {}) {
  el.classList.add("editor"); if (op.leitura) el.classList.add("leitura");
  const bloquear = () => aviso("✋ Digite em vez de colar: é digitando que fixa. (Dá para liberar em Início → Preferências.)", 4200);
  if (window.CodeMirror) {
    const cm = CodeMirror(el, {
      value: valor || "", mode: "python", lineNumbers: true, indentUnit: 4, tabSize: 4, indentWithTabs: false,
      readOnly: op.leitura ? "nocursor" : false, matchBrackets: true, viewportMargin: Infinity,
      extraKeys: {
        "Tab": c => c.somethingSelected() ? c.indentSelection("add") : c.replaceSelection("    ", "end"),
        "Shift-Tab": c => c.indentSelection("subtract"),
        "Shift-Enter": () => op.aoRodar && op.aoRodar(),
        "Ctrl-Enter": () => op.aoVerificar && op.aoVerificar(),
        "Cmd-Enter": () => op.aoVerificar && op.aoVerificar(),
      },
    });
    cm.on("beforeChange", (c, ch) => {
      if ((ch.origin === "paste" || ch.origin === "drop") && !permitirColar() && !op.permitirColar) { ch.cancel(); bloquear(); }
    });
    if (op.aoMudar) cm.on("change", () => op.aoMudar(cm.getValue()));
    setTimeout(() => cm.refresh(), 0);
    return { get: () => cm.getValue(), set: v => cm.setValue(v), focus: () => cm.focus() };
  }
  const ta = document.createElement("textarea");
  ta.className = "simples"; ta.value = valor || ""; ta.readOnly = !!op.leitura; ta.spellcheck = false;
  ta.addEventListener("paste", e => { if (!permitirColar() && !op.permitirColar) { e.preventDefault(); bloquear(); } });
  ta.addEventListener("keydown", e => {
    if (e.key === "Tab") { e.preventDefault(); const s = ta.selectionStart; ta.setRangeText("    ", s, ta.selectionEnd, "end"); }
    else if (e.key === "Enter" && e.shiftKey) { e.preventDefault(); op.aoRodar && op.aoRodar(); }
    else if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); op.aoVerificar && op.aoVerificar(); }
  });
  if (op.aoMudar) ta.addEventListener("input", () => op.aoMudar(ta.value));
  el.appendChild(ta);
  return { get: () => ta.value, set: v => { ta.value = v; }, focus: () => ta.focus() };
}

/* ------------------------------------------------------------------ resultados */
function htmlErro(e) {
  return `<div class="caixa-erro"><b>❌ ${esc(e.tipo)}</b>${e.linha ? ` na linha ${e.linha}` : ""}
    ${e.trecho ? `<pre>${esc(e.trecho)}</pre>` : ""}
    <div>${inline(esc(e.explicacao || ""))}</div>
    ${e.mensagem ? `<details><summary>Mensagem original do Python</summary><code>${esc(e.mensagem)}</code></details>` : ""}</div>`;
}
function htmlSaida(s) {
  return s ? `<pre class="saida">${esc(s)}</pre>` : `<pre class="saida vazia">(nada apareceu na tela)</pre>`;
}
function htmlVerificacao(r) {
  let h = "";
  const n = (r.testes || []).length, ok = (r.testes || []).filter(t => t.ok).length;
  if (r.ok) h += `<div class="parabens">✅ Tudo certo! ${n} de ${n} conferências passaram.</div>`;
  else if (r.erro) h += `<div class="quase">O código parou com um erro. Corrija e verifique de novo.</div>`;
  else h += `<div class="quase">Quase lá: ${ok} de ${n} conferências passaram. Veja abaixo o que falta.</div>`;
  if (r.erro) h += htmlErro(r.erro);
  if (n && !r.erro) {
    h += `<h4>Conferências</h4><ul class="testes">` + r.testes.map(t =>
      `<li class="${t.ok ? "ok" : "falha"}">${t.ok ? "✅" : "❌"} ${inline(esc(t.titulo))}${!t.ok && t.msg ? `<span class="msg">${inline(esc(t.msg))}</span>` : ""}</li>`).join("") + "</ul>";
  }
  h += `<h4>Saída do seu código</h4>` + htmlSaida(r.saida);
  return h;
}
function htmlPrevisao(r, ex) {
  const a = (r.previsao || "").replace(/\r/g, "").replace(/\s+$/, "").split("\n");
  const b = (r.saida_real || "").replace(/\r/g, "").replace(/\s+$/, "").split("\n");
  const linha = (lin, outra, i) => `<span class="${(outra[i] ?? "").trimEnd() !== lin.trimEnd() ? "diferente" : ""}">${esc(lin) || " "}</span>`;
  let h = r.ok ? `<div class="parabens">✅ Previsão certa!</div>`
               : `<div class="quase">❌ Não foi isso. Compare linha por linha (o que difere está marcado).</div>`;
  h += `<div class="comparar"><div><h4>Você previu</h4><pre class="saida">${a.map((l, i) => linha(l, b, i)).join("\n")}</pre></div>
        <div><h4>O Python mostrou</h4><pre class="saida">${b.map((l, i) => linha(l, a, i)).join("\n")}</pre></div></div>`;
  if (ex && ex.porque) h += `<div class="dica" style="margin-top:12px"><b>Por quê?</b> ${inline(esc(ex.porque))}</div>`;
  return h;
}

/* ------------------------------------------------------------------ progresso */
const pe = id => (PROG.exercicios[id] || {});
const feito = id => pe(id).status === "feito";
function icone(id) { const s = pe(id).status; return s === "feito" ? "✅" : s === "tentando" ? "🟡" : "⚪"; }
function progMod(m) { const tot = m.exercicios.length, f = m.exercicios.filter(e => feito(e.id)).length; return { f, tot, pct: tot ? f / tot : 0 }; }
function melhorProva(ref) { const ps = PROG.provas.filter(p => p.ref === ref); return ps.length ? Math.max(...ps.map(p => p.nota)) : null; }
const ROT_TIPO = { escrever: "✍️ Escrever código", prever: "🔮 Prever a saída", corrigir: "🔧 Corrigir o erro" };

function sequencia() {
  const dias = new Set(Object.keys(PROG.dias).filter(d => PROG.dias[d] > 0));
  let d = new Date(HOJE + "T12:00"), n = 0;
  const iso = x => x.toISOString().slice(0, 10);
  if (!dias.has(iso(d))) d.setDate(d.getDate() - 1);
  for (let k = 0; k < 400; k++) {
    if (dias.has(iso(d))) n++;
    else if (d.getDay() !== 0) break;   // domingo é folga: não quebra a sequência
    d.setDate(d.getDate() - 1);
  }
  return n;
}
const INTERVALOS = [1, 3, 7, 14, 30];
function paraRevisar() {
  const lista = [];
  for (const [id, e] of Object.entries(PROG.exercicios)) {
    if (e.status !== "feito" || !EX[id] || EX[id].ex.so_prova) continue;
    const base = e.ultima_revisao || e.resolvido_em; if (!base) continue;
    const intervalo = INTERVALOS[Math.min(e.revisoes || 0, INTERVALOS.length - 1)];
    const passados = diasEntre(base, HOJE);
    if (passados >= intervalo) lista.push({ id, atraso: passados - intervalo });
  }
  return lista.sort((a, b) => b.atraso - a.atraso);
}

/* ------------------------------------------------------------------ menu lateral */
function montarMenu() {
  const rota = location.hash || "#/inicio";
  const nRev = paraRevisar().length;
  $("#menu-fixo").innerHTML = [
    ["#/inicio", "🏠", "Início"],
    ["#/revisao", "🔁", "Revisão", nRev ? `<span class="contador">${nRev}</span>` : ""],
    ["#/provas", "⏱️", "Provas e simulados"],
    ["#/lab", "🧪", "Laboratório livre"],
  ].map(([h, ic, t, extra]) => `<a href="${h}" class="${rota === h ? "ativo" : ""}">${ic} ${t}${extra || ""}</a>`).join("");

  let h = "", semana = null;
  for (const m of CURSO.modulos) {
    if (m.semana !== semana) { semana = m.semana; h += `<div class="semana-titulo">Semana ${m.semana} · ${esc(m.semana_titulo || "")}</div>`; }
    const p = progMod(m), ab = abertos.has(m.id);
    h += `<div class="mod-cab ${ab ? "aberto" : ""}" data-mod="${m.id}"><span class="seta">▸</span>${esc(m.titulo)}<span class="mini">${p.f}/${p.tot}</span></div>
      <div class="barrinha"><i style="width:${Math.round(p.pct * 100)}%"></i></div>
      <div class="mod-itens ${ab ? "aberto" : ""}">
        <a class="item ${rota === "#/modulo/" + m.id ? "ativo" : ""}" href="#/modulo/${m.id}">📖 <span class="tit">Teoria</span></a>
        ${m.exercicios.map((e, i) => `<a class="item ${rota === "#/ex/" + e.id ? "ativo" : ""}" href="#/ex/${e.id}">${icone(e.id)} <span class="tit">${i + 1}. ${esc(e.titulo)}</span></a>`).join("")}
        ${m.missao ? `<a class="item ${rota === "#/missao/" + m.missao.id ? "ativo" : ""}" href="#/missao/${m.missao.id}">${(PROG.missoes[m.missao.id] || {}).status === "feita" ? "🏆" : "🎯"} <span class="tit">Missão no VS Code</span></a>` : ""}
        <a class="item ${rota === "#/prova/" + m.id ? "ativo" : ""}" href="#/prova/${m.id}">📝 <span class="tit">Prova${melhorProva(m.id) != null ? ` · nota ${melhorProva(m.id)}` : ""}</span></a>
      </div>`;
  }
  for (const f of CURSO.futuro || []) h += `<div class="semana-titulo futuro">🔒 Semana ${f.semana} · ${esc(f.titulo)}</div>`;
  $("#menu-modulos").innerHTML = h;
  $$(".mod-cab").forEach(el => el.onclick = () => {
    const id = el.dataset.mod; abertos.has(id) ? abertos.delete(id) : abertos.add(id); montarMenu();
  });
}

/* ------------------------------------------------------------------ rotas */
async function carregar() {
  const d = await api("/api/estado");
  CURSO = d.curso; PROG = d.progresso; HOJE = d.hoje; EX = {};
  for (const m of CURSO.modulos) for (const e of [...m.exercicios, ...m.prova]) EX[e.id] = { ex: e, mod: m };
}
function proximoPendente() {
  for (const m of CURSO.modulos) for (const e of m.exercicios) if (!feito(e.id)) return { m, e };
  return null;
}
async function rotear() {
  if (provaAtual && !provaAtual.fim && location.hash !== provaAtual.hash) {
    history.replaceState(null, "", provaAtual.hash);
    aviso("Você está numa prova. Entregue ou clique em Abandonar antes de sair.");
    return;
  }
  clearTimeout(timerRascunho);
  const partes = (location.hash || "#/inicio").slice(2).split("/");
  const [r, a, b] = partes;
  const alvo = $("#principal");
  alvo.scrollTop = 0;
  if (r === "modulo" || r === "ex" || r === "missao" || r === "prova") {
    const mod = r === "modulo" || r === "prova" ? a : r === "ex" ? EX[a]?.mod.id : CURSO.modulos.find(m => m.missao && m.missao.id === a)?.id;
    if (mod) abertos.add(mod);
  }
  montarMenu();
  if (r === "modulo") return telaModulo(alvo, a);
  if (r === "ex") return telaExercicio(alvo, a, b === "zero");
  if (r === "missao") return telaMissao(alvo, a);
  if (r === "prova") return telaProva(alvo, "modulo", a);
  if (r === "simulado") return telaProva(alvo, "simulado", Number(a));
  if (r === "provas") return telaProvas(alvo);
  if (r === "revisao") return telaRevisao(alvo);
  if (r === "lab") return telaLab(alvo);
  return telaInicio(alvo);
}

/* ------------------------------------------------------------------ início */
function telaInicio(alvo) {
  const total = CURSO.modulos.reduce((s, m) => s + m.exercicios.length, 0);
  const feitos = CURSO.modulos.reduce((s, m) => s + progMod(m).f, 0);
  const seq = sequencia(), hoje = PROG.dias[HOJE] || 0, rev = paraRevisar().length;
  const notas = PROG.provas.map(p => p.nota);
  const prox = proximoPendente();
  const data = new Date(HOJE + "T12:00").toLocaleDateString("pt-BR", { weekday: "long", day: "numeric", month: "long" });
  let continuar = "";
  if (prox) {
    const leu = PROG.teoria[prox.m.id];
    const destino = leu ? `#/ex/${prox.e.id}` : `#/modulo/${prox.m.id}`;
    continuar = `<a class="botao primario" href="${destino}">▶ Continuar: ${esc(prox.m.titulo)} · ${leu ? esc(prox.e.titulo) : "Teoria"}</a>`;
  } else continuar = `<span class="parabens">🎉 Você resolveu todos os exercícios disponíveis! Faça as provas e peça novos módulos ao Claude.</span>`;

  alvo.innerHTML = `<div class="pagina">
    <p class="migalha">${data}</p>
    <h1>Olá, Felipe! 👋</h1>
    <p class="sub">Pouca teoria, muito exercício. Tudo o que você faz fica salvo e vai para o GitHub no seu Commit + Sync.</p>
    ${CURSO.erros.length ? `<div class="caixa-erro"><b>Erro em algum arquivo de conteúdo</b><pre>${esc(CURSO.erros.join("\n"))}</pre></div>` : ""}
    <div class="botoes">${continuar} ${rev ? `<a class="botao" href="#/revisao">🔁 ${rev} para revisar hoje</a>` : ""}</div>
    <div class="grade">
      <div class="numero"><b>${feitos}/${total}</b><span>exercícios resolvidos</span></div>
      <div class="numero"><b>${seq} ${seq === 1 ? "dia" : "dias"}</b><span>de sequência (domingo não conta)</span></div>
      <div class="numero"><b>${hoje}</b><span>acertos hoje</span></div>
      <div class="numero"><b>${notas.length ? (notas.reduce((a, b) => a + b, 0) / notas.length).toFixed(1) : "—"}</b><span>média nas provas (${notas.length})</span></div>
    </div>
    <h2>Seus módulos</h2>
    <div class="cartao"><table class="tab"><tr><th>Módulo</th><th style="width:30%">Exercícios</th><th>Missão</th><th>Prova</th></tr>
    ${CURSO.modulos.map(m => { const p = progMod(m); const ms = m.missao ? (PROG.missoes[m.missao.id] || {}).status : null; const mp = melhorProva(m.id);
      return `<tr><td><a href="#/modulo/${m.id}">S${m.semana} · ${esc(m.titulo)}</a></td>
      <td><div class="barra"><i style="width:${Math.round(p.pct * 100)}%"></i></div><small>${p.f} de ${p.tot}</small></td>
      <td>${m.missao ? (ms === "feita" ? "🏆 feita" : ms ? "🟡 tentando" : "—") : ""}</td>
      <td>${mp != null ? `nota ${mp}` : "—"}</td></tr>`; }).join("")}
    </table></div>
    <h2>Rotina sugerida (40 min)</h2>
    <div class="cartao md">${md(`
1. **5 min · Revisão:** aba 🔁 Revisão. Refaça do zero o que o sistema pedir (é o "lembrar sem olhar").
2. **25 min · Módulo do dia:** leia a teoria, digite os exemplos no 🧪 laboratório e faça os exercícios. Sempre preveja o resultado antes de rodar.
3. **Fim do módulo:** faça a 🎯 Missão no VS Code (cria um caderno ou .py de verdade no seu projeto) e depois a 📝 Prova.
4. **10 min · Commit + Sync** no VS Code. O seu progresso (\`treino/dados/progresso.json\`) vai junto para o GitHub.`)}</div>
    <h2>Preferências</h2>
    <div class="cartao"><label><input type="checkbox" id="pref-colar" ${permitirColar() ? "checked" : ""}> Permitir colar código nos editores (recomendado: deixar desligado e digitar)</label></div>
  </div>`;
  $("#pref-colar").onchange = e => { try { localStorage.setItem("treino_colar", e.target.checked ? "1" : "0"); } catch {} aviso(e.target.checked ? "Colar liberado." : "Colar bloqueado. Bora digitar!"); };
}

/* ------------------------------------------------------------------ laboratório (bloco reutilizável) */
function montarLab(el, chave, inicial) {
  let salvo = ""; try { salvo = localStorage.getItem("lab_" + chave) || ""; } catch {}
  el.innerHTML = `<div class="ed"></div>
    <label class="rot">Entrada simulada para input() (uma resposta por linha, opcional)</label>
    <textarea class="entrada" spellcheck="false"></textarea>
    <div class="botoes"><button class="primario rodar">▶ Rodar</button><span class="atalho">atalho: Shift + Enter</span></div>
    <div class="res"></div>`;
  const rodar = async () => {
    const b = $(".rodar", el); b.disabled = true;
    try {
      const r = await api("/api/rodar", { codigo: ed.get(), entrada: $(".entrada", el).value });
      $(".res", el).innerHTML = `<h4 style="margin:10px 0 6px;color:var(--suave);font-size:14px">SAÍDA</h4>` + htmlSaida(r.saida) + (r.erro ? htmlErro(r.erro) : "");
    } finally { b.disabled = false; }
  };
  const ed = criarEditor($(".ed", el), salvo || inicial || "", {
    aoRodar: rodar,
    aoMudar: v => { try { localStorage.setItem("lab_" + chave, v); } catch {} },
  });
  $(".rodar", el).onclick = rodar;
}
function telaLab(alvo) {
  alvo.innerHTML = `<div class="pagina"><h1>🧪 Laboratório livre</h1>
    <p class="sub">Rascunho para testar qualquer ideia. Não vale nota. O que você digita fica guardado neste navegador.</p>
    <div class="cartao" id="lab"></div></div>`;
  montarLab($("#lab"), "livre", "# Teste o que quiser aqui\n");
}

/* ------------------------------------------------------------------ módulo / teoria */
function telaModulo(alvo, id) {
  const m = CURSO.modulos.find(x => x.id === id);
  if (!m) { alvo.innerHTML = `<div class="pagina"><h1>Módulo não encontrado</h1></div>`; return; }
  if (PROG.teoria[m.id] !== HOJE) { api("/api/teoria", { modulo: m.id }).catch(() => {}); PROG.teoria[m.id] = HOJE; }
  const p = progMod(m);
  alvo.innerHTML = `<div class="pagina">
    <p class="migalha">Semana ${m.semana} · ${esc(m.semana_titulo || "")}${m.roteiro ? ` · ${esc(m.roteiro)}` : ""}</p>
    <h1>📖 ${esc(m.titulo)}</h1>
    <p class="sub">${esc(m.resumo || "")}</p>
    <div class="cartao md" id="teoria">${md(m.teoria)}</div>
    <h2>🧪 Laboratório deste módulo</h2>
    <p class="sub">Digite aqui os exemplos da teoria (sem colar!) e mude os valores para ver o que acontece.</p>
    <div class="cartao" id="lab"></div>
    <h2>✍️ Exercícios (${p.f} de ${p.tot})</h2>
    <div class="cartao"><ul class="lista-ex">${m.exercicios.map((e, i) =>
      `<li>${icone(e.id)} <span class="tit"><a href="#/ex/${e.id}">${i + 1}. ${esc(e.titulo)}</a></span><span class="selo ${e.tipo}">${ROT_TIPO[e.tipo] || e.tipo}</span><span class="atalho">${"★".repeat(e.nivel || 1)}</span></li>`).join("")}</ul></div>
    ${m.missao ? `<h2>🎯 Missão no VS Code</h2><div class="cartao"><b>${esc(m.missao.titulo)}</b><p class="sub" style="margin:6px 0 10px">Depois de treinar aqui, você cria um arquivo de verdade no seu projeto e o treino confere.</p><a class="botao" href="#/missao/${m.missao.id}">Ver a missão →</a></div>` : ""}
    <h2>📝 Prova</h2><div class="cartao">Questões novas + sorteadas, com tempo e sem dicas. <a class="botao" style="margin-left:10px" href="#/prova/${m.id}">Ir para a prova →</a></div>
    <div class="botoes" style="margin-top:22px">${m.exercicios[0] ? `<a class="botao primario" href="#/ex/${m.exercicios[0].id}">Começar os exercícios →</a>` : ""}</div>
  </div>`;
  realcar($("#teoria"));
  montarLab($("#lab"), m.id, m.lab_inicial || "# Digite aqui os exemplos da teoria\n");
}

/* ------------------------------------------------------------------ exercício */
function telaExercicio(alvo, id, zero) {
  const item = EX[id];
  if (!item) { alvo.innerHTML = `<div class="pagina"><h1>Exercício não encontrado</h1></div>`; return; }
  const { ex, mod } = item;
  const lista = mod.exercicios, idx = lista.findIndex(e => e.id === id);
  const reg = pe(id);
  const status = reg.status === "feito" ? `<span class="selo ok">✅ resolvido${reg.tentativas_ate_acertar ? ` em ${reg.tentativas_ate_acertar} tentativa(s)` : ""}</span>`
               : reg.status === "tentando" ? `<span class="selo tentando">🟡 ${reg.tentativas} tentativa(s)</span>` : "";
  const nav = idx >= 0 ? `<div class="botoes" style="justify-content:space-between;margin-top:26px">
      ${idx > 0 ? `<a class="botao" href="#/ex/${lista[idx - 1].id}">← ${esc(lista[idx - 1].titulo)}</a>` : `<a class="botao" href="#/modulo/${mod.id}">← Teoria</a>`}
      ${idx < lista.length - 1 ? `<a class="botao" href="#/ex/${lista[idx + 1].id}">${esc(lista[idx + 1].titulo)} →</a>` : mod.missao ? `<a class="botao" href="#/missao/${mod.missao.id}">🎯 Missão →</a>` : `<a class="botao" href="#/prova/${mod.id}">📝 Prova →</a>`}
    </div>` : "";
  const dicas = ex.dicas || [];
  const prever = ex.tipo === "prever";
  alvo.innerHTML = `<div class="pagina">
    <p class="migalha"><a href="#/modulo/${mod.id}">Semana ${mod.semana} · ${esc(mod.titulo)}</a>${idx >= 0 ? ` · exercício ${idx + 1} de ${lista.length}` : " · questão de prova"}</p>
    <h1>${esc(ex.titulo)}</h1>
    <div><span class="selo ${ex.tipo}">${ROT_TIPO[ex.tipo] || ex.tipo}</span><span class="selo">${"★".repeat(ex.nivel || 1)}</span>${status}${zero ? `<span class="selo tentando">🔁 revisão: refaça do zero</span>` : ""}</div>
    <div class="cartao md">${md(ex.enunciado)}</div>
    ${prever ? `<div id="ed"></div>
      <label class="rot">Sua previsão: escreva exatamente o que vai aparecer na tela (uma linha por print)</label>
      <textarea class="previsao" id="prev" spellcheck="false" placeholder="Pense, faça a conta de cabeça e escreva aqui…">${zero ? "" : esc(reg.codigo || "")}</textarea>`
    : `<div id="ed"></div>
      ${ex.entrada ? `<label class="rot">Entrada simulada: o que o usuário digitaria em cada input() (uma linha por input). Usada no ▶ Rodar.</label><textarea class="entrada" id="entrada" spellcheck="false">${esc(ex.entrada)}</textarea>` : ""}`}
    <div class="botoes">
      ${prever ? `<button class="verde" id="b-ver">🔮 Conferir previsão</button>`
               : `<button class="primario" id="b-rodar">▶ Rodar</button><button class="verde" id="b-ver">✔ Verificar</button>`}
      ${dicas.length ? `<button id="b-dica">💡 Dica (0/${dicas.length})</button>` : ""}
      ${!prever ? `<button id="b-reset" title="Voltar ao código inicial do exercício">↺ Recomeçar</button><span class="atalho">Shift+Enter roda · Ctrl+Enter verifica</span>` : ""}
    </div>
    <div id="dicas"></div>
    <div class="resultado" id="res"></div>
    ${nav}
  </div>`;
  realcar(alvo);

  let ed = null;
  const verificar = async () => {
    const b = $("#b-ver"); b.disabled = true;
    try {
      const corpo = prever ? { id, previsao: $("#prev").value, zero } : { id, codigo: ed.get(), zero };
      if (prever && !corpo.previsao.trim()) { aviso("Escreva sua previsão primeiro 🙂"); return; }
      const r = await api("/api/verificar", corpo);
      if (r.erro && typeof r.erro === "string") { aviso(r.erro); return; }
      PROG.exercicios[id] = r.progresso;
      if (r.ok) PROG.dias[HOJE] = (PROG.dias[HOJE] || 0) + 1;
      let h = prever ? htmlPrevisao(r, ex) : htmlVerificacao(r);
      if (r.ok && idx >= 0) {
        const prox = lista[idx + 1];
        h += `<div class="botoes">${prox ? `<a class="botao primario" href="#/ex/${prox.id}">Próximo exercício →</a>` : mod.missao ? `<a class="botao primario" href="#/missao/${mod.missao.id}">🎯 Módulo completo! Ir para a missão →</a>` : ""}</div>`;
      }
      $("#res").innerHTML = h;
      montarMenu();
      $("#res").scrollIntoView({ behavior: "smooth", block: "start" });
    } catch (e) { aviso("Erro ao falar com o servidor. Ele está aberto?"); }
    finally { b.disabled = false; }
  };
  const rodar = async () => {
    const b = $("#b-rodar"); if (!b) return; b.disabled = true;
    try {
      const r = await api("/api/rodar", { codigo: ed.get(), entrada: $("#entrada") ? $("#entrada").value : "" });
      $("#res").innerHTML = `<h4>Saída (só rodou, ainda não conferiu)</h4>` + htmlSaida(r.saida) + (r.erro ? htmlErro(r.erro) : "");
    } catch (e) { aviso("Erro ao falar com o servidor. Ele está aberto?"); }
    finally { b.disabled = false; }
  };
  if (prever) {
    ed = criarEditor($("#ed"), ex.codigo, { leitura: true });
    $("#prev").addEventListener("keydown", e => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); verificar(); } });
  } else {
    const inicial = zero ? (ex.codigo_inicial || "") : (reg.rascunho ?? reg.codigo ?? ex.codigo_inicial ?? "");
    ed = criarEditor($("#ed"), inicial, {
      aoRodar: rodar, aoVerificar: verificar,
      aoMudar: v => {
        if (zero) return;
        clearTimeout(timerRascunho);
        timerRascunho = setTimeout(() => {
          api("/api/rascunho", { id, codigo: v }).catch(() => {});
          (PROG.exercicios[id] = PROG.exercicios[id] || { status: "novo", tentativas: 0 }).rascunho = v;
        }, 1200);
      },
    });
    $("#b-rodar").onclick = rodar;
    $("#b-reset").onclick = () => {
      if ($("#b-reset").dataset.conf !== "1") { $("#b-reset").dataset.conf = "1"; $("#b-reset").textContent = "↺ Tem certeza? Clique de novo"; return; }
      ed.set(ex.codigo_inicial || ""); $("#b-reset").dataset.conf = ""; $("#b-reset").textContent = "↺ Recomeçar";
    };
    setTimeout(() => ed.focus(), 50);
  }
  $("#b-ver").onclick = verificar;
  let nd = 0;
  if ($("#b-dica")) $("#b-dica").onclick = () => {
    if (nd >= dicas.length) return;
    $("#dicas").insertAdjacentHTML("beforeend", `<div class="dica">💡 <b>Dica ${nd + 1}:</b> ${inline(esc(dicas[nd]))}</div>`);
    nd++; $("#b-dica").textContent = `💡 Dica (${nd}/${dicas.length})`;
  };
}

/* ------------------------------------------------------------------ missão */
function telaMissao(alvo, id) {
  const mod = CURSO.modulos.find(m => m.missao && m.missao.id === id);
  if (!mod) { alvo.innerHTML = `<div class="pagina"><h1>Missão não encontrada</h1></div>`; return; }
  const ms = mod.missao, reg = PROG.missoes[id] || {}, p = progMod(mod);
  const sep = CURSO.repo.includes("\\") ? "\\" : "/";
  const rel = ms.arquivo.replace(/\//g, sep);
  const pasta = rel.includes(sep) ? rel.slice(0, rel.lastIndexOf(sep)) : "";
  const nome = rel.slice(rel.lastIndexOf(sep) + 1);
  alvo.innerHTML = `<div class="pagina">
    <p class="migalha"><a href="#/modulo/${mod.id}">Semana ${mod.semana} · ${esc(mod.titulo)}</a> · missão</p>
    <h1>🎯 ${esc(ms.titulo)}</h1>
    <div>${reg.status === "feita" ? `<span class="selo ok">🏆 missão cumprida em ${dataBR(reg.feita_em)}</span>` : reg.status ? `<span class="selo tentando">🟡 ${reg.tentativas} verificação(ões)</span>` : ""}
      ${p.pct < 0.7 ? `<span class="selo tentando">Recomendado depois de fazer 70% dos exercícios (você está em ${Math.round(p.pct * 100)}%)</span>` : ""}</div>
    <div class="cartao md">${md(ms.enunciado)}</div>
    <h2>Onde criar o arquivo</h2>
    <div class="cartao md">${md(`
Pode ser **caderno** (\`${nome}.ipynb\`) ou **script** (\`${nome}.py\`), na pasta \`${pasta || "(raiz do projeto)"}\`:

\`${CURSO.repo}${sep}${rel}.ipynb\`

1. No VS Code, abra o **Explorer** (ícone de folhas, no alto à esquerda).
2. ${pasta ? `Se a pasta \`${pasta}\` não existir: botão direito no espaço vazio do Explorer → **New Folder** → \`${pasta}\` → Enter.` : "Use a raiz do projeto."}
3. Botão direito na pasta \`${pasta || "do projeto"}\` → **New File** → digite \`${nome}.ipynb\` → Enter.
4. Se pedir, **Select Kernel → .venv**. Escreva e rode as células até funcionar.
5. Salve (**Ctrl + S**), volte aqui e clique em **Verificar meu arquivo**.
6. Deu certo? Faça **Commit + Sync**: a missão vira parte do seu portfólio no GitHub.`)}</div>
    <div class="botoes"><button class="verde" id="b-missao">✔ Verificar meu arquivo</button>${ms.dicas && ms.dicas.length ? `<button id="b-dica">💡 Dica (0/${ms.dicas.length})</button>` : ""}</div>
    <div id="dicas"></div>
    <div class="resultado" id="res"></div>
  </div>`;
  realcar(alvo);
  $("#b-missao").onclick = async () => {
    const b = $("#b-missao"); b.disabled = true;
    try {
      const r = await api("/api/missao", { id });
      if (r.arquivo_nao_encontrado) {
        $("#res").innerHTML = `<div class="caixa-erro"><b>❌ Não encontrei o arquivo.</b><div>Procurei em:</div><pre>${esc(r.procurado.join("\n"))}</pre><div>Confira o nome (com _ e sem espaços), a pasta, e se você salvou (Ctrl + S).</div></div>`;
        return;
      }
      if (r.progresso) PROG.missoes[id] = r.progresso;
      $("#res").innerHTML = (r.arquivo ? `<p class="atalho">Arquivo conferido: ${esc(r.arquivo)}</p>` : "") + htmlVerificacao(r) +
        (r.ok ? `<div class="botoes"><a class="botao primario" href="#/prova/${mod.id}">📝 Agora, a prova do módulo →</a></div>` : "");
      montarMenu();
    } catch (e) { aviso("Erro ao falar com o servidor."); }
    finally { b.disabled = false; }
  };
  let nd = 0; const dicas = ms.dicas || [];
  if ($("#b-dica")) $("#b-dica").onclick = () => {
    if (nd >= dicas.length) return;
    $("#dicas").insertAdjacentHTML("beforeend", `<div class="dica">💡 <b>Dica ${nd + 1}:</b> ${inline(esc(dicas[nd]))}</div>`);
    nd++; $("#b-dica").textContent = `💡 Dica (${nd}/${dicas.length})`;
  };
}

/* ------------------------------------------------------------------ provas */
function montarQuestoes(tipo, ref) {
  if (tipo === "modulo") {
    const m = CURSO.modulos.find(x => x.id === ref);
    const qs = embaralhar([...m.prova, ...embaralhar(m.exercicios).slice(0, 3)]);
    return { titulo: `Prova · ${m.titulo}`, questoes: qs, minutos: m.prova_minutos || 15 };
  }
  const mods = CURSO.modulos.filter(m => m.semana === ref);
  let qs = [];
  for (const m of mods) {
    if (m.prova.length) qs.push(embaralhar(m.prova)[0]);
    if (m.exercicios.length) qs.push(embaralhar(m.exercicios)[0]);
  }
  qs = embaralhar(qs);
  return { titulo: `Simulado da semana ${ref}`, questoes: qs, minutos: Math.max(10, qs.length * 4) };
}
function telaProva(alvo, tipo, ref) {
  const hash = location.hash;
  if (provaAtual && provaAtual.hash === hash && !provaAtual.fim) return desenharProva(alvo);
  if (provaAtual && provaAtual.hash === hash && provaAtual.fim) return desenharResultadoProva(alvo);
  provaAtual = null;
  const mod = tipo === "modulo" ? CURSO.modulos.find(x => x.id === ref) : null;
  if (tipo === "modulo" && !mod) { alvo.innerHTML = `<div class="pagina"><h1>Módulo não encontrado</h1></div>`; return; }
  const refKey = tipo === "modulo" ? ref : `semana${ref}`;
  const hist = PROG.provas.filter(p => p.ref === refKey).slice().reverse();
  const plano = montarQuestoes(tipo, ref);
  alvo.innerHTML = `<div class="pagina">
    <p class="migalha">${tipo === "modulo" ? `<a href="#/modulo/${mod.id}">Semana ${mod.semana} · ${esc(mod.titulo)}</a>` : "Simulado semanal"}</p>
    <h1>📝 ${esc(plano.titulo)}</h1>
    <div class="cartao md">${md(`
- **${plano.questoes.length} questões**, **${plano.minutos} minutos**. Quando o tempo acabar, a prova é entregue sozinha.
- ${tipo === "modulo" ? "Mistura questões que só aparecem na prova com exercícios sorteados do módulo." : "Uma questão de prova e um exercício sorteados de cada módulo da semana."}
- **Sem dicas e sem correção durante a prova.** Você pode usar o ▶ Rodar para ver a saída.
- A nota (0 a 10) e o tempo ficam salvos no seu histórico.`)}</div>
    <div class="botoes"><button class="primario" id="b-comecar">⏱️ Começar agora</button></div>
    ${hist.length ? `<h2>Histórico</h2><div class="cartao"><table class="tab"><tr><th>Data</th><th>Nota</th><th>Acertos</th><th>Tempo</th></tr>
      ${hist.map(p => `<tr><td>${dataBR(p.data)} ${p.hora || ""}</td><td><b>${p.nota}</b></td><td>${p.acertos}/${p.total}</td><td>${Math.floor(p.tempo_s / 60)} min ${p.tempo_s % 60} s</td></tr>`).join("")}</table></div>` : ""}
  </div>`;
  $("#b-comecar").onclick = () => {
    provaAtual = { hash, tipo, ref: refKey, titulo: plano.titulo, questoes: plano.questoes, duracao: plano.minutos * 60,
                   inicio: Date.now(), atual: 0, respostas: {}, fim: false };
    desenharProva(alvo);
    clearInterval(timerProva);
    timerProva = setInterval(tique, 1000);
  };
}
function restante() { return Math.max(0, provaAtual.duracao - Math.floor((Date.now() - provaAtual.inicio) / 1000)); }
function mmss(s) { return `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`; }
function tique() {
  if (!provaAtual || provaAtual.fim) { clearInterval(timerProva); return; }
  const s = restante(), t = $("#tempo");
  if (t) { t.textContent = mmss(s); t.classList.toggle("pouco", s <= 60); }
  if (s <= 0) { aviso("⏰ Tempo esgotado! Entregando a prova…"); entregarProva(); }
}
function desenharProva(alvo) {
  const P = provaAtual, q = P.questoes[P.atual];
  alvo.innerHTML = `<div class="pagina">
    <div class="cronometro"><span>⏱️</span><span class="tempo" id="tempo">${mmss(restante())}</span>
      <div class="abas">${P.questoes.map((x, i) => `<button data-i="${i}" class="${i === P.atual ? "atual" : ""} ${P.respostas[x.id] ? "respondida" : ""}">${i + 1}</button>`).join("")}</div>
      <span style="margin-left:auto"></span>
      <button class="verde" id="b-entregar">Entregar prova</button><button id="b-abandonar">Abandonar</button></div>
    <p class="migalha">${esc(P.titulo)} · questão ${P.atual + 1} de ${P.questoes.length}</p>
    <h2 style="margin-top:4px">${esc(q.titulo)} <span class="selo ${q.tipo}">${ROT_TIPO[q.tipo] || q.tipo}</span></h2>
    <div class="cartao md">${md(q.enunciado)}</div>
    <div id="ed"></div>
    ${q.tipo === "prever" ? `<label class="rot">Sua previsão</label><textarea class="previsao" id="prev" spellcheck="false">${esc(P.respostas[q.id] || "")}</textarea>`
      : `${q.entrada ? `<label class="rot">Entrada simulada (para o ▶ Rodar)</label><textarea class="entrada" id="entrada" spellcheck="false">${esc(q.entrada)}</textarea>` : ""}
         <div class="botoes"><button class="primario" id="b-rodar">▶ Rodar</button><span class="atalho">Shift + Enter</span></div>`}
    <div class="resultado" id="res"></div>
    <div class="botoes" style="justify-content:space-between;margin-top:20px">
      <button id="b-ant" ${P.atual === 0 ? "disabled" : ""}>← Anterior</button>
      <button id="b-prox" ${P.atual === P.questoes.length - 1 ? "disabled" : ""}>Próxima →</button></div>
  </div>`;
  realcar(alvo);
  let ed;
  if (q.tipo === "prever") {
    ed = criarEditor($("#ed"), q.codigo, { leitura: true });
    $("#prev").oninput = e => { P.respostas[q.id] = e.target.value; };
  } else {
    const rodar = async () => {
      const r = await api("/api/rodar", { codigo: ed.get(), entrada: $("#entrada") ? $("#entrada").value : "" });
      $("#res").innerHTML = `<h4>Saída</h4>` + htmlSaida(r.saida) + (r.erro ? htmlErro(r.erro) : "");
    };
    ed = criarEditor($("#ed"), P.respostas[q.id] ?? q.codigo_inicial ?? "", { aoRodar: rodar, aoMudar: v => { P.respostas[q.id] = v; } });
    $("#b-rodar").onclick = rodar;
  }
  const ir = i => { P.atual = i; desenharProva(alvo); };
  $$(".abas button").forEach(b => b.onclick = () => ir(Number(b.dataset.i)));
  $("#b-ant").onclick = () => ir(P.atual - 1);
  $("#b-prox").onclick = () => ir(P.atual + 1);
  $("#b-entregar").onclick = () => {
    const b = $("#b-entregar");
    const falta = P.questoes.filter(x => !P.respostas[x.id]).length;
    if (b.dataset.conf !== "1") { b.dataset.conf = "1"; b.textContent = falta ? `${falta} sem resposta. Entregar mesmo?` : "Confirmar entrega"; return; }
    entregarProva();
  };
  $("#b-abandonar").onclick = () => {
    const b = $("#b-abandonar");
    if (b.dataset.conf !== "1") { b.dataset.conf = "1"; b.textContent = "Abandonar sem nota?"; return; }
    clearInterval(timerProva); provaAtual = null; location.hash = "#/provas";
  };
}
async function entregarProva() {
  const P = provaAtual; if (!P || P.fim || P.entregando) return;
  P.entregando = true; clearInterval(timerProva);
  const tempo = Math.min(P.duracao, Math.floor((Date.now() - P.inicio) / 1000));
  $("#principal").innerHTML = `<div class="pagina"><h1>Corrigindo…</h1><p class="sub">Conferindo cada questão.</p></div>`;
  P.resultados = [];
  for (const q of P.questoes) {
    const resp = P.respostas[q.id] ?? (q.tipo === "prever" ? "" : q.codigo_inicial || "");
    let r;
    try {
      r = q.tipo === "prever" ? await api("/api/verificar", { id: q.id, previsao: resp, prova: true })
                              : await api("/api/verificar", { id: q.id, codigo: resp, prova: true });
    } catch { r = { ok: false, testes: [], saida: "", erro: { tipo: "Falha", explicacao: "Não consegui corrigir." } }; }
    if (r.progresso) PROG.exercicios[q.id] = r.progresso;
    P.resultados.push({ q, r, branco: !P.respostas[q.id] });
  }
  const acertos = P.resultados.filter(x => x.r.ok).length;
  P.nota = Math.round(100 * acertos / P.questoes.length) / 10;
  P.acertos = acertos; P.tempo = tempo; P.fim = true;
  const reg = { tipo: P.tipo, ref: P.ref, titulo: P.titulo, nota: P.nota, acertos, total: P.questoes.length, tempo_s: tempo,
                questoes: P.resultados.map(x => ({ id: x.q.id, ok: !!x.r.ok })) };
  try { await api("/api/prova", reg); PROG.provas.push({ ...reg, data: HOJE }); } catch {}
  montarMenu();
  desenharResultadoProva($("#principal"));
}
function desenharResultadoProva(alvo) {
  const P = provaAtual;
  const msg = P.nota >= 9 ? "Excelente! 🏆" : P.nota >= 7 ? "Muito bom! 💪" : P.nota >= 5 ? "No caminho. Revise os erros abaixo." : "Vale refazer o módulo e tentar de novo. Faz parte!";
  alvo.innerHTML = `<div class="pagina">
    <h1>${esc(P.titulo)}: nota ${P.nota}</h1>
    <p class="sub">${P.acertos} de ${P.questoes.length} questões certas · tempo ${Math.floor(P.tempo / 60)} min ${P.tempo % 60} s · ${msg}</p>
    ${P.resultados.map((x, i) => `<div class="cartao"><details ${x.r.ok ? "" : "open"}><summary><b>${x.r.ok ? "✅" : "❌"} Questão ${i + 1}: ${esc(x.q.titulo)}</b>${x.branco ? " (em branco)" : ""}</summary>
      <div class="md" style="margin-top:8px">${md(x.q.enunciado)}</div>
      ${x.q.tipo === "prever" ? htmlPrevisao(x.r, x.q) : htmlVerificacao(x.r)}
      ${!x.r.ok ? `<div class="botoes"><a class="botao" href="#/ex/${x.q.id}">Treinar esta questão →</a></div>` : ""}</details></div>`).join("")}
    <div class="botoes"><button class="primario" id="b-nova">Fazer outra prova</button><a class="botao" href="#/provas">Ver todas as provas</a></div>
  </div>`;
  realcar(alvo);
  $("#b-nova").onclick = () => { provaAtual = null; rotear(); };
}
function telaProvas(alvo) {
  const semanas = [...new Set(CURSO.modulos.map(m => m.semana))];
  const hist = PROG.provas.slice().reverse().slice(0, 30);
  alvo.innerHTML = `<div class="pagina"><h1>⏱️ Provas e simulados</h1>
    <p class="sub">Prova de módulo: questões exclusivas + exercícios sorteados. Simulado: mistura a semana inteira.</p>
    <h2>Simulados semanais</h2><div class="grade">${semanas.map(s => { const mp = melhorProva(`semana${s}`);
      return `<div class="numero"><b>Semana ${s}</b><span>${mp != null ? `melhor nota: ${mp}` : "ainda não feito"}</span><div class="botoes"><a class="botao primario" href="#/simulado/${s}">Fazer simulado</a></div></div>`; }).join("")}</div>
    <h2>Provas por módulo</h2><div class="cartao"><table class="tab"><tr><th>Módulo</th><th>Melhor nota</th><th>Vezes</th><th></th></tr>
      ${CURSO.modulos.map(m => { const ps = PROG.provas.filter(p => p.ref === m.id);
        return `<tr><td>S${m.semana} · ${esc(m.titulo)}</td><td>${ps.length ? Math.max(...ps.map(p => p.nota)) : "—"}</td><td>${ps.length}</td><td><a href="#/prova/${m.id}">fazer →</a></td></tr>`; }).join("")}
    </table></div>
    ${hist.length ? `<h2>Últimas provas</h2><div class="cartao"><table class="tab"><tr><th>Data</th><th>Prova</th><th>Nota</th><th>Acertos</th><th>Tempo</th></tr>
      ${hist.map(p => `<tr><td>${dataBR(p.data)} ${p.hora || ""}</td><td>${esc(p.titulo || p.ref)}</td><td><b>${p.nota}</b></td><td>${p.acertos}/${p.total}</td><td>${Math.floor(p.tempo_s / 60)}:${String(p.tempo_s % 60).padStart(2, "0")}</td></tr>`).join("")}</table></div>` : ""}
  </div>`;
}

/* ------------------------------------------------------------------ revisão */
function telaRevisao(alvo) {
  const devidos = paraRevisar();
  const feitos = Object.entries(PROG.exercicios).filter(([id, e]) => e.status === "feito" && EX[id] && !EX[id].ex.so_prova);
  const dificeis = Object.entries(PROG.exercicios).filter(([id, e]) => EX[id] && !EX[id].ex.so_prova &&
    ((e.status === "tentando") || (e.tentativas_ate_acertar || 0) >= 3));
  const linha = (id, extra = "") => { const { ex, mod } = EX[id];
    return `<li>${icone(id)} <span class="tit"><a href="#/ex/${id}/zero">${esc(ex.titulo)}</a> <small class="atalho">· S${mod.semana} ${esc(mod.titulo)}</small></span>${extra}<a class="botao" href="#/ex/${id}/zero">Refazer do zero</a></li>`; };
  alvo.innerHTML = `<div class="pagina"><h1>🔁 Revisão</h1>
    <p class="sub">Repetição espaçada: depois que você acerta, o exercício volta em 1, 3, 7, 14 e 30 dias. Refazer do zero = editor limpo, sem olhar a solução antiga.</p>
    <h2>Para hoje (${devidos.length})</h2>
    <div class="cartao">${devidos.length ? `<ul class="lista-ex">${devidos.map(d => linha(d.id, d.atraso > 0 ? `<span class="selo tentando">${d.atraso} dia(s) de atraso</span>` : "")).join("")}</ul>` : "Nada pendente hoje. 🎉 Siga para o módulo do dia."}</div>
    <h2>Onde você teve mais dificuldade (${dificeis.length})</h2>
    <div class="cartao">${dificeis.length ? `<ul class="lista-ex">${dificeis.map(([id, e]) => linha(id, `<span class="selo">${e.tentativas} tentativas</span>`)).join("")}</ul>` : "Nenhum por enquanto."}</div>
    <h2>Sorteio rápido</h2>
    <div class="cartao"><p style="margin-top:0">5 exercícios que você já resolveu, para refazer de memória.</p>
      <div class="botoes"><button class="primario" id="b-sortear" ${feitos.length ? "" : "disabled"}>🎲 Sortear 5</button></div><ul class="lista-ex" id="sorteio"></ul></div>
  </div>`;
  $("#b-sortear").onclick = () => { $("#sorteio").innerHTML = embaralhar(feitos).slice(0, 5).map(([id]) => linha(id)).join(""); };
}

/* ------------------------------------------------------------------ início */
window.addEventListener("hashchange", rotear);
window.addEventListener("beforeunload", e => { if (provaAtual && !provaAtual.fim) { e.preventDefault(); e.returnValue = ""; } });
(async () => {
  try {
    await carregar();
    const prox = proximoPendente(); if (prox) abertos.add(prox.m.id);
    rotear();
  } catch (e) {
    $("#principal").innerHTML = `<div class="pagina"><h1>Não consegui carregar</h1><div class="caixa-erro">O servidor está rodando? Abra pelo INICIAR.bat e use o endereço http://localhost:8765<pre>${esc(e.message)}</pre></div></div>`;
  }
})();
