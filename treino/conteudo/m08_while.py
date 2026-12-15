MODULO = {
    "id": "m08",
    "semana": 2, "semana_titulo": "Decisões, repetições e funções", "ordem": 3,
    "titulo": "Repetir com while",
    "roteiro": "sessão #9 · qua 23/12",
    "resumo": "Repetir até achar a resposta: a altura mínima que passa na verificação.",
    "teoria": r"""
## Enquanto a panela não ferve...

> 🍲 O `while` é **"enquanto"**: *enquanto a água não ferver, espere mais um minuto*. Não se sabe de antemão quantas voltas serão.

```python
h = 0.30
while h < 0.60:
    print(f"Testando h = {h:.2f} m")
    h = h + 0.05
print("Fim")
```

A cada volta, o Python **testa a condição**. Se for verdadeira, roda o bloco. Se for falsa, sai do laço e segue.

## for ou while?

| Use | Quando |
|---|---|
| `for` | você sabe **quais** itens vai percorrer (vãos de 3 a 10) |
| `while` | você repete **até** algo acontecer (até a flecha passar) |

## O perigo: o laço infinito

Se nada dentro do laço muda a condição, ele **nunca para**:

```python
h = 0.30
while h < 0.60:
    print("Testando...")    # esqueci de aumentar h!
```

Aqui no treino, o código é interrompido depois de alguns segundos. No VS Code, clique no **quadrado ⏹** ao lado da célula.

> 🤔 Regra de ouro: no `while`, sempre pergunte: **"o que muda a cada volta?"**

## Achar a altura mínima (roteiro, sessão #9)

```python
q, L, b, E = 15.0, 8.0, 0.20, 25e6
h = 0.30
flecha = 5*q*L**4 / (384*E*b*h**3/12)
while flecha > L/250:              # enquanto NÃO passa...
    h = h + 0.05                   # ...aumenta 5 cm
    flecha = 5*q*L**4 / (384*E*b*h**3/12)
print(f"Altura mínima: {h*100:.0f} cm")
```

## break: sair no meio

Outro jeito: um laço "para sempre" (`while True`) que você interrompe com `break` quando achar a resposta:

```python
L = 3
while True:
    if 15 * L**2 / 8 > 100:
        break          # achou: sai do laço
    L = L + 1
print(L)
```
""",
    "exercicios": [
        {
            "id": "m08_e01", "tipo": "prever", "nivel": 2,
            "titulo": "Multiplicando por 3",
            "enunciado": "O que aparece na tela?",
            "codigo": "n = 1\nwhile n < 20:\n    n = n * 3\nprint(n)\n",
            "porque": "1 → 3 → 9 → 27. Quando n vale 27, a condição `27 < 20` é falsa e o laço termina.",
        },
        {
            "id": "m08_e02", "tipo": "escrever", "nivel": 1,
            "titulo": "Cura da laje",
            "enunciado": r"""
Use um `while` para imprimir os 7 dias de cura úmida:

```
Dia 1: molhar a laje
...
Dia 7: molhar a laje
```
""",
            "codigo_inicial": "dia = 1\n",
            "testes": [{"tipo": "saida_contem", "texto": "Dia 1: molhar a laje"},
                       {"tipo": "saida_contem", "texto": "Dia 7: molhar a laje"},
                       {"tipo": "saida_nao_contem", "texto": "Dia 8"},
                       {"tipo": "saida_linhas", "n": 7},
                       {"tipo": "codigo_contem", "texto": "while"}],
            "dicas": ["Condição: `dia <= 7`.", "Não esqueça de aumentar o dia dentro do laço."],
        },
        {
            "id": "m08_e03", "tipo": "corrigir", "nivel": 1,
            "titulo": "O laço que não para",
            "enunciado": "Este código trava (laço infinito). Faça ele testar as alturas de 0.30 a 0.55, de 5 em 5 cm, e depois imprimir `Fim`.",
            "codigo_inicial": "h = 0.30\nwhile h < 0.60:\n    print(f\"Testando h = {h:.2f} m\")\nprint(\"Fim\")\n",
            "testes": [{"tipo": "saida_contem", "texto": "Testando h = 0.30 m"},
                       {"tipo": "saida_contem", "texto": "Testando h = 0.55 m"},
                       {"tipo": "saida_contem", "texto": "Fim"},
                       {"tipo": "verdadeiro", "expr": "6 <= __saida__.count('Testando') <= 7", "titulo": "Quantidade de alturas testadas",
                        "msg": "Deveriam aparecer as alturas 0.30, 0.35, ..., 0.55."}],
            "dicas": ["O que muda a cada volta? Nada! Aumente h dentro do laço."],
        },
        {
            "id": "m08_e04", "tipo": "escrever", "nivel": 3,
            "titulo": "Altura mínima pela flecha",
            "enunciado": r"""
Começando em `h = 0.30` e subindo de **5 em 5 cm**, encontre a menor altura que atende `flecha ≤ L/250`.
Ao final, a variável `h` deve ter essa altura.
""",
            "codigo_inicial": "q = 15.0   # kN/m\nL = 8.0    # m\nb = 0.20   # m\nE = 25e6   # kN/m2\nh = 0.30   # m (altura inicial)\n",
            "testes": [{"tipo": "variavel", "nome": "h", "valor": 0.40, "tol_rel": 1e-3},
                       {"tipo": "trocar", "valores": {"L": 10.0}, "testes": [{"tipo": "variavel", "nome": "h", "valor": 0.50, "tol_rel": 1e-3}]},
                       {"tipo": "trocar", "valores": {"L": 5.0}, "testes": [{"tipo": "variavel", "nome": "h", "valor": 0.30, "tol_rel": 1e-3}],
                        "msg": "Se a altura inicial já passa, o laço não deve aumentar nada."},
                       {"tipo": "codigo_contem", "texto": "while"}],
            "dicas": ["A condição do while é \"enquanto NÃO passa\": `flecha > L/250`.",
                      "Recalcule a flecha dentro do laço depois de aumentar h."],
        },
        {
            "id": "m08_e05", "tipo": "escrever", "nivel": 2,
            "titulo": "Quando a fissura passa do limite?",
            "enunciado": r"""
Uma fissura de `w = 0.1` mm cresce `taxa = 20%` ao ano (multiplica por 1.2).
Conte em quantos anos ela **passa de 0.3 mm**. Guarde em `anos`.
""",
            "codigo_inicial": "w = 0.1       # mm\ntaxa = 0.20   # 20% ao ano\nanos = 0\n",
            "testes": [{"tipo": "variavel", "nome": "anos", "valor": 7},
                       {"tipo": "trocar", "valores": {"taxa": 0.5}, "testes": [{"tipo": "variavel", "nome": "anos", "valor": 3}]}],
            "dicas": ["Enquanto `w <= 0.3`: cresce a fissura e soma 1 ano.", "Crescer 20% = `w = w * (1 + taxa)`."],
        },
        {
            "id": "m08_e06", "tipo": "prever", "nivel": 2,
            "titulo": "Passou do zero",
            "enunciado": "O que aparece na tela?",
            "codigo": "x = 10\nwhile x > 0:\n    x = x - 4\nprint(x)\n",
            "porque": "10 → 6 → 2 → -2. Com -2 a condição `x > 0` é falsa e o laço para.",
        },
        {
            "id": "m08_e07", "tipo": "escrever", "nivel": 2,
            "titulo": "Primeiro vão acima de 100 kN·m",
            "enunciado": "Comece em `L = 3` e vá somando 1 até achar o **primeiro** vão inteiro em que `M = q·L²/8` passa de 100 kN·m. Ao final, `L` deve ser esse vão.",
            "codigo_inicial": "q = 15.0  # kN/m\nL = 3\n",
            "testes": [{"tipo": "variavel", "nome": "L", "valor": 8},
                       {"tipo": "trocar", "valores": {"q": 30.0}, "testes": [{"tipo": "variavel", "nome": "L", "valor": 6}]},
                       {"tipo": "codigo_contem", "texto": "while"}],
            "dicas": ["Pode usar `while q*L**2/8 <= 100:` ou `while True` com `break`."],
        },
        {
            "id": "m08_e08", "tipo": "corrigir", "nivel": 1,
            "titulo": "Faltou o último andar",
            "enunciado": "Deveria imprimir os andares de 1 até 5, mas para no 4. Corrija.",
            "codigo_inicial": "andar = 1\nwhile andar < 5:\n    print(\"Andar\", andar)\n    andar = andar + 1\n",
            "testes": [{"tipo": "saida_contem", "texto": "Andar 5"}, {"tipo": "saida_nao_contem", "texto": "Andar 6"},
                       {"tipo": "saida_linhas", "n": 5}],
        },
    ],
    "prova_minutos": 15,
    "prova": [
        {
            "id": "m08_p01", "tipo": "escrever", "nivel": 3,
            "titulo": "Altura mínima, outra viga",
            "enunciado": "Com `q = 20` kN/m, `L = 6` m, `b = 0.20` m e `E = 25e6`, comece em `h = 0.20` e suba de 5 em 5 cm até atender `flecha ≤ L/250`. A variável `h` deve terminar com a altura mínima.",
            "codigo_inicial": "q = 20.0\nL = 6.0\nb = 0.20\nE = 25e6\nh = 0.20\n",
            "testes": [{"tipo": "variavel", "nome": "h", "valor": 0.35, "tol_rel": 1e-3}],
        },
        {
            "id": "m08_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Somando com while",
            "enunciado": "O que aparece na tela?",
            "codigo": "i = 0\ntotal = 0\nwhile i < 4:\n    total += i\n    i += 1\nprint(total)\n",
            "porque": "Soma 0 + 1 + 2 + 3 = 6. Quando i chega a 4, o laço para.",
        },
    ],
    "missao": {
        "id": "missao_m08",
        "titulo": "Pré-dimensionamento automático",
        "arquivo": "semana02/missao_m08_altura",
        "entrada": "15\n6\n",
        "enunciado": r"""
Crie um programa que pergunta `q` (kN/m) e `L` (m), nessa ordem, e encontra a **altura mínima** da viga com `b = 0.20` m e `E = 25e6` kN/m²,
começando em `h = 0.20` e subindo de **5 em 5 cm**, que atenda **as duas** condições:

- flecha ≤ L/250
- tensão σ = M/W ≤ **12 MPa**

Imprima a altura encontrada **em centímetros** (ex.: `Altura mínima: 45 cm`).
""",
        "testes": [
            {"tipo": "rodar_com", "entrada": "15\n6\n", "titulo": "q = 15, L = 6 (deve dar 45 cm)",
             "testes": [{"tipo": "saida_tem_numero", "valor": 45, "tol_rel": 0.001}]},
            {"tipo": "rodar_com", "entrada": "10\n4\n", "titulo": "q = 10, L = 4 (deve dar 25 cm)",
             "testes": [{"tipo": "saida_tem_numero", "valor": 25, "tol_rel": 0.001}]},
            {"tipo": "rodar_com", "entrada": "7\n10\n", "titulo": "q = 7, L = 10 (deve dar 50 cm)",
             "testes": [{"tipo": "saida_tem_numero", "valor": 50, "tol_rel": 0.001}]},
        ],
        "dicas": ["A condição do while pode ter `or`: continue subindo enquanto a flecha OU a tensão não passar."],
    },
}
