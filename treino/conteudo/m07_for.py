MODULO = {
    "id": "m07",
    "semana": 2, "semana_titulo": "Decisões, repetições e funções", "ordem": 2,
    "titulo": "Repetir com for",
    "roteiro": "sessão #8 · ter 22/12",
    "resumo": "Calcular a mesma coisa para vários vãos, cargas ou classes de concreto.",
    "teoria": r"""
## A esteira de produção

> 🏭 O `for` é uma **esteira**: cada item passa, e a mesma máquina trabalha em cada um.

```python
for L in [3, 4.5, 6]:
    M = 15 * L**2 / 8
    print(L, M)
```

Em cada volta, `L` recebe o próximo valor da lista e o bloco com recuo roda de novo. Mesmas regras do `if`: **dois-pontos** e **4 espaços**.

## range: uma esteira de números inteiros

| Escrito | Gera |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(3, 11)` | 3, 4, ..., 10 |
| `range(20, 55, 5)` | 20, 25, ..., 50 |

> ⚠️ O último número **não entra**. `range(3, 11)` para no 10. É como uma régua: o 11 é onde a esteira termina.

## Tabela de vãos (roteiro, sessão #8)

```python
q = 15.0
for L in range(3, 11):
    M = q * L**2 / 8
    print(f"L = {L} m: M = {M:.2f} kN.m")
```

## O acumulador: somar dentro do laço

Para somar várias coisas, comece com um pote **vazio (zero)** antes do laço e vá colocando:

```python
total = 0                       # pote vazio ANTES do laço
for carga in [12.5, 8.0, 20.0]:
    total = total + carga       # ou: total += carga
print(total)                    # 40.5 (fora do laço, sem recuo)
```

## O contador

Mesma ideia, mas somando 1 cada vez que algo acontece:

```python
contador = 0
for L in range(3, 11):
    if 15 * L**2 / 8 > 100:
        contador += 1
```

> 🤔 Preste atenção ao recuo: o que está **dentro** do `for` repete; o que está **fora** roda uma vez só, depois.
""",
    "exercicios": [
        {
            "id": "m07_e01", "tipo": "prever", "nivel": 1,
            "titulo": "range(3)",
            "enunciado": "O que aparece na tela?",
            "codigo": "for i in range(3):\n    print(i)\n",
            "porque": "`range(3)` começa em 0 e para antes do 3: 0, 1, 2.",
        },
        {
            "id": "m07_e02", "tipo": "prever", "nivel": 2,
            "titulo": "Passo de 3",
            "enunciado": "O que aparece na tela?",
            "codigo": "for L in range(2, 9, 3):\n    print(L)\n",
            "porque": "Começa em 2 e soma 3: 2, 5, 8. O próximo seria 11, que passa do 9.",
        },
        {
            "id": "m07_e03", "tipo": "escrever", "nivel": 2,
            "titulo": "Tabela de momentos",
            "enunciado": r"""
Para `q = 15` e vãos de **3 a 10 m** (inteiros), imprima uma linha por vão, exatamente neste formato:

```
L = 3 m: M = 16.88 kN.m
...
L = 10 m: M = 187.50 kN.m
```
""",
            "codigo_inicial": "q = 15.0  # kN/m\n",
            "testes": [{"tipo": "saida_contem", "texto": "L = 3 m: M = 16.88 kN.m"},
                       {"tipo": "saida_contem", "texto": "L = 7 m: M = 91.88 kN.m"},
                       {"tipo": "saida_contem", "texto": "L = 10 m: M = 187.50 kN.m"},
                       {"tipo": "saida_linhas", "n": 8},
                       {"tipo": "codigo_contem", "texto": "for", "msg": "Use um `for`, não 8 prints."}],
            "dicas": ["`range(3, 11)`: o 11 não entra.", "O print fica dentro do for (com recuo)."],
        },
        {
            "id": "m07_e04", "tipo": "escrever", "nivel": 2,
            "titulo": "Somar as cargas",
            "enunciado": "Some as cargas da lista usando um `for` e um acumulador. Guarde em `total`. (Não vale usar `sum`.)",
            "codigo_inicial": "cargas = [12.5, 8.0, 20.0, 5.5]  # kN\n",
            "testes": [{"tipo": "variavel", "nome": "total", "valor": 46.0},
                       {"tipo": "codigo_contem", "texto": "for"},
                       {"tipo": "codigo_nao_contem", "texto": "sum(", "msg": "Aqui o objetivo é treinar o acumulador. Sem `sum`."},
                       {"tipo": "trocar", "valores": {"cargas": [1.0, 2.0, 3.0]}, "testes": [{"tipo": "variavel", "nome": "total", "valor": 6.0}]}],
            "dicas": ["`total = 0` antes do laço.", "Dentro: `total = total + carga`."],
        },
        {
            "id": "m07_e05", "tipo": "corrigir", "nivel": 1,
            "titulo": "Laço sem recuo",
            "enunciado": "Deveria somar 1 + 2 + 3 + 4 + 5 e imprimir `15`. Corrija.",
            "codigo_inicial": "total = 0\nfor i in range(1, 6):\ntotal = total + i\nprint(total)\n",
            "testes": [{"tipo": "saida_igual", "texto": "15"}],
            "dicas": ["Qual linha deveria estar dentro do for?"],
        },
        {
            "id": "m07_e06", "tipo": "corrigir", "nivel": 2,
            "titulo": "Faltou um",
            "enunciado": "Deveria somar de 1 até 10 (resultado `55`), mas dá 45. Corrija.",
            "codigo_inicial": "soma = 0\nfor n in range(1, 10):\n    soma = soma + n\nprint(soma)\n",
            "testes": [{"tipo": "saida_igual", "texto": "55"}],
            "dicas": ["O último número do range não entra."],
        },
        {
            "id": "m07_e07", "tipo": "escrever", "nivel": 3,
            "titulo": "Tabela de verificação da flecha",
            "enunciado": r"""
Para os vãos de **3 a 10 m**, com `q = 25` kN/m e seção 20 x 50 (`E = 25e6`), imprima **uma linha por vão**
com o vão, a flecha em mm e o status `OK` ou `NÃO OK` (flecha ≤ L/250).

Exemplo de linha: `L = 9 m | flecha = 45.6 mm | NÃO OK`
""",
            "codigo_inicial": "q = 25.0   # kN/m\nb = 0.20   # m\nh = 0.50   # m\nE = 25e6   # kN/m2\n",
            "testes": [{"tipo": "saida_linhas", "n": 8},
                       {"tipo": "verdadeiro", "expr": "__saida__.count('NÃO OK') == 2", "titulo": "Quantidade de vãos que não passam",
                        "msg": "Com q = 25, exatamente 2 vãos não passam. Confira a fórmula e o limite L/250."},
                       {"tipo": "saida_tem_numero", "valor": 5 * 25 * 9**4 / (384 * 25e6 * 0.2 * 0.5**3 / 12) * 1000, "tol_rel": 0.01,
                        "titulo": "Flecha do vão de 9 m (em mm)"}],
            "dicas": ["I pode ser calculado uma vez, antes do laço.", "Dentro do laço: flecha, limite, if/else e print."],
        },
        {
            "id": "m07_e08", "tipo": "escrever", "nivel": 2,
            "titulo": "Contar vãos com momento alto",
            "enunciado": "Para vãos de 3 a 10 m (inteiros) e a carga `q` dada, conte quantos têm `M = q·L²/8` **maior que 100** kN·m. Guarde em `contador`.",
            "codigo_inicial": "q = 15.0  # kN/m\n",
            "testes": [{"tipo": "variavel", "nome": "contador", "valor": 3},
                       {"tipo": "trocar", "valores": {"q": 30.0}, "testes": [{"tipo": "variavel", "nome": "contador", "valor": 5}]}],
            "dicas": ["`contador = 0` antes; `contador += 1` dentro de um `if` dentro do `for`."],
        },
        {
            "id": "m07_e09", "tipo": "escrever", "nivel": 2,
            "titulo": "Módulo de elasticidade por classe",
            "enunciado": r"""
Para as classes de C20 a C50 (de 5 em 5), imprima `Eci = 5600·√fck` sem casas decimais:

```
C20: Eci = 25044 MPa
...
C50: Eci = 39598 MPa
```
""",
            "codigo_inicial": "",
            "testes": [{"tipo": "saida_contem", "texto": "C20: Eci = 25044 MPa"},
                       {"tipo": "saida_contem", "texto": "C35: Eci = 33130 MPa"},
                       {"tipo": "saida_contem", "texto": "C50: Eci = 39598 MPa"},
                       {"tipo": "saida_linhas", "n": 7}],
            "dicas": ["`range(20, 55, 5)`.", "Na f-string: `C{fck}`."],
        },
        {
            "id": "m07_e10", "tipo": "escrever", "nivel": 3,
            "titulo": "Carga acumulada no pilar",
            "enunciado": r"""
Cada andar descarrega `450` kN no pilar. Para `n_andares` andares, mostre a carga acumulada de cima para baixo:

```
Andar 1: 450 kN
Andar 2: 900 kN
...
```

e guarde o total final em `carga`.
""",
            "codigo_inicial": "n_andares = 8\ncarga_andar = 450  # kN\n",
            "testes": [{"tipo": "variavel", "nome": "carga", "valor": 3600},
                       {"tipo": "saida_contem", "texto": "Andar 2: 900 kN"},
                       {"tipo": "trocar", "valores": {"n_andares": 5}, "testes": [
                           {"tipo": "variavel", "nome": "carga", "valor": 2250}, {"tipo": "saida_linhas", "n": 5}]}],
            "dicas": ["`range(1, n_andares + 1)` vai de 1 até n_andares.", "Acumulador: `carga = 0` antes do laço."],
        },
    ],
    "prova_minutos": 15,
    "prova": [
        {
            "id": "m07_p01", "tipo": "escrever", "nivel": 2,
            "titulo": "Tabela de reações",
            "enunciado": "Para `q = 10` e vãos de **4 a 8 m**, imprima exatamente uma linha por vão: `L = 4 m: R = 20.0 kN`",
            "codigo_inicial": "q = 10.0\n",
            "testes": [{"tipo": "saida_contem", "texto": "L = 4 m: R = 20.0 kN"},
                       {"tipo": "saida_contem", "texto": "L = 8 m: R = 40.0 kN"},
                       {"tipo": "saida_linhas", "n": 5}],
        },
        {
            "id": "m07_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Acumulador",
            "enunciado": "O que aparece na tela?",
            "codigo": "s = 0\nfor k in range(1, 4):\n    s = s + k * 2\nprint(s)\n",
            "porque": "k = 1, 2, 3 → soma 2 + 4 + 6 = 12. O print está fora do laço, então aparece uma vez só.",
        },
        {
            "id": "m07_p03", "tipo": "escrever", "nivel": 3,
            "titulo": "Maior vão que passa",
            "enunciado": "Com `q = 15` kN/m, seção 20 x 30 cm e `E = 25e6`, percorra os vãos de 3 a 10 m e guarde em `L_max` o **maior** vão que ainda atende `flecha ≤ L/250`.",
            "codigo_inicial": "q = 15.0\nb = 0.20\nh = 0.30\nE = 25e6\n",
            "testes": [{"tipo": "variavel", "nome": "L_max", "valor": 6}],
        },
    ],
    "missao": {
        "id": "missao_m07",
        "titulo": "Tabela de pré-dimensionamento",
        "arquivo": "semana02/missao_m07_tabela",
        "enunciado": r"""
Para uma viga 20 x 50 cm, `q = 15` kN/m, `E = 25e6` kN/m² e `σ_adm = 10` MPa, faça uma tabela com **uma linha por vão, de 3 a 10 m**, mostrando:

vão, momento (kN·m), flecha (mm), tensão (MPa) e o status: `OK` se passar na flecha **e** na tensão, senão `NÃO OK`.

Deixe as colunas alinhadas usando largura na f-string (ex.: `{M:7.1f}`). Uma tabela bonita é metade do memorial!
""",
        "testes": [
            {"tipo": "saida_tem_numero", "valor": 187.5, "titulo": "Momento do vão de 10 m aparece"},
            {"tipo": "saida_tem_numero", "valor": 22.5, "titulo": "Tensão do vão de 10 m (MPa) aparece"},
            {"tipo": "verdadeiro", "expr": "__saida__.count('NÃO OK') == 4", "titulo": "4 vãos reprovados (7 a 10 m)",
             "msg": "Com σ_adm = 10 MPa, os vãos de 7 a 10 m reprovam pela tensão. Confira W = b·h²/6 e a conversão para MPa."},
            {"tipo": "verdadeiro", "expr": "__saida__.count('OK') == 8", "titulo": "Status em todas as 8 linhas",
             "msg": "Cada vão precisa mostrar `OK` ou `NÃO OK`."},
        ],
    },
}
