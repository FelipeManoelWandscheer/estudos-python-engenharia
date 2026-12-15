"""
Servidor do Treino Python (roda só no seu computador).

Como iniciar:
  - dê dois cliques em INICIAR.bat, ou
  - no terminal do VS Code:  .venv\\Scripts\\python treino\\servidor.py

Depois abra http://localhost:8765 no navegador (ele abre sozinho).
Para parar: feche a janela preta ou aperte Ctrl + C nela.

Seu progresso fica salvo em treino/dados/progresso.json (vai para o GitHub no Commit + Sync).
"""
import datetime
import json
import os
import random
import runpy
import subprocess
import sys
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PASTA = Path(__file__).resolve().parent


# Mudança: a raiz do projeto agora é a primeira pasta (subindo a partir daqui)
# que contém ".git". Se nenhuma tiver, usa a pasta acima de treino/, como antes.
def achar_raiz_repo():
    for pasta in [PASTA, *PASTA.parents]:
        if (pasta / ".git").exists():
            return pasta
    return PASTA.parent


REPO = achar_raiz_repo()
WEB = PASTA / "web"
CONTEUDO = PASTA / "conteudo"
DADOS = PASTA / "dados"
ARQ_PROGRESSO = DADOS / "progresso.json"
CORRETOR = PASTA / "corretor.py"
MARCADOR = "@@RESULTADO_TREINO@@"
PORTA = 8765
TEMPO_LIMITE = 10  # segundos

trava = threading.Lock()
_cache = {"assinatura": None, "curso": None}


# ---------------------------------------------------------------------------
# Conteúdo
# ---------------------------------------------------------------------------
def assinatura_conteudo():
    arquivos = sorted(CONTEUDO.glob("*.py"))
    return tuple((p.name, p.stat().st_mtime) for p in arquivos)


def carregar_curso():
    ass = assinatura_conteudo()
    if _cache["assinatura"] == ass and _cache["curso"] is not None:
        return _cache["curso"]
    modulos, erros = [], []
    for p in sorted(CONTEUDO.glob("m*.py")):
        try:
            m = runpy.run_path(str(p))["MODULO"]
            m["_arquivo"] = p.name
            modulos.append(m)
        except Exception as e:  # noqa: BLE001
            erros.append(f"{p.name}: {type(e).__name__}: {e}")
    futuro = []
    roteiro = CONTEUDO / "_roteiro.py"
    if roteiro.exists():
        try:
            futuro = runpy.run_path(str(roteiro)).get("FUTURO", [])
        except Exception as e:  # noqa: BLE001
            erros.append(f"_roteiro.py: {e}")
    modulos.sort(key=lambda m: (m.get("semana", 0), m.get("ordem", 0), m["id"]))
    exercicios, missoes = {}, {}
    for m in modulos:
        for ex in m.get("exercicios", []) + m.get("prova", []):
            ex["modulo"] = m["id"]
            exercicios[ex["id"]] = ex
        for ex in m.get("prova", []):
            ex["so_prova"] = True
        if m.get("missao"):
            m["missao"]["modulo"] = m["id"]
            missoes[m["missao"]["id"]] = m["missao"]
    semanas_com_modulo = {m.get("semana") for m in modulos}
    futuro = [f for f in futuro if f.get("semana") not in semanas_com_modulo]
    curso = {"modulos": modulos, "exercicios": exercicios, "missoes": missoes,
             "futuro": futuro, "erros": erros}
    _cache.update(assinatura=ass, curso=curso)
    return curso


def publico_ex(ex):
    d = {k: v for k, v in ex.items() if k not in ("testes",)}
    d["n_testes"] = len(ex.get("testes", []))
    return d


def curso_publico():
    c = carregar_curso()
    mods = []
    for m in c["modulos"]:
        d = {k: v for k, v in m.items() if k not in ("exercicios", "prova", "missao")}
        d["exercicios"] = [publico_ex(e) for e in m.get("exercicios", [])]
        d["prova"] = [publico_ex(e) for e in m.get("prova", [])]
        if m.get("missao"):
            d["missao"] = {k: v for k, v in m["missao"].items() if k != "testes"}
        mods.append(d)
    return {"modulos": mods, "futuro": c["futuro"], "erros": c["erros"], "repo": str(REPO)}


# ---------------------------------------------------------------------------
# Progresso
# ---------------------------------------------------------------------------
def hoje():
    return datetime.date.today().isoformat()


def progresso_vazio():
    return {"versao": 1, "exercicios": {}, "missoes": {}, "provas": [], "teoria": {}, "dias": {}}


def ler_progresso():
    if ARQ_PROGRESSO.exists():
        try:
            p = json.loads(ARQ_PROGRESSO.read_text(encoding="utf-8"))
            base = progresso_vazio()
            base.update(p)
            return base
        except Exception:  # noqa: BLE001
            copia = ARQ_PROGRESSO.with_suffix(f".quebrado-{int(datetime.datetime.now().timestamp())}.json")
            ARQ_PROGRESSO.replace(copia)
    return progresso_vazio()


def salvar_progresso(p):
    DADOS.mkdir(exist_ok=True)
    tmp = ARQ_PROGRESSO.with_suffix(".tmp")
    tmp.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, ARQ_PROGRESSO)


def registrar_exercicio(ex_id, ok, conteudo, zero=False, prova=False):
    with trava:
        p = ler_progresso()
        e = p["exercicios"].setdefault(ex_id, {"status": "novo", "tentativas": 0})
        agora = datetime.datetime.now().isoformat(timespec="seconds")
        if prova:
            # Na prova, só registra acertos; erro ou branco não mexe no seu treino.
            if ok and e.get("status") != "feito":
                e["status"] = "feito"
                e["resolvido_em"] = hoje()
                e["via_prova"] = True
                salvar_progresso(p)
            return p
        e["tentativas"] = e.get("tentativas", 0) + 1
        e["ultima"] = agora
        e.setdefault("primeira", agora)
        if not prova:
            e["codigo"] = conteudo
        if ok:
            if e.get("status") != "feito":
                e["status"] = "feito"
                e["resolvido_em"] = hoje()
                e["tentativas_ate_acertar"] = e["tentativas"]
            if zero:
                e["revisoes"] = e.get("revisoes", 0) + 1
                e["ultima_revisao"] = hoje()
            p["dias"][hoje()] = p["dias"].get(hoje(), 0) + 1
        elif e.get("status") != "feito":
            e["status"] = "tentando"
        salvar_progresso(p)
        return p


# ---------------------------------------------------------------------------
# Rodar código
# ---------------------------------------------------------------------------
def rodar_corretor(pedido, cwd=None):
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    env["MPLBACKEND"] = "Agg"
    pasta_tmp = None
    if cwd is None:
        pasta_tmp = tempfile.TemporaryDirectory()
        cwd = pasta_tmp.name
    try:
        r = subprocess.run([sys.executable, str(CORRETOR)],
                           input=json.dumps(pedido).encode("utf-8"),
                           capture_output=True, timeout=TEMPO_LIMITE, cwd=cwd, env=env)
        texto = r.stdout.decode("utf-8", errors="replace")
        if MARCADOR in texto:
            return json.loads(texto.rsplit(MARCADOR, 1)[1])
        return {"saida": texto, "testes": [], "ok": False,
                "erro": {"tipo": "Erro interno", "linha": None, "trecho": "",
                         "mensagem": r.stderr.decode("utf-8", errors="replace")[-1500:],
                         "explicacao": "O corretor não conseguiu terminar. Veja a mensagem original."}}
    except subprocess.TimeoutExpired:
        return {"saida": "", "testes": [], "ok": False,
                "erro": {"tipo": "Tempo esgotado", "linha": None, "trecho": "", "mensagem": "",
                         "explicacao": f"Seu código rodou por mais de {TEMPO_LIMITE} segundos e foi "
                                       "interrompido. Quase sempre é um laço infinito: no `while`, a "
                                       "condição nunca fica falsa. Você está mudando a variável dentro do laço?"}}
    finally:
        if pasta_tmp:
            try:
                pasta_tmp.cleanup()
            except Exception:  # noqa: BLE001
                pass


def normaliza(s):
    linhas = [l.rstrip() for l in (s or "").replace("\r\n", "\n").split("\n")]
    while linhas and linhas[-1] == "":
        linhas.pop()
    while linhas and linhas[0] == "":
        linhas.pop(0)
    return linhas


# Pastas que a busca em todo o projeto não deve olhar.
PASTAS_IGNORADAS = {".git", ".venv", "treino", "__pycache__", ".ipynb_checkpoints"}


def buscar_no_projeto(nomes):
    """Mudança: procura em todo o REPO um arquivo com um destes nomes
    (sem diferenciar maiúsculas/minúsculas). Se achar vários, fica com o
    modificado mais recentemente. Devolve None se não achar nenhum."""
    nomes = {n.lower() for n in nomes}
    achados = []
    for raiz, pastas, arquivos in os.walk(REPO):
        # tirar as pastas ignoradas da lista faz o os.walk não entrar nelas
        pastas[:] = [p for p in pastas if p.lower() not in PASTAS_IGNORADAS]
        for nome in arquivos:
            if nome.lower() in nomes:
                achados.append(Path(raiz) / nome)
    if not achados:
        return None
    return max(achados, key=lambda p: p.stat().st_mtime)


def ler_arquivo_missao(missao):
    base = REPO / missao["arquivo"]
    candidatos = [base.with_suffix(".ipynb"), base.with_suffix(".py")] if base.suffix == "" else [base]
    # Mudança: se não estiver no lugar esperado, procura pelo mesmo nome no projeto todo.
    if not any(c.exists() for c in candidatos):
        achado = buscar_no_projeto([c.name for c in candidatos])
        candidatos = [achado] if achado else []
    for c in candidatos:
        if c.exists():
            if c.suffix == ".ipynb":
                nb = json.loads(c.read_text(encoding="utf-8"))
                blocos = []
                for cel in nb.get("cells", []):
                    if cel.get("cell_type") != "code":
                        continue
                    src = cel.get("source", "")
                    src = "".join(src) if isinstance(src, list) else str(src)
                    linhas = [l for l in src.splitlines() if not l.lstrip().startswith(("%", "!"))]
                    blocos.append("\n".join(linhas))
                return c, "\n\n".join(blocos)
            return c, c.read_text(encoding="utf-8")
    return None, None


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------
TIPOS = {".html": "text/html; charset=utf-8", ".js": "application/javascript; charset=utf-8",
         ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml", ".png": "image/png",
         ".ico": "image/x-icon", ".json": "application/json"}


class Atendente(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def responder(self, dados, codigo=200, tipo="application/json; charset=utf-8"):
        corpo = dados if isinstance(dados, bytes) else json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        caminho = self.path.split("?")[0]
        if caminho in ("/", "/index.html"):
            return self.arquivo(WEB / "index.html")
        if caminho.startswith("/web/"):
            alvo = (WEB / caminho[5:]).resolve()
            if WEB.resolve() in alvo.parents and alvo.exists():
                return self.arquivo(alvo)
            return self.responder({"erro": "não encontrado"}, 404)
        if caminho == "/api/estado":
            return self.responder({"curso": curso_publico(), "progresso": ler_progresso(), "hoje": hoje()})
        return self.responder({"erro": "não encontrado"}, 404)

    def arquivo(self, p):
        self.responder(p.read_bytes(), 200, TIPOS.get(p.suffix, "application/octet-stream"))

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length", 0))
            corpo = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
            rota = self.path.split("?")[0]
            acao = {
                "/api/rodar": self.api_rodar,
                "/api/verificar": self.api_verificar,
                "/api/rascunho": self.api_rascunho,
                "/api/missao": self.api_missao,
                "/api/prova": self.api_prova,
                "/api/teoria": self.api_teoria,
            }.get(rota)
            if not acao:
                return self.responder({"erro": "rota desconhecida"}, 404)
            return self.responder(acao(corpo))
        except Exception as e:  # noqa: BLE001
            return self.responder({"erro": f"{type(e).__name__}: {e}"}, 500)

    # --- ações -------------------------------------------------------------
    def api_rodar(self, c):
        return rodar_corretor({"modo": "rodar", "codigo": c.get("codigo", ""), "entrada": c.get("entrada", "")})

    def api_verificar(self, c):
        curso = carregar_curso()
        ex = curso["exercicios"].get(c.get("id"))
        if not ex:
            return {"erro": "exercício não encontrado"}
        zero, prova = bool(c.get("zero")), bool(c.get("prova"))
        if ex.get("tipo") == "prever":
            r = rodar_corretor({"modo": "rodar", "codigo": ex["codigo"], "entrada": ex.get("entrada", "")})
            real = r["saida"]
            if r.get("erro"):
                real = (real + ("\n" if real and not real.endswith("\n") else "") + r["erro"]["tipo"])
            prev = c.get("previsao", "")
            ok = normaliza(prev) == normaliza(real)
            p = registrar_exercicio(ex["id"], ok, prev, zero, prova)
            return {"ok": ok, "tipo": "prever", "previsao": prev, "saida_real": real,
                    "progresso": p["exercicios"][ex["id"]]}
        r = rodar_corretor({"modo": "verificar", "codigo": c.get("codigo", ""),
                            "entrada": ex.get("entrada", ""), "testes": ex.get("testes", [])})
        p = registrar_exercicio(ex["id"], bool(r.get("ok")), c.get("codigo", ""), zero, prova)
        r["progresso"] = p["exercicios"][ex["id"]]
        return r

    def api_rascunho(self, c):
        with trava:
            p = ler_progresso()
            e = p["exercicios"].setdefault(c["id"], {"status": "novo", "tentativas": 0})
            e["rascunho"] = c.get("codigo", "")
            salvar_progresso(p)
        return {"ok": True}

    def api_teoria(self, c):
        with trava:
            p = ler_progresso()
            p["teoria"][c["modulo"]] = hoje()
            salvar_progresso(p)
        return {"ok": True}

    def api_missao(self, c):
        curso = carregar_curso()
        m = curso["missoes"].get(c.get("id"))
        if not m:
            return {"erro": "missão não encontrada"}
        arq, codigo = ler_arquivo_missao(m)
        if arq is None:
            return {"ok": False, "arquivo_nao_encontrado": True,
                    # Mudança: avisa que também procurou no projeto todo.
                    "procurado": [str((REPO / m["arquivo"]).with_suffix(s)) for s in (".ipynb", ".py")]
                                 + ["ou em qualquer pasta do projeto"]}
        r = rodar_corretor({"modo": "verificar", "codigo": codigo, "entrada": m.get("entrada", ""),
                            "testes": m.get("testes", [])}, cwd=str(arq.parent))
        r["arquivo"] = str(arq)
        with trava:
            p = ler_progresso()
            reg = p["missoes"].setdefault(m["id"], {"status": "tentando", "tentativas": 0})
            reg["tentativas"] += 1
            reg["ultima"] = hoje()
            if r.get("ok") and reg["status"] != "feita":
                reg["status"] = "feita"
                reg["feita_em"] = hoje()
            salvar_progresso(p)
            r["progresso"] = reg
        return r

    def api_prova(self, c):
        with trava:
            p = ler_progresso()
            reg = dict(c)
            reg["data"] = hoje()
            reg["hora"] = datetime.datetime.now().strftime("%H:%M")
            p["provas"].append(reg)
            salvar_progresso(p)
        return {"ok": True}


def main():
    DADOS.mkdir(exist_ok=True)
    url = f"http://localhost:{PORTA}"
    try:
        servidor = ThreadingHTTPServer(("127.0.0.1", PORTA), Atendente)
    except OSError:
        print(f"A porta {PORTA} já está em uso. O treino provavelmente já está aberto.")
        print(f"Abrindo {url} ...")
        webbrowser.open(url)
        return
    c = carregar_curso()
    print("=" * 60)
    print("  Treino Python · Engenharia")
    print(f"  Aberto em: {url}")
    print(f"  Módulos carregados: {len(c['modulos'])}")
    for e in c["erros"]:
        print("  ATENÇÃO, erro no conteúdo:", e)
    print("  Para parar: feche esta janela ou aperte Ctrl + C")
    print("=" * 60)
    if not os.environ.get("TREINO_SEM_NAVEGADOR"):
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nTreino encerrado. Até a próxima!")


if __name__ == "__main__":
    main()
