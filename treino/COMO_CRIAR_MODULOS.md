# Como criar um módulo do Treino Python

Instruções para quem for escrever módulos novos (normalmente o Claude, a pedido do Felipe).

## Sobre o aluno

Felipe, formando em Engenharia Civil de Infraestrutura (UNILA), iniciante absoluto em programação, forte em estruturas e matemática.
Meta: engenharia estrutural computacional, gêmeos digitais e monitoramento de pontes e passarelas.
Ensino: português simples, analogias (cozinha, Excel, caixa de ferramentas), exemplos de engenharia (kN e m),
**nunca dar a resposta pronta** (dicas guiam, não resolvem), prever antes de rodar, digitar em vez de colar.

## Arquivo

Um arquivo por módulo em `treino/conteudo/`, nome `mNN_assunto.py` (ex.: `m10_listas.py`), contendo uma variável `MODULO`.
O servidor relê a pasta sozinho. Use strings `r"""..."""` para teoria e código (por causa das barras).

```python
MODULO = {
    "id": "m10",                      # único
    "semana": 3, "semana_titulo": "Listas e NumPy", "ordem": 1,   # ordem dentro da semana
    "titulo": "Listas e dicionários",
    "roteiro": "sessão #13 · qua 30/12",   # opcional
    "resumo": "Uma frase.",
    "teoria": r""" markdown simples """,
    "lab_inicial": "# opcional\n",
    "exercicios": [ ...8 a 10... ],
    "prova_minutos": 15,
    "prova": [ ...2 ou 3 questões exclusivas... ],
    "missao": { ... },
}
```

**Markdown aceito na teoria/enunciados:** `##`/`###`, parágrafos, `**negrito**`, `*itálico*`, `` `código` ``,
blocos ```` ```python ````, listas `-` e `1.`, tabelas `| a | b |` (2ª linha é o separador), citações `>`
(uma citação começando com 🤔 vira caixa roxa de "preveja").

## Exercícios: 3 tipos

```python
# escrever: o aluno escreve o código (codigo_inicial pode ter os dados prontos)
{"id": "m10_e01", "tipo": "escrever", "nivel": 1, "titulo": "...", "enunciado": r"""...""",
 "codigo_inicial": "q = 15.0  # kN/m\n", "entrada": "15\n6\n",   # entrada: só se usar input()
 "testes": [...], "dicas": ["dica 1", "dica 2"]}

# corrigir: igual ao escrever, mas o codigo_inicial tem bug(s)

# prever: o aluno escreve a saída exata do código
{"id": "m10_e02", "tipo": "prever", "nivel": 1, "titulo": "...", "enunciado": "O que aparece na tela?",
 "codigo": "print(2 + 3)\n", "porque": "explicação mostrada depois da tentativa"}
```

`nivel`: 1 a 3 (estrelas). Ids únicos em todo o curso (`mNN_eNN`, `mNN_pNN`, `missao_mNN`).

## Testes disponíveis

| tipo | campos | confere |
|---|---|---|
| `variavel` | `nome`, `valor`, `tol_rel` (1e-4), `mostrar` (True) | valor de uma variável (número, texto, bool, lista) |
| `tipo_var` | `nome`, `tipo_py` (`int`, `float`, `str`, `bool`, `list`, `dict`, `ndarray`) | tipo da variável |
| `saida_contem` / `saida_nao_contem` | `texto` | trecho na saída |
| `saida_igual` | `texto` | saída inteira (ignora espaços no fim) |
| `saida_regex` | `padrao`, `msg` | regex na saída |
| `saida_tem_numero` | `valor`, `tol_rel` (0.01) | algum número da saída ≈ valor (bom para missões, formato livre) |
| `saida_linhas` | `n` ou `min` | número de linhas não vazias |
| `expr` | `expr`, `valor` | resultado de uma expressão com as variáveis do aluno |
| `verdadeiro` | `expr`, `titulo`, `msg` | expressão verdadeira (`__saida__` e `__codigo__` disponíveis) |
| `codigo_contem` / `codigo_nao_contem` / `codigo_regex` | `texto` / `padrao` | como o código foi escrito (ignora comentários) |
| `funcao` | `nome`, `casos`: `[[args], esperado]` ou `{"args", "kwargs", "esperado"}` | função definida pelo aluno |
| `trocar` | `valores` (dict), `testes` (sub-testes), `entrada` opcional | **troca a linha `nome = ...`** do código e roda de novo (evita resposta "decorada") |
| `rodar_com` | `entrada`, `testes` | roda com outra entrada de `input()` |

Todo teste aceita `titulo` (o que é conferido) e `msg` (explicação extra quando falha).

**Boas práticas:** sempre ter pelo menos um `trocar` ou `rodar_com` para não aceitar número digitado direto;
evitar valores no limite exato (`<=` com decimais acumulados); mensagens que apontam o erro sem entregar o código.

## Missão

```python
"missao": {
    "id": "missao_m10", "titulo": "...",
    "arquivo": "semana03/missao_m10_listas",   # sem extensão: aceita .ipynb ou .py
    "entrada": "15\n6\n",                      # opcional
    "enunciado": r"""...""", "testes": [...], "dicas": [...]
}
```

O treino lê o caderno (junta as células de código) ou o `.py` na pasta do repositório e roda os testes.

## Validação antes de entregar

Para cada exercício, escreva uma solução de referência **fora do repositório** e confirme que:
1. a solução passa em todos os testes; 2. o `codigo_inicial` não passa; 3. as saídas dos "prever" estão certas.
Não coloque soluções no repositório do aluno.

## Semanas que faltam (roteiro)

3 Listas, dicionários, NumPy, K·u = F · 4 Gráficos (DEC, DMF, elástica) · 5 Projeto calculadora de viga ·
6 Treliça (Método da Rigidez) · 7 Pórtico, massa, frequências · 8 phyphox e FFT · 9 Modelo substituto (scikit-learn) · 10 Mini gêmeo digital.
Bibliotecas disponíveis no .venv: numpy, matplotlib (sem janela; use `savefig`), pandas, scipy, scikit-learn.
