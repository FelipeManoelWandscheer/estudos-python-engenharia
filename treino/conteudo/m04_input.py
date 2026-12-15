MODULO = {
    "id": "m04",
    "semana": 1, "semana_titulo": "Primeiros passos", "ordem": 4,
    "titulo": "Pedir dados ao usuário (input)",
    "roteiro": "sessão #4 · qui 17/12",
    "resumo": "Fazer o programa perguntar as medidas e converter texto em número.",
    "teoria": r"""
## input(): o programa faz uma pergunta

```python
nome = input("Nome da viga: ")
print("Viga cadastrada:", nome)
```

O programa **para e espera** você digitar e apertar Enter. O que você digitou vai para a variável.

> 🧾 **Analogia do balcão:** o `input` é um atendente que anota o pedido **num papel**. Mesmo que você diga "6", ele entrega o *texto* "6", não o número 6.

## O detalhe mais importante: input devolve TEXTO

```python
L = input("Vão (m): ")    # digitei 6
print(L * 2)               # 66  (!!) — texto repetido duas vezes
```

Para virar número, converta:

| Função | Converte para | Exemplo |
|---|---|---|
| `float(...)` | decimal | `float("6.5")` → `6.5` |
| `int(...)` | inteiro | `int("4")` → `4` |
| `str(...)` | texto | `str(6.5)` → `"6.5"` |

```python
L = float(input("Vão (m): "))   # converte na hora
print(L * 2)                      # 12.0
```

## Aceitar vírgula (o hábito brasileiro)

Quem digita `6,5` faz o `float` dar erro. Troque a vírgula por ponto **antes** de converter:

```python
texto = input("Vão (m): ")              # "6,5"
L = float(texto.replace(",", "."))      # 6.5
```

Ou tudo numa linha: `L = float(input("Vão (m): ").replace(",", "."))`

> 🤔 Leia de dentro para fora: primeiro o `input`, depois o `.replace`, por último o `float`.

## Aqui no treino

Nos exercícios com `input`, existe a caixa **Entrada simulada**: cada linha é uma resposta, na ordem em que os `input()` aparecem. Na conferência, o treino testa seu programa com **várias entradas diferentes**.
""",
    "exercicios": [
        {
            "id": "m04_e01", "tipo": "escrever", "nivel": 1,
            "titulo": "Cadastrar a viga",
            "enunciado": "Pergunte o nome da viga com `input(\"Nome da viga: \")` e mostre `Viga cadastrada: <nome>`.",
            "codigo_inicial": "",
            "entrada": "V7\n",
            "testes": [{"tipo": "rodar_com", "entrada": "V7\n", "testes": [{"tipo": "saida_contem", "texto": "Viga cadastrada: V7"}]},
                       {"tipo": "rodar_com", "entrada": "V12\n", "testes": [{"tipo": "saida_contem", "texto": "Viga cadastrada: V12"}]}],
            "dicas": ["Guarde o resultado do input numa variável e use no print."],
        },
        {
            "id": "m04_e02", "tipo": "prever", "nivel": 1,
            "titulo": "Somar textos",
            "enunciado": "O que aparece na tela?",
            "codigo": "a = \"3\"\nb = \"4\"\nprint(a + b)\n",
            "porque": "Com textos, `+` **cola** um no outro: \"3\" + \"4\" = \"34\". É exatamente o que acontece se você esquecer o float() depois do input.",
        },
        {
            "id": "m04_e03", "tipo": "corrigir", "nivel": 1,
            "titulo": "O dobro que virou 66",
            "enunciado": "Digitando 6, o programa deveria mostrar `Dobro do vão: 12.0`. Corrija.",
            "codigo_inicial": "L = input(\"Vão (m): \")\nprint(\"Dobro do vão:\", L * 2)\n",
            "entrada": "6\n",
            "testes": [{"tipo": "rodar_com", "entrada": "6\n", "testes": [{"tipo": "saida_contem", "texto": "Dobro do vão: 12.0"}]},
                       {"tipo": "rodar_com", "entrada": "2.5\n", "testes": [{"tipo": "saida_contem", "texto": "Dobro do vão: 5.0"}]}],
            "dicas": ["O input devolve texto. Converta para decimal."],
        },
        {
            "id": "m04_e04", "tipo": "escrever", "nivel": 2,
            "titulo": "Área pedida ao usuário",
            "enunciado": r"""
Pergunte `b` e depois `h` (em metros, nessa ordem) e mostre a área com 4 casas:

```
A = 0.1000 m2
```
""",
            "codigo_inicial": "",
            "entrada": "0.2\n0.5\n",
            "testes": [{"tipo": "rodar_com", "entrada": "0.2\n0.5\n", "testes": [{"tipo": "saida_contem", "texto": "A = 0.1000 m2"}]},
                       {"tipo": "rodar_com", "entrada": "0.15\n0.4\n", "testes": [{"tipo": "saida_contem", "texto": "A = 0.0600 m2"}]}],
            "dicas": ["Dois inputs, cada um dentro de um float().", "Na f-string, `.4f`."],
        },
        {
            "id": "m04_e05", "tipo": "escrever", "nivel": 2,
            "titulo": "Aceitar vírgula",
            "enunciado": r"""
Pergunte o vão `L`. O usuário pode digitar `6,5` **ou** `6.5`. Mostre o dobro do vão com `print(L * 2)`.
""",
            "codigo_inicial": "",
            "entrada": "6,5\n",
            "testes": [{"tipo": "rodar_com", "entrada": "6,5\n", "testes": [{"tipo": "saida_contem", "texto": "13.0"}]},
                       {"tipo": "rodar_com", "entrada": "4\n", "testes": [{"tipo": "saida_contem", "texto": "8.0"}]},
                       {"tipo": "rodar_com", "entrada": "2.25\n", "testes": [{"tipo": "saida_contem", "texto": "4.5"}]}],
            "dicas": ["`.replace(\",\", \".\")` troca vírgula por ponto. Faça isso antes do float."],
        },
        {
            "id": "m04_e06", "tipo": "prever", "nivel": 1,
            "titulo": "Converter e somar",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(int(\"7\") + 3)\n",
            "porque": "`int(\"7\")` vira o número 7, então a conta é 7 + 3 = 10.",
        },
        {
            "id": "m04_e07", "tipo": "corrigir", "nivel": 2,
            "titulo": "Juntando texto com número",
            "enunciado": "Com q = 15 e L = 6, deveria aparecer `Momento: 67.5 kN.m`. Corrija o erro.",
            "codigo_inicial": "q = float(input(\"Carga q (kN/m): \"))\nL = float(input(\"Vão L (m): \"))\nM = q * L**2 / 8\nprint(\"Momento: \" + M + \" kN.m\")\n",
            "entrada": "15\n6\n",
            "testes": [{"tipo": "rodar_com", "entrada": "15\n6\n", "testes": [{"tipo": "saida_contem", "texto": "Momento: 67.5 kN.m"}]},
                       {"tipo": "rodar_com", "entrada": "10\n4\n", "testes": [{"tipo": "saida_contem", "texto": "Momento: 20.0 kN.m"}]}],
            "dicas": ["Uma f-string resolve: o valor entra nas chaves."],
        },
        {
            "id": "m04_e08", "tipo": "escrever", "nivel": 3,
            "titulo": "Inércia interativa (roteiro, sessão #4)",
            "enunciado": r"""
Pergunte `b` e `h` (nessa ordem), **aceitando vírgula**, e mostre:

```
I = 0.002083 m4
```
""",
            "codigo_inicial": "",
            "entrada": "0,2\n0,5\n",
            "testes": [{"tipo": "rodar_com", "entrada": "0,2\n0,5\n", "testes": [{"tipo": "saida_contem", "texto": "I = 0.002083 m4"}]},
                       {"tipo": "rodar_com", "entrada": "0.15\n0.40\n", "testes": [{"tipo": "saida_contem", "texto": "I = 0.000800 m4"}]}],
            "dicas": ["Combine os exercícios anteriores: input → replace → float.", "Formato `.6f`."],
        },
    ],
    "prova_minutos": 12,
    "prova": [
        {
            "id": "m04_p01", "tipo": "escrever", "nivel": 2,
            "titulo": "Reação de apoio",
            "enunciado": "Pergunte `q` (kN/m) e `L` (m), nessa ordem, e mostre a reação `R = q·L/2` assim:\n\n```\nR = 45.00 kN\n```",
            "codigo_inicial": "",
            "entrada": "15\n6\n",
            "testes": [{"tipo": "rodar_com", "entrada": "15\n6\n", "testes": [{"tipo": "saida_contem", "texto": "R = 45.00 kN"}]},
                       {"tipo": "rodar_com", "entrada": "10\n4\n", "testes": [{"tipo": "saida_contem", "texto": "R = 20.00 kN"}]}],
        },
        {
            "id": "m04_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Texto vezes número",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(\"2\" * 3)\n",
            "porque": "Texto multiplicado por inteiro é repetido: \"2\" três vezes = \"222\".",
        },
        {
            "id": "m04_p03", "tipo": "corrigir", "nivel": 2,
            "titulo": "Vírgula derruba o programa",
            "enunciado": "Quando o usuário digita `6,5`, o programa quebra. Faça ele aceitar vírgula e mostrar `L = 6.5 m`.",
            "codigo_inicial": "L = float(input(\"Vão (m): \"))\nprint(f\"L = {L} m\")\n",
            "entrada": "6,5\n",
            "testes": [{"tipo": "rodar_com", "entrada": "6,5\n", "testes": [{"tipo": "saida_contem", "texto": "L = 6.5 m"}]},
                       {"tipo": "rodar_com", "entrada": "3.2\n", "testes": [{"tipo": "saida_contem", "texto": "L = 3.2 m"}]}],
        },
    ],
    "missao": {
        "id": "missao_m04",
        "titulo": "Calculadora de seção interativa",
        "arquivo": "semana01/missao_m04_input",
        "entrada": "0,2\n0,5\n",
        "enunciado": r"""
Crie um programa que **pergunta** a largura `b` e depois a altura `h` (em metros, **aceitando vírgula**)
e imprime `A` (m²), `I` (m⁴) e `W` (m³), com f-string e unidades.

O treino vai rodar seu arquivo digitando `0,2` e `0,5`.

> No VS Code, quando você roda uma célula com `input`, aparece uma caixinha **no topo da tela** para digitar. Digite e aperte Enter.
""",
        "testes": [
            {"tipo": "rodar_com", "entrada": "0,2\n0,5\n", "titulo": "Testando com b = 0,2 e h = 0,5",
             "testes": [{"tipo": "saida_tem_numero", "valor": 0.1},
                        {"tipo": "saida_tem_numero", "valor": 0.2 * 0.5**3 / 12},
                        {"tipo": "saida_tem_numero", "valor": 0.2 * 0.5**2 / 6}]},
            {"tipo": "rodar_com", "entrada": "0.15\n0.40\n", "titulo": "Testando com b = 0.15 e h = 0.40",
             "testes": [{"tipo": "saida_tem_numero", "valor": 0.06},
                        {"tipo": "saida_tem_numero", "valor": 0.0008},
                        {"tipo": "saida_tem_numero", "valor": 0.004}]},
        ],
        "dicas": ["Mostre pelo menos 4 casas decimais, senão o I aparece como 0.00."],
    },
}
