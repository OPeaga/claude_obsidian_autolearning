# Project Template

Frame padrão de desenvolvimento de software com Claude Code + Obsidian.

## Como usar

### 1. Copiar o template
```bash
cp -r project-template/ meu-projeto/
cd meu-projeto/
git init
```

### 2. Preencher o CONTEXT.md
Preencha uma única vez no início do projeto.
Só volte nele se mudar algo estrutural (stack, arquitetura, regra travada).

### 3. Abrir o Claude Code e iniciar a sessão
```
/project:start-session
```
Responda o escopo quando solicitado. Pode começar.

### 4. Ao final de cada sessão
```
/project:end-session
```
O resumo é salvo automaticamente no Obsidian e as pendências são atualizadas.

---

## Estrutura

```
/projeto
  ├── .claude/
  │   ├── CLAUDE.md              # comportamento automático do Claude Code
  │   └── commands/
  │       ├── start-session.md   # /project:start-session
  │       └── end-session.md     # /project:end-session
  ├── .obsidian/
  │   ├── 00-contexto/           # decisões de arquitetura
  │   ├── 01-sessoes/            # resumos de cada sessão
  │   ├── 02-aprendizado/        # conceitos estudados no projeto
  │   └── 03-pendencias/         # pendencias.md — atualizado automaticamente
  ├── src/                       # código fonte
  ├── CONTEXT.md                 # estático — contexto geral do projeto
  ├── SESSION.md                 # dinâmico — atualizado por sessão
  └── README.md
```

---

## Fluxo resumido

```
Abre Claude Code
→ /project:start-session
→ responde o escopo (1 linha)
→ trabalha
→ /project:end-session
→ fecha
```
