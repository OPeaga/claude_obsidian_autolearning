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

Preencha `brain/CONTEXT.md` uma única vez no início do projeto.
Só volte nele se mudar algo estrutural (stack, arquitetura, regra travada).

### 3. Abrir o Claude Code dentro de brain/ e iniciar a sessão

```bash
cd brain/
```

/project:start-session

Responda o tipo e escopo quando solicitado. Pode começar.

### 4. Ao final de cada sessão

/project:end-session

O resumo é salvo automaticamente no Obsidian e as pendências são atualizadas.

---

## Estrutura

projeto/
├── brain/
│ ├── .claude/
│ │ ├── CLAUDE.md # comportamento automático
│ │ └── commands/
│ │ ├── start-session.md # /project:start-session
│ │ └── end-session.md # /project:end-session
│ ├── .obsidian/
│ │ ├── 00-contexto/ # decisões estruturais
│ │ ├── 01-sessoes/ # resumos de cada sessão
│ │ ├── 02-aprendizado/ # conceitos estudados
│ │ └── 03-pendencias/ # pendencias.md
│ ├── CONTEXT.md # estático — contexto geral
│ └── SESSION.md # dinâmico — atualizado por sessão
├── code/
│ └── src/ # código fonte
├── .gitignore
└── README.md

---

## Fluxo resumido

cd brain/
/project:start-session
→ informa tipo e escopo
→ trabalha em code/
/project:end-session
→ fecha
