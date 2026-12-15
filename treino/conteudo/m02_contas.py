MODULO = {
    "id": "m02",
    "semana": 1, "semana_titulo": "Primeiros passos", "ordem": 2,
    "titulo": "Contas de engenharia",
    "roteiro": "sessão #3 · qua 16/12",
    "resumo": "Operadores, ordem das contas e propriedades de seção.",
    "teoria": r"""
## O Python é uma calculadora científica

| Operação | Símbolo | Exemplo | Resultado |
|---|---|---|---|
| soma / subtração | `+` `-` | `5 - 2` | `3` |
| multiplicação | `*` | `0.2 * 0.5` | `0.1` |
| divisão | `/` | `7 / 2` | `3.5` |
| **potência** | `**` | `0.5 ** 3` | `0.125` |
| divisão inteira | `//` | `7 // 2` | `3` |
| resto | `%` | `7 % 2` | `1` |

> ⚠️ Potência é `**`. O `^` existe, mas faz outra coisa (e dá erro com decimais).

## Ordem das contas: igual à do papel

Primeiro `**`, depois `*` e `/`, por último `+` e `-`. Na dúvida, **use parênteses**.

```python
print(2 + 3 * 4)     # 14  (multiplica primeiro)
print((2 + 3) * 4)   # 20
```

> 🤔 A armadilha clássica: `5 * q * L**4 / 384 * E * I` **não** é a flecha! O Python divide só por 384 e depois **multiplica** por E e I. O certo é `5 * q * L**4 / (384 * E * I)`.

## Seção retangular (Resistência dos Materiais)

```python
b = 0.20            # m
h = 0.50            # m
A = b * h           # m2
I = b * h**3 / 12   # m4
W = I / (h / 2)     # m3  (módulo resistente)
```

Confira à mão: para 20 x 50 cm, `I = 0,002083 m4`.

## Números muito grandes ou pequenos

`25e6` significa 25 × 10⁶. Ótimo para o módulo de elasticidade: `E = 25e6  # kN/m2 (25 GPa)`.

## A caixa de ferramentas math

Algumas funções ficam numa "caixa" chamada `math`. Abra a caixa uma vez no começo, com `import`:

```python
import math
D = 0.40                      # diâmetro do pilar, m
A = math.pi * D**2 / 4        # área do círculo
raiz = math.sqrt(30)          # raiz quadrada (igual a 30 ** 0.5)
```

## Arredondar

`round(valor, casas)` arredonda. `round(3.14159, 2)` dá `3.14`.

> 🍳 Na cozinha, a ordem dos ingredientes importa. Na conta também: parênteses são a sua tigela separada.
""",
    "exercicios": [
        {
            "id": "m02_e01", "tipo": "escrever", "nivel": 1,
            "titulo": "Área da seção",
            "enunciado": "Com `b = 0.20` e `h = 0.50` (m), calcule a área e guarde em `A` (m²).",
            "codigo_inicial": "b = 0.20  # m\nh = 0.50  # m\n",
            "testes": [{"tipo": "variavel", "nome": "A", "valor": 0.1},
                       {"tipo": "trocar", "valores": {"b": 0.15, "h": 0.40},
                        "testes": [{"tipo": "variavel", "nome": "A", "valor": 0.06}],
                        "msg": "Use as variáveis b e h na conta, não o número pronto."}],
            "dicas": ["Área de retângulo é base vezes altura."],
        },
        {
            "id": "m02_e02", "tipo": "escrever", "nivel": 1,
            "titulo": "Momento de inércia",
            "enunciado": "Com `b = 0.20` e `h = 0.50`, calcule `I = b·h³/12` (m⁴).",
            "codigo_inicial": "b = 0.20  # m\nh = 0.50  # m\n",
            "testes": [{"tipo": "variavel", "nome": "I", "valor": 0.2 * 0.5**3 / 12},
                       {"tipo": "trocar", "valores": {"b": 0.15, "h": 0.40},
                        "testes": [{"tipo": "variavel", "nome": "I", "valor": 0.0008}]}],
            "dicas": ["h ao cubo é `h**3`."],
        },
        {
            "id": "m02_e03", "tipo": "escrever", "nivel": 2,
            "titulo": "Módulo resistente",
            "enunciado": r"""
Calcule `I` e depois o módulo resistente `W = I / (h/2)` (m³) para `b = 0.20` e `h = 0.50`.
""",
            "codigo_inicial": "b = 0.20  # m\nh = 0.50  # m\n",
            "testes": [{"tipo": "variavel", "nome": "W", "valor": 0.2 * 0.5**2 / 6},
                       {"tipo": "trocar", "valores": {"b": 0.15, "h": 0.40},
                        "testes": [{"tipo": "variavel", "nome": "W", "valor": 0.004}]}],
            "dicas": ["Calcule I primeiro, numa linha, e use I na linha do W.",
                      "Os parênteses em `(h / 2)` são obrigatórios."],
        },
        {
            "id": "m02_e04", "tipo": "prever", "nivel": 1,
            "titulo": "Quem vem primeiro?",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(2 + 3 * 4)\nprint((2 + 3) * 4)\n",
            "porque": "Multiplicação antes de soma: 2 + 12 = 14. Com parênteses, a soma vem antes: 5 × 4 = 20.",
        },
        {
            "id": "m02_e05", "tipo": "prever", "nivel": 2,
            "titulo": "Divisão inteira e resto",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(7 // 2, 7 % 2)\n",
            "porque": "`//` dá a parte inteira da divisão (3) e `%` dá o resto (1). Útil, por exemplo, para saber quantas barras cabem e quanto sobra.",
        },
        {
            "id": "m02_e06", "tipo": "corrigir", "nivel": 1,
            "titulo": "Potência errada",
            "enunciado": "O código deveria calcular a inércia, mas dá erro. Corrija.",
            "codigo_inicial": "b = 0.20\nh = 0.50\nI = b * h ^ 3 / 12\nprint(I)\n",
            "testes": [{"tipo": "variavel", "nome": "I", "valor": 0.2 * 0.5**3 / 12}],
            "dicas": ["Leia a explicação do erro: ela diz qual é o símbolo de potência."],
        },
        {
            "id": "m02_e07", "tipo": "corrigir", "nivel": 2,
            "titulo": "A flecha gigante",
            "enunciado": r"""
A flecha da viga biapoiada é `5·q·L⁴ / (384·E·I)`. O código abaixo roda, mas dá um número absurdo.
Corrija a fórmula. A flecha certa é de alguns milímetros (resultado em metros).
""",
            "codigo_inicial": "q = 15.0        # kN/m\nL = 6.0         # m\nE = 25e6        # kN/m2\nI = 0.2 * 0.5**3 / 12   # m4\nflecha = 5 * q * L**4 / 384 * E * I\nprint(flecha)\n",
            "testes": [{"tipo": "variavel", "nome": "flecha", "valor": 5 * 15 * 6**4 / (384 * 25e6 * (0.2 * 0.5**3 / 12))}],
            "dicas": ["Tudo o que está embaixo da fração precisa estar junto, entre parênteses."],
        },
        {
            "id": "m02_e08", "tipo": "escrever", "nivel": 2,
            "titulo": "Peso próprio (cuidado com a unidade)",
            "enunciado": r"""
A seção é dada em **centímetros**: `b_cm = 20` e `h_cm = 50`. O concreto pesa **25 kN/m³**.
Calcule o peso próprio da viga por metro, `g`, em **kN/m**.
""",
            "codigo_inicial": "b_cm = 20   # cm\nh_cm = 50   # cm\n",
            "testes": [{"tipo": "variavel", "nome": "g", "valor": 2.5,
                        "msg": "Converta cm para m (divida por 100) antes de multiplicar."},
                       {"tipo": "trocar", "valores": {"b_cm": 15, "h_cm": 40},
                        "testes": [{"tipo": "variavel", "nome": "g", "valor": 1.5}]}],
            "dicas": ["Peso por metro = peso específico × área da seção.",
                      "20 cm = 0,20 m. Faça `b_cm / 100` dentro da conta."],
        },
        {
            "id": "m02_e09", "tipo": "escrever", "nivel": 2,
            "titulo": "Pilar circular",
            "enunciado": r"""
Para um pilar circular de diâmetro `D = 0.40` m, calcule:

- `A = π·D²/4` (m²)
- `I = π·D⁴/64` (m⁴)

Use `math.pi` (não vale 3.14).
""",
            "codigo_inicial": "import math\nD = 0.40  # m\n",
            "testes": [{"tipo": "variavel", "nome": "A", "valor": 3.141592653589793 * 0.4**2 / 4, "tol_rel": 1e-6,
                        "msg": "Use `math.pi`, que tem muito mais casas que 3.14."},
                       {"tipo": "variavel", "nome": "I", "valor": 3.141592653589793 * 0.4**4 / 64, "tol_rel": 1e-6}],
            "dicas": ["`math.pi * D**2 / 4`"],
        },
        {
            "id": "m02_e10", "tipo": "escrever", "nivel": 2,
            "titulo": "Módulo de elasticidade (NBR 6118)",
            "enunciado": r"""
Para `fck = 30` MPa, calcule `Eci = 5600·√fck` (MPa) e guarde em `Eci`.
Depois guarde em `Eci_arred` esse valor arredondado com **1 casa decimal**.
""",
            "codigo_inicial": "fck = 30  # MPa\n",
            "testes": [{"tipo": "variavel", "nome": "Eci", "valor": 5600 * 30**0.5, "tol_rel": 1e-7},
                       {"tipo": "variavel", "nome": "Eci_arred", "valor": round(5600 * 30**0.5, 1), "tol_rel": 1e-9}],
            "dicas": ["Raiz quadrada: `fck ** 0.5` ou `math.sqrt(fck)` (com `import math`).",
                      "`round(valor, 1)`"],
        },
    ],
    "prova_minutos": 15,
    "prova": [
        {
            "id": "m02_p01", "tipo": "escrever", "nivel": 2,
            "titulo": "Seção 15 x 40",
            "enunciado": "Para `b = 0.15` e `h = 0.40` (m), calcule `A`, `I` e `W`.",
            "codigo_inicial": "b = 0.15\nh = 0.40\n",
            "testes": [{"tipo": "variavel", "nome": "A", "valor": 0.06},
                       {"tipo": "variavel", "nome": "I", "valor": 0.0008},
                       {"tipo": "variavel", "nome": "W", "valor": 0.004}],
        },
        {
            "id": "m02_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Duas divisões",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(10 / 4, 10 // 4)\n",
            "porque": "`/` é a divisão comum (2.5); `//` fica só com a parte inteira (2).",
        },
        {
            "id": "m02_p03", "tipo": "escrever", "nivel": 3,
            "titulo": "Tensão de flexão",
            "enunciado": r"""
Uma viga 20 x 50 cm (`b = 0.20`, `h = 0.50`) tem momento `M = 67.5` kN·m.
Calcule `W = b·h²/6` e a tensão `sigma = M / W` em kN/m². Depois converta para MPa em `sigma_MPa` (1 MPa = 1000 kN/m²).
""",
            "codigo_inicial": "M = 67.5   # kN.m\nb = 0.20\nh = 0.50\n",
            "testes": [{"tipo": "variavel", "nome": "sigma", "valor": 8100},
                       {"tipo": "variavel", "nome": "sigma_MPa", "valor": 8.1}],
        },
    ],
    "missao": {
        "id": "missao_m02",
        "titulo": "Propriedades da seção 25 x 60",
        "arquivo": "semana01/missao_m02_secao",
        "enunciado": r"""
No seu projeto, crie o arquivo e calcule para uma viga de **25 x 60 cm**:

- `b` e `h` em **metros**
- `A` (m²), `I` (m⁴) e `W` (m³)

Imprima os três valores, cada um com a unidade escrita na linha (ex.: `print("I =", I, "m4")`).
Depois confira o `I` com a calculadora e escreva o valor da conta à mão num comentário.
""",
        "testes": [
            {"tipo": "variavel", "nome": "b", "valor": 0.25},
            {"tipo": "variavel", "nome": "h", "valor": 0.60},
            {"tipo": "variavel", "nome": "A", "valor": 0.15},
            {"tipo": "variavel", "nome": "I", "valor": 0.0045},
            {"tipo": "variavel", "nome": "W", "valor": 0.015},
            {"tipo": "saida_contem", "texto": "m4", "titulo": "Unidade m4 aparece na saída"},
        ],
    },
}
