"""
Corretor do Treino Python.

Roda o código do aluno em um processo separado (o servidor chama este arquivo),
confere os testes do exercício e devolve o resultado em JSON.
Assim, se o código tiver um laço infinito, só este processo é interrompido.

Você não precisa mexer neste arquivo.
"""
import builtins
import io
import json
import math
import re
import sys
import tokenize
import traceback

LIMITE_SAIDA = 50_000
NOME_ARQ = "<seu código>"
MARCADOR = "@@RESULTADO_TREINO@@"


class SaidaGrandeDemais(Exception):
    pass


class FaltouEntrada(Exception):
    pass


class SaidaLimitada(io.StringIO):
    def write(self, s):
        if self.tell() + len(s) > LIMITE_SAIDA:
            super().write(s[: max(0, LIMITE_SAIDA - self.tell())])
            raise SaidaGrandeDemais()
        return super().write(s)


# ---------------------------------------------------------------------------
# Explicações amigáveis dos erros
# ---------------------------------------------------------------------------
REGRAS = [
    ("NameError", r"name '(\w+)' is not defined",
     "O Python não conhece o nome `{0}`. Ou você ainda não criou essa variável (ou função) "
     "antes desta linha, ou digitou diferente. Maiúsculas contam: `L` e `l` são nomes diferentes. "
     "Se era para ser um texto, faltaram as aspas."),
    ("TypeError", r"can only concatenate str",
     "Você tentou juntar texto com número usando `+`. Use uma f-string, por exemplo "
     "`f\"M = {{M}} kN.m\"`, ou separe com vírgula no print."),
    ("TypeError", r"unsupported operand type\(s\) for \^",
     "Em Python, potência é `**` e não `^`. Exemplo: h ao cubo é `h**3`."),
    ("TypeError", r"'tuple'",
     "Apareceu uma *tupla* (vários valores juntos). Quase sempre é vírgula no lugar do ponto decimal: "
     "`5,5` vira dois números (5 e 5). Use `5.5`."),
    ("TypeError", r"can't multiply sequence by non-int",
     "Você está multiplicando um texto por um número com casas decimais. Lembre: `input()` sempre devolve "
     "texto. Converta antes com `float(...)`."),
    ("TypeError", r"unsupported operand type\(s\).*'str'",
     "Você está fazendo conta com um texto (str). Lembre: `input()` sempre devolve texto. "
     "Converta com `float(...)` antes de fazer a conta."),
    ("TypeError", r"unsupported operand type\(s\).*'NoneType'",
     "Um dos valores da conta é `None` (vazio). Geralmente é uma função que usa `print` "
     "no lugar de `return`, então ela não devolve nada."),
    ("TypeError", r"missing (\d+) required positional argument",
     "A função foi chamada com menos valores do que o `def` pede. Confira quantos parâmetros ela tem."),
    ("TypeError", r"takes (\d+) positional arguments? but (\d+)",
     "A função foi chamada com mais valores do que o `def` aceita. Confira os parâmetros."),
    ("TypeError", r"'(float|int)' object is not callable",
     "Você colocou parênteses logo depois de um número ou variável, como `2(L)`. "
     "Em Python a multiplicação precisa do `*`: `2*(L)`. Outra causa: você usou o nome de uma "
     "função como nome de variável."),
    ("TypeError", r"not supported between instances of 'str'",
     "Você está comparando texto com número. Converta o texto com `float(...)`."),
    ("TypeError", r"unsupported format string passed to NoneType",
     "Você tentou formatar um valor `None`. Provavelmente a função não tem `return`."),
    ("ValueError", r"could not convert string to float: '?(.*?)'?$",
     "`float()` recebeu um texto que não é um número: `{0}`. Se tem vírgula, troque por ponto "
     "com `.replace(\",\", \".\")` antes de converter."),
    ("ValueError", r"invalid literal for int\(\)",
     "`int()` só aceita números inteiros (`'4'` sim, `'4.5'` não). Use `float()` ou `int(float(x))`."),
    ("ValueError", r"[Ii]nvalid format specifier|Unknown format code",
     "O formato dentro das chaves da f-string está errado. O padrão é `{{valor:.2f}}`. "
     "A unidade (kN, m) vai FORA das chaves."),
    ("ZeroDivisionError", r"",
     "Divisão por zero. Alguma variável do denominador vale 0. Confira os valores."),
    ("IndentationError", r"expected an indented block",
     "Depois de uma linha que termina com `:` (if, else, for, while, def), a linha de baixo precisa "
     "começar com 4 espaços de recuo (tecla Tab)."),
    ("IndentationError", r"unexpected indent",
     "Esta linha tem espaços no começo sem motivo. Tire o recuo dela."),
    ("IndentationError", r"unindent does not match",
     "Os recuos estão desalinhados. Use sempre 4 espaços por nível."),
    ("SyntaxError", r"expected ':'",
     "Faltou o `:` no fim da linha do if / elif / else / for / while / def."),
    ("SyntaxError", r"was never closed|unexpected EOF|incomplete input",
     "Algo foi aberto e não foi fechado: um parêntese `(`, colchete `[` ou chave `{{`. Conte os pares."),
    ("SyntaxError", r"unterminated (triple-quoted )?string",
     "Aspas abertas e não fechadas. Todo texto precisa de aspas no começo e no fim: `\"Viga V1\"`."),
    ("SyntaxError", r"forgot a comma",
     "Provavelmente é um **texto sem aspas** (ex.: `nome = Viga V1` deveria ser `nome = \"Viga V1\"`) "
     "ou faltou uma vírgula entre dois valores."),
    ("SyntaxError", r"Maybe you meant '==' ",
     "Para comparar use `==` (dois iguais). Um `=` só serve para guardar um valor na variável."),
    ("SyntaxError", r"cannot assign to",
     "Do lado esquerdo do `=` só pode ir o nome da variável. Exemplo: `A = b * h` (e não `b * h = A`)."),
    ("SyntaxError", r"invalid decimal literal",
     "Número colado em letra. Nome de variável não pode começar com número (use `L2`, não `2L`) "
     "e multiplicação precisa do `*` (`2*L`)."),
    ("SyntaxError", r"invalid character",
     "Tem um caractere estranho (talvez `×`, `–`, `²` ou aspas “curvas” vindas de outro programa). "
     "Apague e digite de novo pelo teclado."),
    ("SyntaxError", r"f-string",
     "Erro dentro da f-string. Confira se as chaves `{{ }}` estão abrindo e fechando certo."),
    ("SyntaxError", r"invalid syntax",
     "Erro de escrita (sintaxe). Olhe a linha indicada e a de cima: parênteses, aspas, `:` "
     "e vírgula no lugar de ponto são os suspeitos de sempre."),
    ("AttributeError", r"has no attribute '(\w+)'",
     "Este tipo de valor não tem `.{0}`. Confira o nome (maiúsculas contam) e o tipo da variável."),
    ("IndexError", r"",
     "Você pediu uma posição que não existe na lista. Lembre que a contagem começa em 0."),
    ("KeyError", r"",
     "Essa chave não existe no dicionário. Confira o nome exato."),
    ("RecursionError", r"",
     "A função chama a si mesma sem parar."),
]


def explicar(tipo, msg):
    for t, padrao, texto in REGRAS:
        if t == tipo:
            m = re.search(padrao, msg)
            if m:
                try:
                    return texto.format(*m.groups())
                except (IndexError, KeyError):
                    return texto
    if tipo in ("SyntaxError", "IndentationError", "TabError"):
        return ("Erro de escrita (sintaxe). Olhe a linha indicada e a de cima: parênteses, aspas, "
                "`:` e recuos.")
    return "Leia a mensagem original abaixo; a última linha costuma dizer o problema."


def linha_do_codigo(codigo, n):
    linhas = codigo.splitlines()
    if n and 1 <= n <= len(linhas):
        return linhas[n - 1]
    return ""


def erro_sintaxe(e, codigo):
    tipo = type(e).__name__
    msg = e.msg if hasattr(e, "msg") else str(e)
    return {
        "tipo": tipo,
        "mensagem": f"{tipo}: {msg}",
        "linha": e.lineno,
        "trecho": linha_do_codigo(codigo, e.lineno),
        "explicacao": explicar(tipo, msg),
    }


def erro_execucao(e, codigo):
    tipo = type(e).__name__
    msg = str(e)
    tb = traceback.extract_tb(e.__traceback__)
    meus = [f for f in tb if f.filename == NOME_ARQ]
    n = meus[-1].lineno if meus else None
    return {
        "tipo": tipo,
        "mensagem": f"{tipo}: {msg}",
        "linha": n,
        "trecho": linha_do_codigo(codigo, n),
        "explicacao": explicar(tipo, msg),
    }


# ---------------------------------------------------------------------------
# Execução
# ---------------------------------------------------------------------------
def executar(codigo, entrada=""):
    saida = SaidaLimitada()
    fonte = io.StringIO(entrada or "")

    def input_simulado(prompt=""):
        saida.write(str(prompt))
        linha = fonte.readline()
        if linha == "":
            raise FaltouEntrada()
        valor = linha.rstrip("\r\n")
        saida.write(valor + "\n")
        return valor

    ns = {"__name__": "__main__", "input": input_simulado}
    erro = None
    velho = sys.stdout
    sys.stdout = saida
    try:
        obj = compile(codigo, NOME_ARQ, "exec")
        exec(obj, ns)
    except SyntaxError as e:
        erro = erro_sintaxe(e, codigo)
    except SaidaGrandeDemais:
        erro = {"tipo": "Saída grande demais", "mensagem": "", "linha": None, "trecho": "",
                "explicacao": "Seu código imprimiu texto demais e foi interrompido. "
                              "Provavelmente um laço que não para (while) com um print dentro."}
    except FaltouEntrada:
        erro = {"tipo": "Faltou entrada", "mensagem": "", "linha": None, "trecho": "",
                "explicacao": "O programa chamou `input()` mais vezes do que o exercício fornece. "
                              "Confira quantos dados o enunciado pede e se o input não está dentro de um laço."}
    except SystemExit:
        pass
    except BaseException as e:  # noqa: BLE001 - queremos mostrar qualquer erro ao aluno
        erro = erro_execucao(e, codigo)
    finally:
        sys.stdout = velho
    return ns, saida.getvalue(), erro


def chamar_silencioso(funcao, *args, **kwargs):
    velho = sys.stdout
    sys.stdout = SaidaLimitada()
    try:
        return funcao(*args, **kwargs)
    finally:
        sys.stdout = velho


# ---------------------------------------------------------------------------
# Comparações
# ---------------------------------------------------------------------------
def como_numero(x):
    if isinstance(x, (bool, str)) or x is None:
        return None
    try:
        return float(x)
    except Exception:  # noqa: BLE001
        return None


def fmt(v):
    if isinstance(v, bool):
        return str(v)
    n = como_numero(v)
    if n is not None and not isinstance(v, (list, tuple)):
        if n == int(n) and abs(n) < 1e15:
            return str(int(n)) if isinstance(v, int) else f"{n:g}"
        return f"{n:.6g}"
    return repr(v)


def compara(real, esperado, rel=1e-4, abs_=1e-9):
    """Devolve (ok, observacao)."""
    if isinstance(esperado, bool):
        if isinstance(real, bool) or type(real).__name__ == "bool_":
            return bool(real) == esperado, ""
        return False, f"era esperado um valor lógico (True/False), mas veio {type(real).__name__}"
    if isinstance(esperado, (int, float)):
        n = como_numero(real)
        if n is None:
            if isinstance(real, str):
                return False, "o valor é um texto (str), não um número. Tem aspas? Faltou float()?"
            if isinstance(real, tuple):
                return False, "o valor virou uma tupla. Vírgula no lugar do ponto decimal?"
            if real is None:
                return False, "o valor é None (vazio). Faltou return?"
            return False, f"o valor é do tipo {type(real).__name__}, não um número"
        if math.isclose(n, float(esperado), rel_tol=rel, abs_tol=abs_):
            return True, ""
        return False, ""
    if isinstance(esperado, str):
        if not isinstance(real, str):
            return False, f"era esperado um texto, mas veio {type(real).__name__}"
        return real == esperado, ""
    if isinstance(esperado, (list, tuple)):
        if not isinstance(real, (list, tuple)):
            return False, f"eram esperados {len(esperado)} valores, mas veio um só"
        if len(real) != len(esperado):
            return False, f"eram esperados {len(esperado)} valores, mas vieram {len(real)}"
        for r, e in zip(real, esperado):
            ok, obs = compara(r, e, rel, abs_)
            if not ok:
                return False, obs
        return True, ""
    if esperado is None:
        return real is None, ""
    return real == esperado, ""


def com_ponto(s):
    s = s.strip()
    return s if s.endswith((".", "?", "!")) else s + "."


def normaliza_saida(s):
    linhas = [l.rstrip() for l in s.replace("\r\n", "\n").split("\n")]
    while linhas and linhas[-1] == "":
        linhas.pop()
    while linhas and linhas[0] == "":
        linhas.pop(0)
    return "\n".join(linhas)


def sem_comentarios(codigo):
    try:
        toks = tokenize.generate_tokens(io.StringIO(codigo).readline)
        partes = []
        for t in toks:
            if t.type == tokenize.COMMENT:
                continue
            partes.append(t)
        return tokenize.untokenize(partes)
    except Exception:  # noqa: BLE001
        return codigo


NUM_RE = re.compile(r"[-+]?\d+(?:[.,]\d+)?(?:[eE][-+]?\d+)?")


def numeros_na_saida(saida):
    nums = []
    for m in NUM_RE.findall(saida):
        try:
            nums.append(float(m.replace(",", ".")))
        except ValueError:
            pass
    return nums


def trocar_valores(codigo, valores):
    novo = codigo
    faltando = []
    for nome, val in valores.items():
        padrao = re.compile(rf"^([ \t]*){re.escape(nome)}[ \t]*=(?!=).*$", re.M)
        if padrao.search(novo):
            novo = padrao.sub(lambda m: f"{m.group(1)}{nome} = {val!r}", novo, count=1)
        else:
            faltando.append(nome)
    return novo, faltando


# ---------------------------------------------------------------------------
# Testes
# ---------------------------------------------------------------------------
def t_variavel(t, ctx):
    nome = t["nome"]
    ns = ctx["ns"]
    if nome not in ns:
        return False, (f"Não encontrei a variável `{nome}`. Crie com esse nome exato "
                       "(maiúsculas e minúsculas contam).")
    real = ns[nome]
    ok, obs = compara(real, t["valor"], t.get("tol_rel", 1e-4), t.get("tol_abs", 1e-9))
    if ok:
        return True, ""
    partes = [f"`{nome}` vale {fmt(real)}"]
    if t.get("mostrar", True):
        partes.append(f"mas o esperado é {fmt(t['valor'])}" if isinstance(t["valor"], str) is False
                      else f"mas o esperado é {t['valor']!r}")
    else:
        partes.append("e esse não é o valor esperado")
    texto = ", ".join(partes) + "."
    if obs:
        texto += " Obs.: " + com_ponto(obs)
    if t.get("msg"):
        texto += " " + t["msg"]
    return False, texto


def t_tipo_var(t, ctx):
    nome = t["nome"]
    if nome not in ctx["ns"]:
        return False, f"Não encontrei a variável `{nome}`."
    real = type(ctx["ns"][nome]).__name__
    if real == t["tipo_py"]:
        return True, ""
    return False, (f"`{nome}` é do tipo `{real}`, mas deveria ser `{t['tipo_py']}`. " + t.get("msg", ""))


def t_saida_contem(t, ctx):
    saida = ctx["saida"]
    alvo = t["texto"]
    if alvo in saida:
        return True, ""
    base = t.get("msg", "")
    compacto = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
    if alvo.lower() in saida.lower():
        return False, f"Quase! Confira maiúsculas e minúsculas. Esperado: `{alvo}`. {base}"
    if compacto(alvo) in compacto(saida):
        return False, f"Quase! Confira os espaços. Esperado: `{alvo}`. {base}"
    return False, f"A saída deveria mostrar `{alvo}`. {base}"


def t_saida_nao_contem(t, ctx):
    if t["texto"] in ctx["saida"]:
        return False, f"A saída NÃO deveria mostrar `{t['texto']}`. " + t.get("msg", "")
    return True, ""


def t_saida_igual(t, ctx):
    real = normaliza_saida(ctx["saida"])
    esperado = normaliza_saida(t["texto"])
    if real == esperado:
        return True, ""
    return False, ("A saída deveria ser exatamente:\n" + esperado +
                   ("\n" + t["msg"] if t.get("msg") else ""))


def t_saida_regex(t, ctx):
    if re.search(t["padrao"], ctx["saida"], re.M):
        return True, ""
    return False, t.get("msg", "A saída não está no formato pedido.")


def t_saida_tem_numero(t, ctx):
    alvo = float(t["valor"])
    rel = t.get("tol_rel", 0.01)
    for n in numeros_na_saida(ctx["saida"]):
        if math.isclose(n, alvo, rel_tol=rel, abs_tol=t.get("tol_abs", 1e-9)):
            return True, ""
    if t.get("mostrar", True):
        return False, f"Não encontrei o valor ≈ {fmt(alvo)} na saída. " + t.get("msg", "")
    return False, t.get("msg", "Um dos valores da saída não está certo.")


def t_saida_linhas(t, ctx):
    linhas = [l for l in ctx["saida"].splitlines() if l.strip()]
    n = len(linhas)
    if "n" in t and n != t["n"]:
        return False, f"A saída tem {n} linha(s), mas deveria ter {t['n']}. " + t.get("msg", "")
    if "min" in t and n < t["min"]:
        return False, f"A saída tem {n} linha(s), mas deveria ter pelo menos {t['min']}. " + t.get("msg", "")
    return True, ""


def contexto_eval(ctx):
    d = dict(ctx["ns"])
    d["__saida__"] = ctx["saida"]
    d["__codigo__"] = ctx["codigo"]
    d["math"] = math
    return d


def t_expr(t, ctx):
    try:
        real = chamar_silencioso(eval, t["expr"], contexto_eval(ctx))
    except Exception as e:  # noqa: BLE001
        return False, t.get("msg_erro") or f"Não consegui conferir ({type(e).__name__}: {e}). " + t.get("msg", "")
    ok, obs = compara(real, t["valor"], t.get("tol_rel", 1e-4), t.get("tol_abs", 1e-9))
    if ok:
        return True, ""
    texto = f"`{t['expr']}` deu {fmt(real)}"
    if t.get("mostrar", True):
        texto += f", mas o esperado é {fmt(t['valor'])}"
    texto += "."
    if obs:
        texto += " Obs.: " + com_ponto(obs)
    return False, texto + " " + t.get("msg", "")


def t_verdadeiro(t, ctx):
    try:
        ok = bool(chamar_silencioso(eval, t["expr"], contexto_eval(ctx)))
    except Exception:  # noqa: BLE001
        ok = False
    return (True, "") if ok else (False, t.get("msg", "Condição não atendida."))


def t_codigo_contem(t, ctx):
    if t["texto"] in sem_comentarios(ctx["codigo"]):
        return True, ""
    return False, t.get("msg", f"Seu código deveria usar `{t['texto']}`.")


def t_codigo_nao_contem(t, ctx):
    if t["texto"] in sem_comentarios(ctx["codigo"]):
        return False, t.get("msg", f"Neste exercício não vale usar `{t['texto']}`.")
    return True, ""


def t_codigo_regex(t, ctx):
    if re.search(t["padrao"], sem_comentarios(ctx["codigo"]), re.M):
        return True, ""
    return False, t.get("msg", "O código não está do jeito pedido.")


def t_funcao(t, ctx):
    nome = t["nome"]
    f = ctx["ns"].get(nome)
    if f is None:
        return False, f"Não encontrei a função `{nome}`. Confira o `def {nome}(...)` (nome exato)."
    if not callable(f):
        return False, f"`{nome}` existe, mas não é uma função."
    problemas = []
    for caso in t["casos"]:
        if isinstance(caso, dict):
            args, kwargs, esperado = caso.get("args", []), caso.get("kwargs", {}), caso["esperado"]
        else:
            args, esperado = caso
            kwargs = {}
        chamada = f"{nome}(" + ", ".join([fmt(a) for a in args] +
                                         [f"{k}={fmt(v)}" for k, v in kwargs.items()]) + ")"
        try:
            real = chamar_silencioso(f, *args, **kwargs)
        except Exception as e:  # noqa: BLE001
            problemas.append(f"`{chamada}` deu erro: {type(e).__name__}: {e}. "
                             + explicar(type(e).__name__, str(e)))
            continue
        ok, obs = compara(real, esperado, t.get("tol_rel", 1e-4), t.get("tol_abs", 1e-9))
        if not ok:
            texto = f"`{chamada}` devolveu {fmt(real)}"
            if t.get("mostrar", True):
                texto += f", mas o esperado é {fmt(esperado)}"
            texto += "."
            if obs:
                texto += " Obs.: " + com_ponto(obs)
            problemas.append(texto)
    if problemas:
        return False, " ".join(problemas[:3]) + (" " + t["msg"] if t.get("msg") else "")
    return True, ""


def t_trocar(t, ctx):
    novo, faltando = trocar_valores(ctx["codigo"], t["valores"])
    if faltando:
        return False, ("Não encontrei a linha " + ", ".join(f"`{n} = ...`" for n in faltando) +
                       " no seu código. Mantenha essas variáveis com esses nomes, cada uma na sua linha.")
    return sub_execucao(novo, t.get("entrada", ctx.get("entrada", "")), t, ctx)


def t_rodar_com(t, ctx):
    return sub_execucao(ctx["codigo"], t.get("entrada", ""), t, ctx)


def sub_execucao(codigo, entrada, t, ctx):
    ns, saida, erro = executar(codigo, entrada)
    if erro:
        return False, f"Deu erro nesta situação ({erro['tipo']}): {erro['explicacao']}"
    sub = {"ns": ns, "saida": saida, "codigo": ctx["codigo"], "entrada": entrada}
    falhas = []
    for st in t["testes"]:
        ok, msg = avaliar_um(st, sub)
        if not ok:
            falhas.append(msg)
    if falhas:
        prefixo = t.get("msg", "")
        texto = (prefixo + " " if prefixo else "") + " ".join(falhas[:2])
        if saida.strip():
            texto += f"\n— Saída nesta situação:\n{saida.strip()[:600]}"
        else:
            texto += "\n— Nesta situação, nada apareceu na tela."
        return False, texto
    return True, ""


TESTES = {
    "variavel": t_variavel,
    "tipo_var": t_tipo_var,
    "saida_contem": t_saida_contem,
    "saida_nao_contem": t_saida_nao_contem,
    "saida_igual": t_saida_igual,
    "saida_regex": t_saida_regex,
    "saida_tem_numero": t_saida_tem_numero,
    "saida_linhas": t_saida_linhas,
    "expr": t_expr,
    "verdadeiro": t_verdadeiro,
    "codigo_contem": t_codigo_contem,
    "codigo_nao_contem": t_codigo_nao_contem,
    "codigo_regex": t_codigo_regex,
    "funcao": t_funcao,
    "trocar": t_trocar,
    "rodar_com": t_rodar_com,
}


def titulo_padrao(t):
    tp = t["tipo"]
    if tp == "variavel":
        return f"Variável `{t['nome']}`"
    if tp == "tipo_var":
        return f"Tipo de `{t['nome']}`"
    if tp in ("saida_contem", "saida_igual", "saida_regex", "saida_tem_numero", "saida_linhas"):
        return "O que aparece na tela"
    if tp == "saida_nao_contem":
        return "O que NÃO deve aparecer"
    if tp == "funcao":
        return f"Função `{t['nome']}`"
    if tp == "trocar":
        return "Teste trocando " + ", ".join(f"{k} = {v!r}" for k, v in t["valores"].items())
    if tp == "rodar_com":
        ent = t.get("entrada", "").strip().replace("\n", " / ")
        return f"Rodando com entrada: {ent}"
    if tp.startswith("codigo"):
        return "Como o código foi escrito"
    return "Conferência"


def avaliar_um(t, ctx):
    f = TESTES.get(t["tipo"])
    if f is None:
        return False, f"(tipo de teste desconhecido: {t['tipo']})"
    try:
        return f(t, ctx)
    except Exception as e:  # noqa: BLE001
        return False, f"Não consegui conferir este item ({type(e).__name__}: {e})."


def principal():
    pedido = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    codigo = pedido.get("codigo", "")
    entrada = pedido.get("entrada", "") or ""
    ns, saida, erro = executar(codigo, entrada)
    res = {"saida": saida, "erro": erro, "testes": []}
    if pedido.get("modo") == "verificar":
        ctx = {"ns": ns, "saida": saida, "codigo": codigo, "entrada": entrada}
        for t in pedido.get("testes", []):
            titulo = t.get("titulo") or titulo_padrao(t)
            if erro:
                res["testes"].append({"ok": False, "titulo": titulo,
                                      "msg": "Não deu para conferir porque o código parou com erro."})
                continue
            ok, msg = avaliar_um(t, ctx)
            res["testes"].append({"ok": ok, "titulo": titulo, "msg": msg.strip()})
        res["ok"] = (erro is None) and all(x["ok"] for x in res["testes"])
    out = sys.__stdout__.buffer
    out.write(("\n" + MARCADOR + json.dumps(res, ensure_ascii=False, default=str)).encode("utf-8"))
    out.flush()


if __name__ == "__main__":
    principal()
