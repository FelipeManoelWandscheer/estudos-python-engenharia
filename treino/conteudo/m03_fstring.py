MODULO = {
    "id": "m03",
    "semana": 1, "semana_titulo": "Primeiros passos", "ordem": 3,
    "titulo": "Mostrar resultados (f-string)",
    "roteiro": "sessões #2 e #3",
    "resumo": "Imprimir resultados com casas decimais e unidades, como num memorial de cálculo.",
    "teoria": r"""
## O problema

```python
I = 0.2 * 0.5**3 / 12
print(I)        # 0.0020833333333333333  (feio!)
```

Num memorial de cálculo você escreveria `I = 0.002083 m4`. A **f-string** resolve isso.

## A f-string: um formulário com campos

Coloque um `f` antes das aspas. Dentro do texto, o que estiver entre `{ }` é **trocado pelo valor**:

```python
M = 67.5
print(f"Momento máximo: {M} kN.m")     # Momento máximo: 67.5 kN.m
```

> 🍳 É como um **campo de mesclagem** do Word: o texto fixo fica igual e os campos `{ }` são preenchidos.

## Escolher as casas decimais

Depois do valor, coloque `:` e o formato:

| Escrito | Significa | `{3.14159 ...}` vira |
|---|---|---|
| `{x:.2f}` | 2 casas decimais | `3.14` |
| `{x:.0f}` | sem casas | `3` |
| `{x:.6f}` | 6 casas | `3.141590` |
| `{x:.2e}` | notação científica | `3.14e+00` |
| `{x:8.2f}` | 2 casas, ocupando 8 espaços | `    3.14` |

```python
I = 0.0020833333
print(f"I = {I:.6f} m4")     # I = 0.002083 m4
```

## Conta dentro das chaves

Pode fazer conta dentro de `{ }`. Ótimo para mudar de unidade só na hora de mostrar:

```python
b = 0.20   # m
print(f"b = {b*100:.0f} cm")     # b = 20 cm
```

> 🤔 Preveja: `f"{0.00486*1000:.1f} mm"` vira o quê?

## Erros comuns

- Esquecer o `f`: aparece `{M}` literalmente na tela.
- Colocar a unidade dentro das chaves: `{M:.2f kN.m}` dá erro. A unidade vai **fora**: `{M:.2f} kN.m`.
- O arredondamento da f-string é só na **tela**: a variável continua com todas as casas.
""",
    "exercicios": [
        {
            "id": "m03_e01", "tipo": "escrever", "nivel": 1,
            "titulo": "Momento com 2 casas",
            "enunciado": "Com `M = 67.5`, imprima exatamente:\n\n```\nMomento máximo: 67.50 kN.m\n```",
            "codigo_inicial": "M = 67.5  # kN.m\n",
            "testes": [{"tipo": "saida_contem", "texto": "Momento máximo: 67.50 kN.m"},
                       {"tipo": "trocar", "valores": {"M": 45.0},
                        "testes": [{"tipo": "saida_contem", "texto": "Momento máximo: 45.00 kN.m"}],
                        "msg": "Use a variável M dentro das chaves, não o número digitado."}],
            "dicas": ["`print(f\"... {M:.2f} ...\")`"],
        },
        {
            "id": "m03_e02", "tipo": "prever", "nivel": 1,
            "titulo": "Duas casas",
            "enunciado": "O que aparece na tela?",
            "codigo": "x = 3.14159\nprint(f\"{x:.2f}\")\n",
            "porque": "`.2f` mostra 2 casas decimais, arredondando.",
        },
        {
            "id": "m03_e03", "tipo": "prever", "nivel": 2,
            "titulo": "Metros para centímetros",
            "enunciado": "O que aparece na tela?",
            "codigo": "b = 0.2\nprint(f\"b = {b*100:.0f} cm\")\n",
            "porque": "A conta `b*100` (20.0) é feita dentro das chaves e `.0f` tira as casas decimais.",
        },
        {
            "id": "m03_e04", "tipo": "corrigir", "nivel": 1,
            "titulo": "Esqueceram o f",
            "enunciado": "Deveria aparecer `Vão: 6.0 m`. Rode, veja o que sai e corrija.",
            "codigo_inicial": "L = 6.0\nprint(\"Vão: {L} m\")\n",
            "testes": [{"tipo": "saida_contem", "texto": "Vão: 6.0 m"}],
            "dicas": ["Sem a letrinha antes das aspas, as chaves são texto comum."],
        },
        {
            "id": "m03_e05", "tipo": "escrever", "nivel": 1,
            "titulo": "Inércia com 6 casas",
            "enunciado": "Calcule `I` para `b = 0.20` e `h = 0.50` e imprima exatamente:\n\n```\nI = 0.002083 m4\n```",
            "codigo_inicial": "b = 0.20\nh = 0.50\n",
            "testes": [{"tipo": "saida_contem", "texto": "I = 0.002083 m4"},
                       {"tipo": "trocar", "valores": {"h": 0.40},
                        "testes": [{"tipo": "saida_contem", "texto": "I = 0.001067 m4"}]}],
            "dicas": ["`.6f` mostra 6 casas."],
        },
        {
            "id": "m03_e06", "tipo": "escrever", "nivel": 2,
            "titulo": "Flecha em milímetros",
            "enunciado": "A flecha está em metros: `flecha = 0.00486`. Imprima em milímetros com 1 casa:\n\n```\nFlecha: 4.9 mm\n```",
            "codigo_inicial": "flecha = 0.00486  # m\n",
            "testes": [{"tipo": "saida_contem", "texto": "Flecha: 4.9 mm"},
                       {"tipo": "trocar", "valores": {"flecha": 0.0123},
                        "testes": [{"tipo": "saida_contem", "texto": "Flecha: 12.3 mm"}]}],
            "dicas": ["Multiplique por 1000 dentro das chaves."],
        },
        {
            "id": "m03_e07", "tipo": "escrever", "nivel": 2,
            "titulo": "Resumo da viga (roteiro, sessão #2)",
            "enunciado": r"""
Com `nome = "Viga V1"`, `b = 0.20` e `h = 0.50` (m), imprima:

```
Viga V1: seção 20 x 50 cm
```
""",
            "codigo_inicial": "nome = \"Viga V1\"\nb = 0.20  # m\nh = 0.50  # m\n",
            "testes": [{"tipo": "saida_contem", "texto": "Viga V1: seção 20 x 50 cm"},
                       {"tipo": "trocar", "valores": {"nome": "V9", "b": 0.15, "h": 0.4},
                        "testes": [{"tipo": "saida_contem", "texto": "V9: seção 15 x 40 cm"}]}],
            "dicas": ["Três campos na mesma f-string: `{nome}`, `{b*100:.0f}` e o da altura."],
        },
        {
            "id": "m03_e08", "tipo": "corrigir", "nivel": 2,
            "titulo": "Unidade no lugar errado",
            "enunciado": "Deveria aparecer `Resultado: 45.00 kN.m`, mas dá erro. Corrija.",
            "codigo_inicial": "M = 45.0\nprint(f\"Resultado: {M:.2f kN.m}\")\n",
            "testes": [{"tipo": "saida_contem", "texto": "Resultado: 45.00 kN.m"}],
            "dicas": ["Dentro das chaves fica só o valor e o formato."],
        },
        {
            "id": "m03_e09", "tipo": "escrever", "nivel": 2,
            "titulo": "Notação científica",
            "enunciado": "Com `E = 25e6` (kN/m²), imprima:\n\n```\nE = 2.50e+07 kN/m2\n```",
            "codigo_inicial": "E = 25e6  # kN/m2\n",
            "testes": [{"tipo": "saida_contem", "texto": "E = 2.50e+07 kN/m2"}],
            "dicas": ["O formato científico usa a letra `e`: `.2e`."],
        },
    ],
    "prova_minutos": 12,
    "prova": [
        {
            "id": "m03_p01", "tipo": "escrever", "nivel": 2,
            "titulo": "Duas linhas de resultado",
            "enunciado": "Com `R = 45` e `M = 67.5`, imprima exatamente as duas linhas:\n\n```\nR = 45.0 kN\nM = 67.50 kN.m\n```",
            "codigo_inicial": "R = 45\nM = 67.5\n",
            "testes": [{"tipo": "saida_contem", "texto": "R = 45.0 kN"},
                       {"tipo": "saida_contem", "texto": "M = 67.50 kN.m"}],
        },
        {
            "id": "m03_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Uma casa e nenhuma",
            "enunciado": "O que aparece na tela?",
            "codigo": "v = 12.3456\nprint(f\"{v:.1f} | {v:.0f}\")\n",
            "porque": "`.1f` → 12.3 e `.0f` → 12. O texto ` | ` entre os campos aparece como está.",
        },
    ],
    "missao": {
        "id": "missao_m03",
        "titulo": "Memorial de cálculo da seção",
        "arquivo": "semana01/missao_m03_memorial",
        "enunciado": r"""
Crie um mini **memorial de cálculo** para uma viga sua (pode ser a da missão 1).

1. Variáveis `nome`, `b` e `h` (em metros).
2. Calcule `A` e `I`.
3. Imprima **pelo menos 3 linhas** bem formatadas, por exemplo:

```
=== Viga V5 - garagem ===
A = 0.1000 m2
I = 0.002083 m4
```

Use f-string com casas decimais e unidade em todas as linhas de resultado.
""",
        "testes": [
            {"tipo": "tipo_var", "nome": "nome", "tipo_py": "str"},
            {"tipo": "verdadeiro", "expr": "abs(A - b*h) < 1e-12", "titulo": "`A` calculado com b e h",
             "msg": "`A` deve ser b × h."},
            {"tipo": "verdadeiro", "expr": "abs(I - b*h**3/12) < 1e-12", "titulo": "`I` calculado com b e h",
             "msg": "`I` deve ser b·h³/12."},
            {"tipo": "verdadeiro", "expr": "nome in __saida__", "titulo": "O nome da viga aparece"},
            {"tipo": "saida_linhas", "min": 3},
            {"tipo": "verdadeiro", "expr": "__codigo__.count('f\"') + __codigo__.count(\"f'\") >= 2",
             "titulo": "Usa f-strings", "msg": "Use f-strings (`f\"...\"`) nas linhas de resultado."},
        ],
    },
}
