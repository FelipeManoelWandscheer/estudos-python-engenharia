MODULO = {
    "id": "m09",
    "semana": 2, "semana_titulo": "Decisões, repetições e funções", "ordem": 4,
    "titulo": "Funções com def",
    "roteiro": "sessões #10 a #12 · 26 a 29/12",
    "resumo": "Transformar fórmulas em ferramentas reaproveitáveis. A base do seu programa de MEF.",
    "teoria": r"""
## Uma fórmula com nome

> ⚙️ Uma **função** é uma **máquina**: você coloca os ingredientes (parâmetros), ela faz o trabalho e **devolve** o resultado (`return`).

```python
def inercia(b, h):
    return b * h**3 / 12

I1 = inercia(0.20, 0.50)    # 0.002083...
I2 = inercia(0.15, 0.40)    # 0.0008
```

- `def` cria a função; depois vêm o nome, os parâmetros entre parênteses e **dois-pontos**.
- O corpo tem **recuo de 4 espaços**.
- `return` devolve o resultado para quem chamou.
- Criar a função **não roda nada**: ela só roda quando é **chamada** (`inercia(0.20, 0.50)`).

## return ou print? (a dúvida nº 1)

```python
def reacao_errada(q, L):
    print(q * L / 2)       # só MOSTRA na tela

def reacao_certa(q, L):
    return q * L / 2       # DEVOLVE o valor

R = reacao_errada(15, 6)   # mostra 45.0, mas R fica None (vazio!)
R = reacao_certa(15, 6)    # R = 45.0, dá para usar em outras contas
```

> 🍳 `print` é **mostrar o prato** pela janela. `return` é **entregar o prato** na mão de quem pediu.

## Funções usando funções

```python
def flecha_max(q, L, E, I):
    return 5*q*L**4 / (384*E*I)

f = flecha_max(15, 6, 25e6, inercia(0.20, 0.50))
```

## Valor padrão

Parâmetro com `=` no `def` tem valor padrão (pode omitir na chamada):

```python
def peso_proprio(b, h, gama=25):     # gama padrão: concreto, 25 kN/m3
    return gama * b * h

peso_proprio(0.2, 0.5)          # 2.5  (usou gama = 25)
peso_proprio(0.2, 0.5, 24)      # 2.4
```

## Devolver mais de um valor

```python
def reacoes(P, a, L):
    Ra = P * (L - a) / L
    Rb = P * a / L
    return Ra, Rb

Ra, Rb = reacoes(20, 2, 6)
```

## Por que isso importa para você

Na semana 6, o seu programa de elementos finitos vai ser um conjunto de funções: `k_barra(...)`, `montar_K(...)`, `resolver(...)`.
Cada uma pequena, testada sozinha. É assim que todo software de engenharia é feito.
""",
    "exercicios": [
        {
            "id": "m09_e01", "tipo": "escrever", "nivel": 1,
            "titulo": "Função área",
            "enunciado": "Crie a função `area(b, h)` que **devolve** `b·h`.",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "area", "casos": [[[0.2, 0.5], 0.1], [[0.15, 0.4], 0.06], [[1, 1], 1]]}],
            "dicas": ["`def area(b, h):` e, na linha de baixo com recuo, `return ...`."],
        },
        {
            "id": "m09_e02", "tipo": "escrever", "nivel": 1,
            "titulo": "Função inércia",
            "enunciado": "Crie `inercia(b, h)` que devolve `b·h³/12`.",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "inercia", "casos": [[[0.2, 0.5], 0.2 * 0.5**3 / 12], [[0.15, 0.4], 0.0008]]}],
        },
        {
            "id": "m09_e03", "tipo": "escrever", "nivel": 1,
            "titulo": "Função momento máximo",
            "enunciado": "Crie `momento_max(q, L)` que devolve `q·L²/8`.",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "momento_max", "casos": [[[15, 6], 67.5], [[10, 4], 20]]}],
        },
        {
            "id": "m09_e04", "tipo": "prever", "nivel": 1,
            "titulo": "Chamando duas vezes",
            "enunciado": "O que aparece na tela?",
            "codigo": "def dobro(x):\n    return 2 * x\n\nprint(dobro(3) + dobro(4))\n",
            "porque": "dobro(3) devolve 6 e dobro(4) devolve 8. 6 + 8 = 14.",
        },
        {
            "id": "m09_e05", "tipo": "corrigir", "nivel": 2,
            "titulo": "A função que não devolve",
            "enunciado": "O programa mostra `R = None`. A função deveria **devolver** a reação para ser usada. Corrija a função.",
            "codigo_inicial": "def reacao(q, L):\n    print(q * L / 2)\n\nR = reacao(15, 6)\nprint(\"R =\", R)\n",
            "testes": [{"tipo": "funcao", "nome": "reacao", "casos": [[[15, 6], 45], [[10, 4], 20]]},
                       {"tipo": "saida_contem", "texto": "R = 45.0"}],
            "dicas": ["Troque o que **mostra** pelo que **devolve**."],
        },
        {
            "id": "m09_e06", "tipo": "escrever", "nivel": 2,
            "titulo": "Função flecha",
            "enunciado": "Crie `flecha_max(q, L, E, I)` que devolve `5·q·L⁴/(384·E·I)`.",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "flecha_max", "casos": [
                [[15, 6, 25e6, 0.2 * 0.5**3 / 12], 5 * 15 * 6**4 / (384 * 25e6 * 0.2 * 0.5**3 / 12)],
                [[10, 4, 25e6, 0.0008], 5 * 10 * 4**4 / (384 * 25e6 * 0.0008)]]}],
            "dicas": ["Parênteses no denominador."],
        },
        {
            "id": "m09_e07", "tipo": "escrever", "nivel": 2,
            "titulo": "Função que verifica",
            "enunciado": "Crie `atende_flecha(f, L)` que devolve `True` se `f <= L/250` e `False` caso contrário.",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "atende_flecha", "casos": [[[0.02, 6], True], [[0.03, 6], False], [[0.024, 6], True]]}],
            "dicas": ["Dá para fazer com if/else, ou direto: `return f <= L/250`."],
        },
        {
            "id": "m09_e08", "tipo": "escrever", "nivel": 2,
            "titulo": "Valor padrão",
            "enunciado": "Crie `peso_proprio(b, h, gama=25)` que devolve `gama·b·h` (kN/m).",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "peso_proprio", "casos": [
                [[0.2, 0.5], 2.5], [[0.2, 0.5, 24], 2.4], {"args": [0.2, 0.5], "kwargs": {"gama": 18}, "esperado": 1.8}]}],
        },
        {
            "id": "m09_e09", "tipo": "escrever", "nivel": 3,
            "titulo": "Tensão em MPa",
            "enunciado": "Crie `tensao_MPa(M, b, h)` que calcula `W = b·h²/6` e devolve `M/W` em **MPa** (M em kN·m, b e h em m).",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "tensao_MPa", "casos": [[[67.5, 0.2, 0.5], 8.1], [[20, 0.15, 0.4], 5.0]]}],
            "dicas": ["Pode ter várias linhas dentro da função antes do return.", "kN/m² ÷ 1000 = MPa."],
        },
        {
            "id": "m09_e10", "tipo": "escrever", "nivel": 3,
            "titulo": "altura_minima (roteiro, sessão #11)",
            "enunciado": r"""
Crie `altura_minima(q, L, b, E, h0=0.20, passo=0.05)` que começa em `h0` e aumenta `passo` até atender `flecha ≤ L/250`,
e **devolve** a altura. Crie também (no mesmo código) `inercia` e `flecha_max` e use-as dentro dela.
""",
            "codigo_inicial": "def inercia(b, h):\n    return b * h**3 / 12\n\n",
            "testes": [{"tipo": "funcao", "nome": "altura_minima", "tol_rel": 1e-3, "casos": [
                [[15, 8, 0.2, 25e6], 0.40], [[15, 6, 0.2, 25e6], 0.30], [[15, 10, 0.2, 25e6], 0.50],
                {"args": [15, 8, 0.2, 25e6], "kwargs": {"h0": 0.30, "passo": 0.10}, "esperado": 0.40}]}],
            "dicas": ["Dentro da função: `h = h0`, um while, e `return h` no final (fora do while).",
                      "Condição: `while flecha_max(q, L, E, inercia(b, h)) > L/250:`"],
        },
    ],
    "prova_minutos": 15,
    "prova": [
        {
            "id": "m09_p01", "tipo": "escrever", "nivel": 3,
            "titulo": "Reações da carga concentrada",
            "enunciado": "Crie `reacoes(P, a, L)` que devolve **dois valores**: `Ra = P·(L−a)/L` e `Rb = P·a/L`.",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "reacoes", "casos": [[[20, 2, 6], [20 * 4 / 6, 20 * 2 / 6]], [[10, 5, 10], [5, 5]]]}],
        },
        {
            "id": "m09_p02", "tipo": "escrever", "nivel": 2,
            "titulo": "Classificar o concreto",
            "enunciado": "Crie `classe(fck)` que **devolve** o texto `\"Não estrutural\"` (fck < 20), `\"Grupo I\"` (20 a 50) ou `\"Grupo II\"` (acima de 50).",
            "codigo_inicial": "",
            "testes": [{"tipo": "funcao", "nome": "classe", "casos": [[[15], "Não estrutural"], [[30], "Grupo I"], [[50], "Grupo I"], [[60], "Grupo II"]]}],
        },
        {
            "id": "m09_p03", "tipo": "prever", "nivel": 2,
            "titulo": "print dentro da função",
            "enunciado": "O que aparece na tela?",
            "codigo": "def f(x):\n    print(x + 1)\n\ny = f(2)\nprint(y)\n",
            "porque": "A função **mostra** 3, mas não tem return, então devolve None. Por isso y é None.",
        },
    ],
    "missao": {
        "id": "missao_m09",
        "titulo": "Projeto da semana 2: sua biblioteca de cálculos (.py)",
        "arquivo": "semana02/calculos_viga",
        "enunciado": r"""
Seu primeiro **arquivo .py** de verdade (é assim que o seu programa de MEF vai ser organizado na semana 6).

Crie `semana02/calculos_viga.py` (desta vez **.py**, não caderno) com as funções:

- `inercia(b, h)`
- `momento_max(q, L)`
- `flecha_max(q, L, E, I)`
- `tensao_MPa(M, b, h)`
- `altura_minima(q, L, b, E, h0=0.20, passo=0.05)`: altura que atende **flecha ≤ L/250 e σ ≤ 12 MPa**

No final do arquivo, use as funções para imprimir a altura mínima para q = 15 kN/m e vãos de 3 a 10 m.

> 💡 Para rodar um .py no VS Code: abra o arquivo e clique no ▷ (Run Python File) no canto superior direito. A saída aparece no terminal, embaixo.
""",
        "testes": [
            {"tipo": "funcao", "nome": "inercia", "casos": [[[0.2, 0.5], 0.2 * 0.5**3 / 12]]},
            {"tipo": "funcao", "nome": "momento_max", "casos": [[[15, 6], 67.5]]},
            {"tipo": "funcao", "nome": "flecha_max", "casos": [[[10, 4, 25e6, 0.0008], 5 * 10 * 4**4 / (384 * 25e6 * 0.0008)]]},
            {"tipo": "funcao", "nome": "tensao_MPa", "casos": [[[67.5, 0.2, 0.5], 8.1]]},
            {"tipo": "funcao", "nome": "altura_minima", "tol_rel": 1e-3, "casos": [
                [[15, 6, 0.2, 25e6], 0.45], [[10, 4, 0.2, 25e6], 0.25], [[7, 10, 0.2, 25e6], 0.50]]},
            {"tipo": "saida_linhas", "min": 8, "titulo": "Tabela de 3 a 10 m impressa"},
        ],
        "dicas": ["`altura_minima` chama `flecha_max`, `inercia`, `momento_max` e `tensao_MPa` dentro do while.",
                  "A condição do while: `flecha > L/250 or sigma > 12`."],
    },
}
