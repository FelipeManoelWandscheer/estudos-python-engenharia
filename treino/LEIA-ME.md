# 🏗️ Treino Python · Engenharia

Site de exercícios que roda **só no seu computador**: teoria curta, muitos exercícios com correção automática, revisão espaçada, provas com tempo e missões que você faz no VS Code.

## Como abrir

**Jeito 1 (mais fácil):** no Explorador de Arquivos do Windows, entre em `C:\tcc\github\estudos-python-engenharia\treino` e dê **dois cliques em `INICIAR.bat`**.

**Jeito 2 (pelo VS Code):** menu **Terminal → New Terminal** e digite:

```
.venv\Scripts\python treino\servidor.py
```

O navegador abre sozinho em **http://localhost:8765**. Se não abrir, digite esse endereço no navegador.

✅ Deu certo se aparecer "Olá, Felipe!" com o menu dos módulos à esquerda.
❌ Se a janela preta fechar na hora ou mostrar erro, tire um print e mande para o Claude.

**Para fechar:** feche a janela preta (ou aperte `Ctrl + C` nela). O progresso já está salvo.

## Onde fica o meu progresso

Em `treino/dados/progresso.json`. Ele vai para o GitHub junto com o seu **Commit + Sync** de sempre.
Não precisa abrir nem editar esse arquivo.

## O que tem aqui

| Parte | Para que serve |
|---|---|
| 📖 Teoria | Explicação curta com analogias e exemplos para digitar |
| 🧪 Laboratório | Rascunho para testar os exemplos |
| ✍️ Exercícios | Escrever código, 🔮 prever a saída ou 🔧 corrigir erros. O botão **Verificar** confere e diz onde está o erro |
| 💡 Dicas | Aparecem uma de cada vez. Nunca mostram a resposta pronta |
| 🎯 Missão | No fim do módulo, você cria um caderno ou `.py` de verdade no projeto (VS Code) e o treino confere |
| 📝 Prova | Questões novas e sorteadas, com cronômetro, sem dicas. A nota fica no histórico |
| 🔁 Revisão | Os exercícios que você acertou voltam em 1, 3, 7, 14 e 30 dias, para refazer de memória |

**Atalhos no editor:** `Shift + Enter` roda · `Ctrl + Enter` verifica · `Tab` coloca 4 espaços.
Colar código vem **bloqueado** de propósito (digitar fixa). Dá para liberar em Início → Preferências.

## Como ganhar mais exercícios e módulos

Os módulos ficam em `treino/conteudo/` (um arquivo por módulo, `m01_...py`, `m02_...py`...).
Para criar os módulos das próximas semanas, mande para o Claude:

> "Crie o módulo da semana X do meu Treino Python, seguindo o arquivo `treino/COMO_CRIAR_MODULOS.md`" (e anexe esse arquivo e um módulo pronto como exemplo).

Salve o arquivo novo em `treino/conteudo/` e atualize a página: ele aparece sozinho no menu.

## Arquivos

```
treino/
├── INICIAR.bat              dois cliques para abrir
├── servidor.py              o "garçom": entrega as páginas e guarda o progresso
├── corretor.py              roda o seu código e confere os testes
├── conteudo/                os módulos (teoria + exercícios + provas + missões)
├── web/                     a parte visual (página, cores, editor)
└── dados/progresso.json     seu histórico (criado no primeiro uso)
```

O editor de código usa o CodeMirror 5 (licença MIT, em `web/vendor/`), guardado aqui dentro para funcionar até sem internet.
