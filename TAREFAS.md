# Tarefas · Issue #1: registrar uma vaga pelo terminal

> **Issue no GitHub:** https://github.com/SoulHiro/rastreador-vagas/issues/1
> **Arquivo que você vai editar:** `src/rastreador_vagas/__init__.py` (dentro da função `main()`)
> **Para testar:** `uv run vagas`
> **Para experimentar algo solto:** `uv run python` (o REPL; `exit()` para sair)

## O objetivo

Rodar `uv run vagas`, responder às perguntas e ver o resumo da vaga numa linha:

```
Empresa: Coda
Cargo: AI Engineer
Link: https://...
Salário: 10000

[enviada] Coda · AI Engineer · R$ 10000
```

## Como trabalhar

1. Faça **uma tarefa por vez**.
2. Rode `uv run vagas` e veja funcionar.
3. Faça o commit daquela tarefa.
4. Marque o `[x]` aqui e passe para a próxima.

Os comandos do commit são sempre os mesmos, só muda a mensagem:

```
git add .
git commit -m "MENSAGEM DA TAREFA"
```

---

## As tarefas

### [ ] 1. Perguntar a empresa e mostrar de volta
- Pergunte o nome da empresa, guarde numa variável e mostre na tela.
- **Pista:** em TS seria `prompt()` + `console.log()`. Em Python: `input()` + `print()`.
- **Commit:** `feat: perguntar a empresa da vaga`

### [ ] 2. Perguntar também cargo, link e salário
- O mesmo passo, para os outros três campos.
- **Commit:** `feat: perguntar cargo, link e salário`

### [ ] 3. Mostrar o resumo com f-string
- Monte a linha `[enviada] Coda · AI Engineer · R$ 10000`.
- O status **não** é perguntado: é sempre `enviada`.
- **Pista:** f-string é a template string do TS (`` `${x}` ``), só que com `f"...{x}..."`.
- **Commit:** `feat: mostrar o resumo da vaga`

### [ ] 4. Salário vazio vira "a combinar"
- Se a pessoa só apertar Enter no salário, o resumo mostra `a combinar` no lugar do valor.
- **Antes de escrever o `if`:** teste no REPL o que `bool("")` e `bool("10000")` devolvem. Em TS `""` é falsy... e em Python?
- **Commit:** `feat: mostrar "a combinar" quando não houver salário`

### [ ] 5. Empresa ou cargo vazios: avisar e encerrar
- Se a empresa ou o cargo vierem vazios, mostre um aviso e pare o programa.
- **Pense:** se a empresa veio vazia, faz sentido continuar perguntando o resto? Onde o aviso deve ficar?
- **Pista:** dentro de uma função, o que faz o programa sair dela mais cedo? (Em TS é a mesma palavra.)
- **Commit:** `feat: validar empresa e cargo obrigatórios`

### [ ] 6. Fechar a issue e publicar
- O último commit (o da tarefa 5) pode fechar a issue sozinho: escreva a mensagem assim:
  ```
  git commit -m "feat: validar empresa e cargo obrigatórios" -m "Closes #1"
  ```
  O segundo `-m` vira o corpo do commit. Quando ele chega ao GitHub, a palavra **Closes #1** fecha a issue automaticamente.
- Envie tudo: `git push`
- Confira no GitHub se a Issue #1 fechou.

### [ ] 7. Lembrar (10 min, sem olhar nada)
- Feche o editor e escreva de memória **3 coisas que aprendeu hoje**.
- Elas viram cartões no Tinteiro.
- Me mande o link do repositório para a revisão.

---

## Pronto quando
- [ ] As 5 tarefas funcionando no `uv run vagas`
- [ ] 5 commits no GitHub, um por tarefa
- [ ] Issue #1 fechada
