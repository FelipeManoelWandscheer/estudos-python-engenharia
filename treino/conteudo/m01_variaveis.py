MODULO = {
    "id": "m01",
    "semana": 1, "semana_titulo": "Primeiros passos", "ordem": 1,
    "titulo": "Variáveis e tipos",
    "roteiro": "sessão #2 · ter 15/12",
    "resumo": "Guardar números e textos com nome, e saber de que tipo eles são.",
    "lab_inicial": "# Digite aqui os exemplos da teoria\n",
    "teoria": r"""
## A ideia: potes com rótulo

Pense na cozinha. Uma **variável** é um **pote com rótulo**: o rótulo é o nome (`L`) e dentro do pote está o valor (`6.0`).
Quando o código diz `L`, o Python vai até o pote e pega o que está dentro.

```python
L = 6.0     # vão da viga, em metros
q = 15.0    # carga distribuída, em kN/m
```

> ⚠️ O sinal `=` **não é igualdade** da matemática. Ele quer dizer **"guarde no pote"**. Leia `L = 6.0` como **"L recebe 6.0"**.

## Trocar o conteúdo do pote

Se você guardar outra coisa no mesmo pote, o valor antigo **some**:

```python
h = 0.40
h = 0.50     # agora h vale 0.50; o 0.40 foi embora
h = h + 0.10 # pega o que tem no pote (0.50), soma 0.10 e guarda de volta
```

> 🤔 Preveja: depois dessas três linhas, quanto vale `h`?

## Tipos: o que cabe em cada pote

| Tipo | O que é | Exemplo |
|---|---|---|
| `int` | número inteiro | `n_vigas = 4` |
| `float` | número com casas decimais | `fck = 30.0` |
| `str` | texto (sempre entre aspas) | `nome = "Viga V1"` |
| `bool` | verdadeiro ou falso | `fissurada = False` |

Para descobrir o tipo, use `type()`:

```python
fck = 30.0
print(type(fck))    # <class 'float'>
```

## Ver o que tem no pote: print

`print` mostra valores na tela. Separando com vírgula, ele coloca um espaço entre eles:

```python
nome = "Viga V1"
b = 0.20
print(nome, "tem largura", b, "m")   # Viga V1 tem largura 0.2 m
```

> 🤔 Repare: o Python mostrou `0.2`, e não `0.20`. Ele não guarda zeros inúteis. Para controlar as casas decimais, o módulo 3 ensina a f-string.

## Regras dos nomes (rótulos)

- ✅ Pode: `vao_livre`, `fck`, `M_max`, `h2`
- ❌ Não pode: `vão livre` (espaço), `2L` (começar com número), `if` (palavra reservada)
- Evite acentos e use `_` para separar palavras.
- **Maiúscula conta:** `L` e `l` são potes diferentes.

## As duas pegadinhas do engenheiro brasileiro

**1. Decimal é com PONTO.** `L = 5,5` não dá erro, mas vira *dois* números (5 e 5) dentro de uma *tupla*. O certo é `L = 5.5`.

**2. O Python não conhece unidades.** Ele só vê números. Sempre escreva a unidade em um comentário (`# m`, `# kN/m`) e trabalhe com unidades coerentes (kN e m, por exemplo).

> 🍳 Resumo de cozinha: nome do pote à esquerda, conteúdo à direita, ponto no decimal e etiqueta da unidade no comentário.
""",
    "exercicios": [
        {
            "id": "m01_e01", "tipo": "escrever", "nivel": 1,
            "titulo": "Primeiras variáveis",
            "enunciado": r"""
Crie duas variáveis para a seção de uma viga:

- `b` com a largura **0,20 m**
- `h` com a altura **0,50 m**

Lembre: decimal com ponto.
""",
            "codigo_inicial": "# largura e altura da viga, em metros\n",
            "testes": [
                {"tipo": "variavel", "nome": "b", "valor": 0.20},
                {"tipo": "variavel", "nome": "h", "valor": 0.50},
            ],
            "dicas": ["O formato é `nome = valor`, um por linha.", "Vírgula no decimal cria uma tupla. Use `0.20`."],
        },
        {
            "id": "m01_e02", "tipo": "escrever", "nivel": 1,
            "titulo": "Texto e número inteiro",
            "enunciado": r"""
Crie:

- `nome` com o texto **Viga V1**
- `n_vigas` com o número inteiro **4**
""",
            "codigo_inicial": "",
            "testes": [
                {"tipo": "variavel", "nome": "nome", "valor": "Viga V1"},
                {"tipo": "variavel", "nome": "n_vigas", "valor": 4},
                {"tipo": "tipo_var", "nome": "n_vigas", "tipo_py": "int",
                 "msg": "Inteiro é sem ponto: `4`, e não `4.0`."},
            ],
            "dicas": ["Texto vai entre aspas: `\"Viga V1\"`.", "Inteiro é escrito sem ponto decimal."],
        },
        {
            "id": "m01_e03", "tipo": "prever", "nivel": 1,
            "titulo": "O pote recebe de novo",
            "enunciado": "O que aparece na tela quando este código roda?",
            "codigo": "x = 10\nx = x + 5\nprint(x)\n",
            "porque": "Na linha 2, o Python primeiro calcula o lado direito (`x + 5` = 15) e depois guarda o resultado de volta em `x`.",
        },
        {
            "id": "m01_e04", "tipo": "prever", "nivel": 2,
            "titulo": "Cópia ou ligação?",
            "enunciado": "O que aparece na tela?",
            "codigo": "a = 3\nb = a\na = 7\nprint(a, b)\n",
            "porque": "`b = a` copia o **valor** que estava em `a` naquele momento (3). Mudar `a` depois não mexe no pote `b`.",
        },
        {
            "id": "m01_e05", "tipo": "corrigir", "nivel": 1,
            "titulo": "A vírgula traiçoeira",
            "enunciado": r"""
Este código deveria mostrar o dobro do vão (**11.0**), mas mostra algo estranho.
Rode, veja o que sai e corrija.
""",
            "codigo_inicial": "L = 5,5  # vão em metros\nprint(L * 2)\n",
            "testes": [
                {"tipo": "variavel", "nome": "L", "valor": 5.5},
                {"tipo": "saida_contem", "texto": "11.0"},
            ],
            "dicas": ["Rode primeiro e observe: apareceram parênteses e vários números. Isso é uma tupla.",
                      "Em Python, o separador decimal é o ponto."],
        },
        {
            "id": "m01_e06", "tipo": "escrever", "nivel": 2,
            "titulo": "Inteiro ou decimal?",
            "enunciado": r"""
Crie `fck` com o **inteiro 30** e `fck_real` com o **decimal 30.0**.
Depois mostre o tipo de cada um com `print(type(...))`, primeiro o de `fck` e depois o de `fck_real`.
""",
            "codigo_inicial": "",
            "testes": [
                {"tipo": "tipo_var", "nome": "fck", "tipo_py": "int"},
                {"tipo": "tipo_var", "nome": "fck_real", "tipo_py": "float"},
                {"tipo": "saida_contem", "texto": "<class 'int'>"},
                {"tipo": "saida_contem", "texto": "<class 'float'>"},
            ],
            "dicas": ["Coloque `type(fck)` dentro do `print(...)`.", "São dois prints, um em cada linha."],
        },
        {
            "id": "m01_e07", "tipo": "corrigir", "nivel": 1,
            "titulo": "Maiúscula conta",
            "enunciado": "O código deveria mostrar **90.0** (q vezes L), mas dá erro. Rode, leia a explicação do erro e corrija.",
            "codigo_inicial": "Vao = 6.0\nq = 15.0\nprint(vao * q)\n",
            "testes": [{"tipo": "saida_contem", "texto": "90.0"}],
            "dicas": ["Compare letra por letra o nome criado na linha 1 com o nome usado na linha 3."],
        },
        {
            "id": "m01_e08", "tipo": "prever", "nivel": 2,
            "titulo": "Que tipo sai da conta?",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(type(2.0 * 3))\n",
            "porque": "Quando uma conta mistura `float` com `int`, o resultado é `float` (6.0). Basta um decimal para \"contaminar\" a conta.",
        },
        {
            "id": "m01_e09", "tipo": "escrever", "nivel": 1,
            "titulo": "Verdadeiro ou falso",
            "enunciado": r"""
Crie `material` com o texto **concreto** e `fissurada` com o valor lógico **False**.
Depois imprima os dois em uma linha com `print(material, fissurada)`.

Saída esperada:

```
concreto False
```
""",
            "codigo_inicial": "",
            "testes": [
                {"tipo": "variavel", "nome": "material", "valor": "concreto"},
                {"tipo": "variavel", "nome": "fissurada", "valor": False},
                {"tipo": "saida_contem", "texto": "concreto False"},
            ],
            "dicas": ["`False` é escrito com F maiúsculo e **sem** aspas (com aspas vira texto)."],
        },
        {
            "id": "m01_e10", "tipo": "escrever", "nivel": 2,
            "titulo": "Aumentar a altura",
            "enunciado": r"""
Comece com `h = 0.40`. Na linha de baixo, **aumente h em 0,10 usando o próprio h** (sem digitar 0.50 direto).
Por fim, imprima `h`.
""",
            "codigo_inicial": "h = 0.40\n",
            "testes": [
                {"tipo": "variavel", "nome": "h", "valor": 0.5},
                {"tipo": "codigo_regex", "padrao": r"h\s*(=\s*h\s*\+|\+=)",
                 "msg": "Use o próprio h na conta: `h = h + ...`."},
                {"tipo": "saida_contem", "texto": "0.5"},
            ],
            "dicas": ["Igual ao exemplo da teoria: `h = h + 0.10`."],
        },
    ],
    "prova_minutos": 12,
    "prova": [
        {
            "id": "m01_p01", "tipo": "escrever", "nivel": 2,
            "titulo": "Ficha de um pilar",
            "enunciado": r"""
Crie as variáveis `pilar` (texto **P3**), `b` (**0,25** m), `h` (**0,40** m) e `n_andares` (inteiro **3**).
Imprima todas em uma linha, nessa ordem, com `print` e vírgulas. Saída esperada:

```
P3 0.25 0.4 3
```
""",
            "codigo_inicial": "",
            "testes": [
                {"tipo": "variavel", "nome": "pilar", "valor": "P3"},
                {"tipo": "variavel", "nome": "b", "valor": 0.25},
                {"tipo": "variavel", "nome": "h", "valor": 0.40},
                {"tipo": "tipo_var", "nome": "n_andares", "tipo_py": "int"},
                {"tipo": "saida_contem", "texto": "P3 0.25 0.4 3"},
            ],
        },
        {
            "id": "m01_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Três mudanças",
            "enunciado": "O que aparece na tela?",
            "codigo": "L = 4\nL = L * 2\nL = L - 1\nprint(L)\n",
            "porque": "4 → 8 → 7. Cada linha usa o valor que estava no pote naquele momento.",
        },
        {
            "id": "m01_p03", "tipo": "corrigir", "nivel": 2,
            "titulo": "Três erros em três linhas",
            "enunciado": "O código deveria imprimir `Viga V2 6.5`. Tem três erros. Ache e corrija.",
            "codigo_inicial": "nome = Viga V2\nL = 6,5\nprint(Nome, L)\n",
            "testes": [
                {"tipo": "variavel", "nome": "nome", "valor": "Viga V2"},
                {"tipo": "variavel", "nome": "L", "valor": 6.5},
                {"tipo": "saida_contem", "texto": "Viga V2 6.5"},
            ],
        },
    ],
    "missao": {
        "id": "missao_m01",
        "titulo": "Ficha da sua primeira viga",
        "arquivo": "semana01/missao_m01_variaveis",
        "enunciado": r"""
Agora é no **seu projeto**, no VS Code. Escolha uma viga real que você conhece (de uma obra, de um projeto da faculdade ou inventada).

No arquivo, crie:

- `nome`: texto com o nome da viga (ex.: `"V5 - garagem"`)
- `b`, `h` e `L`: largura, altura e vão **em metros** (números maiores que zero)
- `material`: texto (ex.: `"concreto"`)

E imprima uma linha de resumo que mostre o nome da viga.
Coloque comentários com as unidades. Esse arquivo vai para o seu GitHub!
""",
        "testes": [
            {"tipo": "tipo_var", "nome": "nome", "tipo_py": "str"},
            {"tipo": "tipo_var", "nome": "material", "tipo_py": "str"},
            {"tipo": "verdadeiro", "expr": "all(isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 for v in (b, h, L))",
             "titulo": "`b`, `h` e `L` são números positivos",
             "msg": "`b`, `h` e `L` precisam existir, ser números (sem aspas, com ponto no decimal) e maiores que zero."},
            {"tipo": "verdadeiro", "expr": "nome in __saida__", "titulo": "O resumo mostra o nome da viga",
             "msg": "Faça um `print` que mostre o conteúdo de `nome`."},
            {"tipo": "verdadeiro", "expr": "'#' in __codigo__", "titulo": "Tem comentários",
             "msg": "Coloque pelo menos um comentário com `#` indicando as unidades."},
        ],
        "dicas": ["Num caderno (.ipynb), pode usar uma célula só para tudo.",
                  "Número não leva aspas: `L = 6.0`. Com aspas (`\"6.0\"`) vira texto."],
    },
}
