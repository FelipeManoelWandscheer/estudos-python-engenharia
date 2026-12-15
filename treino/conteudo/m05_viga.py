MODULO = {
    "id": "m05",
    "semana": 1, "semana_titulo": "Primeiros passos", "ordem": 5,
    "titulo": "Esforços na viga",
    "roteiro": "sessões #5 e #6 · 18 e 19/12",
    "resumo": "Juntar tudo da semana: reações, momentos, tensão e unidades.",
    "teoria": r"""
## Um programa de engenharia é uma receita

> 🍳 **Ingredientes → preparo → prato.** Todo programa de cálculo tem 3 partes, nesta ordem:

```python
# 1. DADOS (ingredientes)
q = 15.0      # kN/m
L = 6.0       # m

# 2. CÁLCULO (preparo)
R = q * L / 2         # kN
M = q * L**2 / 8      # kN.m

# 3. RESULTADO (prato)
print(f"Reação em cada apoio: {R:.2f} kN")
print(f"Momento máximo: {M:.2f} kN.m")
```

Confira: para q = 15 kN/m e L = 6 m, `R = 45 kN` e `M = 67,5 kN·m`.

## Fórmulas que você já conhece

| Caso | Reação | Momento máximo |
|---|---|---|
| Biapoiada, carga distribuída q | `q·L/2` | `q·L²/8` (no meio) |
| Biapoiada, carga P no meio | `P/2` | `P·L/4` (no meio) |
| Balanço, carga distribuída q | `q·L` (vertical) | `q·L²/2` (no engaste) |
| Balanço, carga P na ponta | `P` | `P·L` (no engaste) |

**Superposição:** com duas cargas, some os efeitos. Na biapoiada com q e P no meio, os dois máximos estão no meio do vão, então os momentos somam direto.

## Tensão normal de flexão

`σ = M / W`, com `W = b·h²/6`. Em kN e m, a tensão sai em kN/m². Divida por 1000 para MPa.

## Checklist de unidades (o erro nº 1 de quem programa engenharia)

- Escolha um sistema e não saia dele: **kN e m**.
- Converta **na entrada**: se o dado veio em cm, divida por 100 logo no começo.
- Escreva a unidade em **todo** comentário de variável e em **todo** print.

> 🤔 Preveja: se você digitar `L = 600` (em cm) na fórmula `q·L²/8`, o momento sai quantas vezes maior?
""",
    "exercicios": [
        {
            "id": "m05_e01", "tipo": "escrever", "nivel": 1,
            "titulo": "Biapoiada com carga distribuída",
            "enunciado": "Para `q = 15` kN/m e `L = 6` m, calcule a reação `R` (kN) e o momento máximo `M` (kN·m).",
            "codigo_inicial": "q = 15.0  # kN/m\nL = 6.0   # m\n",
            "testes": [{"tipo": "variavel", "nome": "R", "valor": 45},
                       {"tipo": "variavel", "nome": "M", "valor": 67.5},
                       {"tipo": "trocar", "valores": {"q": 10.0, "L": 4.0},
                        "testes": [{"tipo": "variavel", "nome": "R", "valor": 20}, {"tipo": "variavel", "nome": "M", "valor": 20}]}],
            "dicas": ["As fórmulas estão na tabela da teoria."],
        },
        {
            "id": "m05_e02", "tipo": "escrever", "nivel": 1,
            "titulo": "Carga concentrada no meio",
            "enunciado": "Viga biapoiada com `P = 20` kN no meio do vão `L = 6` m. Calcule `R` e `M`.",
            "codigo_inicial": "P = 20.0  # kN\nL = 6.0   # m\n",
            "testes": [{"tipo": "variavel", "nome": "R", "valor": 10},
                       {"tipo": "variavel", "nome": "M", "valor": 30},
                       {"tipo": "trocar", "valores": {"P": 50.0, "L": 4.0},
                        "testes": [{"tipo": "variavel", "nome": "R", "valor": 25}, {"tipo": "variavel", "nome": "M", "valor": 50}]}],
        },
        {
            "id": "m05_e03", "tipo": "escrever", "nivel": 2,
            "titulo": "Marquise em balanço",
            "enunciado": "Uma marquise em balanço tem `q = 10` kN/m e `L = 3` m. Calcule a reação vertical `V` (kN) e o momento no engaste `M` (kN·m).",
            "codigo_inicial": "q = 10.0  # kN/m\nL = 3.0   # m\n",
            "testes": [{"tipo": "variavel", "nome": "V", "valor": 30},
                       {"tipo": "variavel", "nome": "M", "valor": 45},
                       {"tipo": "trocar", "valores": {"q": 8.0, "L": 2.0},
                        "testes": [{"tipo": "variavel", "nome": "V", "valor": 16}, {"tipo": "variavel", "nome": "M", "valor": 16}]}],
            "dicas": ["Balanço: toda a carga vai para o engaste."],
        },
        {
            "id": "m05_e04", "tipo": "escrever", "nivel": 2,
            "titulo": "Superposição",
            "enunciado": "Biapoiada de `L = 6` m com `q = 15` kN/m **e** `P = 20` kN no meio. Calcule a reação total `R` e o momento máximo total `M`.",
            "codigo_inicial": "q = 15.0  # kN/m\nP = 20.0  # kN\nL = 6.0   # m\n",
            "testes": [{"tipo": "variavel", "nome": "R", "valor": 55},
                       {"tipo": "variavel", "nome": "M", "valor": 97.5},
                       {"tipo": "trocar", "valores": {"q": 10.0, "P": 8.0, "L": 4.0},
                        "testes": [{"tipo": "variavel", "nome": "R", "valor": 24}, {"tipo": "variavel", "nome": "M", "valor": 28}]}],
            "dicas": ["Calcule cada efeito separado e some."],
        },
        {
            "id": "m05_e05", "tipo": "escrever", "nivel": 2,
            "titulo": "Tensão na viga",
            "enunciado": r"""
Para `M = 67.5` kN·m, `b = 0.20` m e `h = 0.50` m, calcule:

- `W = b·h²/6` (m³)
- `sigma = M / W` (kN/m²)
- `sigma_MPa` (MPa)
""",
            "codigo_inicial": "M = 67.5   # kN.m\nb = 0.20   # m\nh = 0.50   # m\n",
            "testes": [{"tipo": "variavel", "nome": "W", "valor": 0.2 * 0.25 / 6},
                       {"tipo": "variavel", "nome": "sigma", "valor": 8100},
                       {"tipo": "variavel", "nome": "sigma_MPa", "valor": 8.1},
                       {"tipo": "trocar", "valores": {"h": 0.30},
                        "testes": [{"tipo": "variavel", "nome": "sigma_MPa", "valor": 67.5 / (0.2 * 0.09 / 6) / 1000}]}],
            "dicas": ["1 MPa = 1000 kN/m²."],
        },
        {
            "id": "m05_e06", "tipo": "escrever", "nivel": 3,
            "titulo": "Carga total com peso próprio",
            "enunciado": r"""
A viga tem `b = 0.20` m, `h = 0.50` m, vão `L = 5` m e recebe `q_ext = 12` kN/m da laje.
O concreto pesa 25 kN/m³. Calcule:

- `g`: peso próprio (kN/m)
- `q_total = g + q_ext` (kN/m)
- `M`: momento máximo com a carga total (kN·m)
""",
            "codigo_inicial": "b = 0.20      # m\nh = 0.50      # m\nL = 5.0       # m\nq_ext = 12.0  # kN/m\n",
            "testes": [{"tipo": "variavel", "nome": "g", "valor": 2.5},
                       {"tipo": "variavel", "nome": "q_total", "valor": 14.5},
                       {"tipo": "variavel", "nome": "M", "valor": 14.5 * 25 / 8}],
        },
        {
            "id": "m05_e07", "tipo": "corrigir", "nivel": 2,
            "titulo": "O momento de 675 mil",
            "enunciado": "O programa deveria mostrar `M = 67.50 kN.m`, mas o valor saiu absurdo. Ache o problema de unidade e corrija.",
            "codigo_inicial": "q = 15.0      # kN/m\nL = 600       # vão em cm (!!)\nM = q * L**2 / 8\nprint(f\"M = {M:.2f} kN.m\")\n",
            "testes": [{"tipo": "saida_contem", "texto": "M = 67.50 kN.m"}],
            "dicas": ["Converta o vão para metros. Pode trocar o valor ou dividir por 100."],
        },
        {
            "id": "m05_e08", "tipo": "escrever", "nivel": 3,
            "titulo": "Calculadora de reação e momento",
            "enunciado": r"""
Pergunte `q` e depois `L` (aceitando vírgula) e mostre, com 2 casas:

```
R = 45.00 kN
M = 67.50 kN.m
```
""",
            "codigo_inicial": "",
            "entrada": "15\n6\n",
            "testes": [{"tipo": "rodar_com", "entrada": "15\n6\n", "testes": [{"tipo": "saida_contem", "texto": "R = 45.00 kN"}, {"tipo": "saida_contem", "texto": "M = 67.50 kN.m"}]},
                       {"tipo": "rodar_com", "entrada": "10,5\n4\n", "testes": [{"tipo": "saida_contem", "texto": "R = 21.00 kN"}, {"tipo": "saida_contem", "texto": "M = 21.00 kN.m"}]}],
        },
        {
            "id": "m05_e09", "tipo": "prever", "nivel": 2,
            "titulo": "Inteiro ou decimal?",
            "enunciado": "O que aparece na tela?",
            "codigo": "q, L = 10, 4\nM = q * L**2 / 8\nprint(M)\n",
            "porque": "Mesmo com q e L inteiros, a divisão `/` sempre devolve decimal: 160 / 8 = 20.0. (E `q, L = 10, 4` guarda dois valores de uma vez.)",
        },
    ],
    "prova_minutos": 15,
    "prova": [
        {
            "id": "m05_p01", "tipo": "escrever", "nivel": 2,
            "titulo": "Viga de 5 metros",
            "enunciado": "Biapoiada, `q = 20` kN/m, `L = 5` m. Calcule `R` e `M`.",
            "codigo_inicial": "q = 20.0\nL = 5.0\n",
            "testes": [{"tipo": "variavel", "nome": "R", "valor": 50}, {"tipo": "variavel", "nome": "M", "valor": 62.5}],
        },
        {
            "id": "m05_p02", "tipo": "escrever", "nivel": 2,
            "titulo": "Balanço com carga na ponta",
            "enunciado": "Balanço de `L = 2.5` m com `P = 12` kN na ponta. Calcule a reação vertical `V` e o momento no engaste `M`.",
            "codigo_inicial": "P = 12.0\nL = 2.5\n",
            "testes": [{"tipo": "variavel", "nome": "V", "valor": 12}, {"tipo": "variavel", "nome": "M", "valor": 30}],
        },
        {
            "id": "m05_p03", "tipo": "escrever", "nivel": 3,
            "titulo": "Tensão em MPa",
            "enunciado": "Viga 15 x 40 cm (`b = 0.15`, `h = 0.40`) com `q = 10` kN/m e `L = 4` m. Calcule `M` (kN·m) e `sigma_MPa`.",
            "codigo_inicial": "b = 0.15\nh = 0.40\nq = 10.0\nL = 4.0\n",
            "testes": [{"tipo": "variavel", "nome": "M", "valor": 20},
                       {"tipo": "variavel", "nome": "sigma_MPa", "valor": 20 / (0.15 * 0.16 / 6) / 1000}],
        },
    ],
    "missao": {
        "id": "missao_m05",
        "titulo": "Projeto da semana 1: mini calculadora de viga",
        "arquivo": "semana01/missao_m05_viga",
        "entrada": "15\n6\n0,2\n0,5\n",
        "enunciado": r"""
O primeiro programa de engenharia **seu**. Crie um arquivo que:

1. Pergunta, **nesta ordem**: `q` (kN/m), `L` (m), `b` (m) e `h` (m), aceitando vírgula.
2. Calcula: reação `R`, momento máximo `M`, módulo resistente `W` e tensão `σ` em MPa.
3. Imprime um relatório organizado (título, dados e resultados com unidades).

Organize em **Dados → Cálculo → Resultado**, com comentários.
O treino vai testar com q = 15, L = 6, b = 0,2 e h = 0,5 (e com outros valores).

> 💡 Depois de passar, faça Commit + Sync. Este é o primeiro arquivo do seu portfólio que resolve um problema de engenharia.
""",
        "testes": [
            {"tipo": "rodar_com", "entrada": "15\n6\n0,2\n0,5\n", "titulo": "q = 15, L = 6, b = 0,2, h = 0,5",
             "testes": [{"tipo": "saida_tem_numero", "valor": 45}, {"tipo": "saida_tem_numero", "valor": 67.5},
                        {"tipo": "saida_tem_numero", "valor": 0.2 * 0.25 / 6, "tol_rel": 0.02}, {"tipo": "saida_tem_numero", "valor": 8.1}]},
            {"tipo": "rodar_com", "entrada": "10\n4\n0.15\n0.40\n", "titulo": "q = 10, L = 4, b = 0.15, h = 0.40",
             "testes": [{"tipo": "saida_tem_numero", "valor": 20}, {"tipo": "saida_tem_numero", "valor": 5.0}]},
            {"tipo": "verdadeiro", "expr": "__codigo__.count('#') >= 3", "titulo": "Código comentado",
             "msg": "Coloque comentários (pelo menos 3 `#`) separando Dados, Cálculo e Resultado."},
        ],
    },
}
