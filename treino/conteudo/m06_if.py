MODULO = {
    "id": "m06",
    "semana": 2, "semana_titulo": "Decisões, repetições e funções", "ordem": 1,
    "titulo": "Decisões com if / elif / else",
    "roteiro": "sessão #7 · seg 21/12",
    "resumo": "Fazer o programa verificar: passa ou não passa?",
    "teoria": r"""
## A porteira

> 🚦 O `if` é uma **porteira** na estrada. Se a condição for verdadeira, a porteira abre e o código de dentro roda. Se não, o programa segue pelo outro caminho (`else`).

```python
flecha = 0.018     # m
limite = 6 / 250   # m (L/250)

if flecha <= limite:
    print("OK")
else:
    print("NÃO OK - aumente a seção")
```

**Três detalhes obrigatórios:**

1. A linha do `if` termina com **dois-pontos** `:`
2. O que está "dentro" começa com **4 espaços** (tecla Tab). Isso se chama **recuo** ou *indentação*.
3. O `else:` fica alinhado com o `if`.

## Comparações (o resultado é True ou False)

| Escrito | Significa |
|---|---|
| `a == b` | igual (dois sinais!) |
| `a != b` | diferente |
| `a < b`, `a <= b` | menor, menor ou igual |
| `a > b`, `a >= b` | maior, maior ou igual |

> ⚠️ `=` guarda valor. `==` compara. Trocar um pelo outro é o erro mais comum do `if`.

## Mais de dois caminhos: elif

```python
fck = 30
if fck < 20:
    print("Não estrutural")
elif fck <= 50:
    print("Grupo I")
else:
    print("Grupo II")
```

O Python testa **de cima para baixo** e para no primeiro verdadeiro.

## Juntar condições: and, or, not

```python
if flecha <= limite and sigma <= 10:
    print("Viga aprovada")
```

- `and`: as duas precisam ser verdadeiras
- `or`: basta uma
- `not`: inverte

## Cuidado: decimais não são exatos

```python
print(0.1 + 0.2 == 0.3)    # False (!!)
```

O computador guarda decimais em binário, com erros minúsculos (0.30000000000000004). Em engenharia, **compare com folga** (`<=`, `>=`) e nunca com `==` entre decimais.

> 🤔 Por isso as normas falam em "atende se ≤ limite": é exatamente o que o `<=` faz.
""",
    "exercicios": [
        {
            "id": "m06_e01", "tipo": "prever", "nivel": 1,
            "titulo": "Verdadeiro ou falso?",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(5 > 3, 2 == 2.0, 4 != 4)\n",
            "porque": "5 > 3 é verdade; 2 e 2.0 têm o mesmo valor; 4 != 4 é falso porque 4 é igual a 4.",
        },
        {
            "id": "m06_e02", "tipo": "escrever", "nivel": 1,
            "titulo": "Verificar a flecha",
            "enunciado": r"""
Com as variáveis dadas, calcule `limite = L / 250` e imprima **OK** se `flecha <= limite`, senão **NÃO OK**.
Imprima só essa palavra.
""",
            "codigo_inicial": "flecha = 0.018   # m\nL = 6.0          # m\n",
            "testes": [{"tipo": "trocar", "valores": {"flecha": 0.018}, "testes": [{"tipo": "saida_igual", "texto": "OK"}]},
                       {"tipo": "trocar", "valores": {"flecha": 0.030}, "testes": [{"tipo": "saida_igual", "texto": "NÃO OK"}]},
                       {"tipo": "trocar", "valores": {"flecha": 0.024}, "testes": [{"tipo": "saida_igual", "texto": "OK"}],
                        "msg": "No limite exato (flecha = L/250) ainda atende."}],
            "dicas": ["Estrutura: `if ...:` / recuo / `else:` / recuo.", "Use `<=` (menor ou igual)."],
        },
        {
            "id": "m06_e03", "tipo": "escrever", "nivel": 2,
            "titulo": "Classe do concreto",
            "enunciado": r"""
Com base em `fck` (MPa), imprima **só** a classificação:

- menor que 20: `Não estrutural`
- de 20 até 50: `Grupo I`
- acima de 50: `Grupo II`
""",
            "codigo_inicial": "fck = 30  # MPa\n",
            "testes": [{"tipo": "trocar", "valores": {"fck": 15}, "testes": [{"tipo": "saida_igual", "texto": "Não estrutural"}]},
                       {"tipo": "trocar", "valores": {"fck": 30}, "testes": [{"tipo": "saida_igual", "texto": "Grupo I"}]},
                       {"tipo": "trocar", "valores": {"fck": 50}, "testes": [{"tipo": "saida_igual", "texto": "Grupo I"}]},
                       {"tipo": "trocar", "valores": {"fck": 60}, "testes": [{"tipo": "saida_igual", "texto": "Grupo II"}]}],
            "dicas": ["`if` / `elif` / `else`.", "O 50 entra no Grupo I: use `<=`."],
        },
        {
            "id": "m06_e04", "tipo": "corrigir", "nivel": 1,
            "titulo": "Dois-pontos e recuo",
            "enunciado": "O código tem dois erros de escrita. Corrija para imprimir `Altura pequena` quando h < 0.50 e `Altura ok` nos outros casos.",
            "codigo_inicial": "h = 0.45\nif h < 0.50\nprint(\"Altura pequena\")\nelse:\n    print(\"Altura ok\")\n",
            "testes": [{"tipo": "trocar", "valores": {"h": 0.45}, "testes": [{"tipo": "saida_igual", "texto": "Altura pequena"}]},
                       {"tipo": "trocar", "valores": {"h": 0.60}, "testes": [{"tipo": "saida_igual", "texto": "Altura ok"}]}],
            "dicas": ["Rode e leia a explicação: ela aponta o primeiro erro. Depois aparece o segundo."],
        },
        {
            "id": "m06_e05", "tipo": "prever", "nivel": 1,
            "titulo": "Qual caminho?",
            "enunciado": "O que aparece na tela?",
            "codigo": "x = 7\nif x > 10:\n    print(\"A\")\nelif x > 5:\n    print(\"B\")\nelse:\n    print(\"C\")\n",
            "porque": "7 > 10 é falso, então testa o elif: 7 > 5 é verdadeiro. Imprime B e pula o resto.",
        },
        {
            "id": "m06_e06", "tipo": "escrever", "nivel": 2,
            "titulo": "Tensão e taxa de uso",
            "enunciado": r"""
Com `sigma` (MPa) e `sigma_adm = 10` (MPa):

1. Imprima `Passa` se `sigma <= sigma_adm`, senão `Não passa`.
2. Na linha de baixo, imprima a taxa de uso em %, sem casas: `Uso: 81%` (para sigma = 8.1).
""",
            "codigo_inicial": "sigma = 8.1        # MPa\nsigma_adm = 10.0   # MPa\n",
            "testes": [{"tipo": "trocar", "valores": {"sigma": 8.1}, "testes": [
                           {"tipo": "saida_contem", "texto": "Passa"}, {"tipo": "saida_nao_contem", "texto": "Não passa"},
                           {"tipo": "saida_contem", "texto": "Uso: 81%"}]},
                       {"tipo": "trocar", "valores": {"sigma": 12.0}, "testes": [
                           {"tipo": "saida_contem", "texto": "Não passa"}, {"tipo": "saida_contem", "texto": "Uso: 120%"}]}],
            "dicas": ["Uso = sigma / sigma_adm × 100.", "O print do uso fica fora do if (sem recuo), porque sempre aparece."],
        },
        {
            "id": "m06_e07", "tipo": "escrever", "nivel": 2,
            "titulo": "Aprovada nas duas verificações",
            "enunciado": r"""
A viga é aprovada se **as duas** forem verdade: `flecha <= L/250` **e** `sigma <= 10`.
Imprima `Viga aprovada` ou `Viga reprovada`.
""",
            "codigo_inicial": "L = 6.0         # m\nflecha = 0.010  # m\nsigma = 8.0     # MPa\n",
            "testes": [{"tipo": "trocar", "valores": {"flecha": 0.010, "sigma": 8.0}, "testes": [{"tipo": "saida_igual", "texto": "Viga aprovada"}]},
                       {"tipo": "trocar", "valores": {"flecha": 0.030, "sigma": 8.0}, "testes": [{"tipo": "saida_igual", "texto": "Viga reprovada"}]},
                       {"tipo": "trocar", "valores": {"flecha": 0.010, "sigma": 12.0}, "testes": [{"tipo": "saida_igual", "texto": "Viga reprovada"}]},
                       {"tipo": "trocar", "valores": {"flecha": 0.030, "sigma": 12.0}, "testes": [{"tipo": "saida_igual", "texto": "Viga reprovada"}]}],
            "dicas": ["Uma condição só, com `and` no meio."],
        },
        {
            "id": "m06_e08", "tipo": "prever", "nivel": 2,
            "titulo": "not, and",
            "enunciado": "O que aparece na tela?",
            "codigo": "print(not (3 > 2 and 1 > 2))\n",
            "porque": "3 > 2 é True, 1 > 2 é False. True and False = False. not False = True.",
        },
        {
            "id": "m06_e09", "tipo": "escrever", "nivel": 3,
            "titulo": "Verificação completa da flecha (roteiro, sessão #7)",
            "enunciado": r"""
Calcule `I = b·h³/12`, `flecha = 5·q·L⁴/(384·E·I)` e `limite = L/250`.
Imprima `OK` se atende ou `NÃO OK - aumente a seção` se não atende.

O treino vai testar também com `h = 0.25`, que **não** passa.
""",
            "codigo_inicial": "q = 15.0     # kN/m\nL = 6.0      # m\nb = 0.20     # m\nh = 0.50     # m\nE = 25e6     # kN/m2\n",
            "testes": [{"tipo": "variavel", "nome": "flecha", "valor": 5 * 15 * 6**4 / (384 * 25e6 * 0.2 * 0.5**3 / 12)},
                       {"tipo": "trocar", "valores": {"h": 0.50}, "testes": [{"tipo": "saida_contem", "texto": "OK"}, {"tipo": "saida_nao_contem", "texto": "NÃO"}]},
                       {"tipo": "trocar", "valores": {"h": 0.25}, "testes": [{"tipo": "saida_contem", "texto": "NÃO OK - aumente a seção"}]}],
            "dicas": ["Parênteses no denominador da flecha!"],
        },
        {
            "id": "m06_e10", "tipo": "escrever", "nivel": 2,
            "titulo": "Esbeltez da viga",
            "enunciado": r"""
Calcule `relacao = L / h` e imprima **só** a classificação:

- maior que 12: `Esbelta`
- de 8 até 12: `Normal`
- menor que 8: `Robusta`
""",
            "codigo_inicial": "L = 6.0   # m\nh = 0.50  # m\n",
            "testes": [{"tipo": "trocar", "valores": {"L": 6.0, "h": 0.5}, "testes": [{"tipo": "saida_igual", "texto": "Normal"}]},
                       {"tipo": "trocar", "valores": {"L": 8.0, "h": 0.5}, "testes": [{"tipo": "saida_igual", "texto": "Esbelta"}]},
                       {"tipo": "trocar", "valores": {"L": 3.0, "h": 0.5}, "testes": [{"tipo": "saida_igual", "texto": "Robusta"}]},
                       {"tipo": "trocar", "valores": {"L": 4.0, "h": 0.5}, "testes": [{"tipo": "saida_igual", "texto": "Normal"}]}],
        },
    ],
    "prova_minutos": 15,
    "prova": [
        {
            "id": "m06_p01", "tipo": "escrever", "nivel": 3,
            "titulo": "Passarela: risco de ressonância",
            "enunciado": r"""
Regra **didática simplificada** para a frequência vertical `f` (Hz) de uma passarela (o passo humano fica perto de 2 Hz).
Imprima **só** a classificação:

- de 1.6 até 2.4 Hz (inclusive): `Risco alto`
- abaixo de 5 Hz (e fora da faixa acima): `Verificar`
- 5 Hz ou mais: `Baixo risco`
""",
            "codigo_inicial": "f = 2.0  # Hz\n",
            "testes": [{"tipo": "trocar", "valores": {"f": 2.0}, "testes": [{"tipo": "saida_igual", "texto": "Risco alto"}]},
                       {"tipo": "trocar", "valores": {"f": 1.6}, "testes": [{"tipo": "saida_igual", "texto": "Risco alto"}]},
                       {"tipo": "trocar", "valores": {"f": 1.0}, "testes": [{"tipo": "saida_igual", "texto": "Verificar"}]},
                       {"tipo": "trocar", "valores": {"f": 3.0}, "testes": [{"tipo": "saida_igual", "texto": "Verificar"}]},
                       {"tipo": "trocar", "valores": {"f": 6.0}, "testes": [{"tipo": "saida_igual", "texto": "Baixo risco"}]}],
        },
        {
            "id": "m06_p02", "tipo": "prever", "nivel": 2,
            "titulo": "Decimais traiçoeiros",
            "enunciado": "O que aparece na tela?",
            "codigo": "x = 0.1 + 0.2\nprint(x == 0.3)\n",
            "porque": "Em binário, 0.1 + 0.2 vira 0.30000000000000004. Por isso não se compara decimais com `==`.",
        },
        {
            "id": "m06_p03", "tipo": "corrigir", "nivel": 2,
            "titulo": "Comparar não é guardar",
            "enunciado": "Deveria imprimir `Igual` quando `n_barras` for 4, e `Diferente` nos outros casos. Corrija.",
            "codigo_inicial": "n_barras = 4\nif n_barras = 4:\n    print(\"Igual\")\nelse:\n    print(\"Diferente\")\n",
            "testes": [{"tipo": "trocar", "valores": {"n_barras": 4}, "testes": [{"tipo": "saida_igual", "texto": "Igual"}]},
                       {"tipo": "trocar", "valores": {"n_barras": 6}, "testes": [{"tipo": "saida_igual", "texto": "Diferente"}]}],
        },
    ],
    "missao": {
        "id": "missao_m06",
        "titulo": "Verificador de viga (flecha + tensão)",
        "arquivo": "semana02/missao_m06_verificacao",
        "entrada": "15\n6\n0.2\n0.5\n",
        "enunciado": r"""
Crie um programa que pergunta, **nesta ordem**, `q` (kN/m), `L` (m), `b` (m) e `h` (m), aceitando vírgula, e:

1. Calcula a flecha (E = 25e6 kN/m²) e compara com L/250.
2. Calcula a tensão σ = M/W em MPa e compara com σ_adm = 10 MPa.
3. Mostra os valores e, no fim, **APROVADA** (se passar nas duas) ou **REPROVADA**.

Crie a pasta `semana02` se ainda não existir.
""",
        "testes": [
            {"tipo": "rodar_com", "entrada": "15\n6\n0.2\n0.5\n", "titulo": "Viga 20x50, q = 15, L = 6 (deve passar)",
             "testes": [{"tipo": "saida_contem", "texto": "APROVADA"}, {"tipo": "saida_nao_contem", "texto": "REPROVADA"}]},
            {"tipo": "rodar_com", "entrada": "15\n6\n0,2\n0,25\n", "titulo": "Viga 20x25 (deve reprovar na tensão)",
             "testes": [{"tipo": "saida_contem", "texto": "REPROVADA"}]},
            {"tipo": "rodar_com", "entrada": "5\n9\n0.2\n0.6\n", "titulo": "Vão 9 m, h = 0,60 (deve passar)",
             "testes": [{"tipo": "saida_contem", "texto": "APROVADA"}, {"tipo": "saida_nao_contem", "texto": "REPROVADA"}]},
        ],
        "dicas": ["Use exatamente as palavras APROVADA e REPROVADA, em maiúsculas.", "A viga só é aprovada se passar nas duas: use `and`."],
    },
}
