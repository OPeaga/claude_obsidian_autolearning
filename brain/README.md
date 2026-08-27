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

### 3. Abrir brain/ como vault do Obsidian (opcional, mas recomendado)

Abra a pasta `brain/` no Obsidian ("Open folder as vault"). O Obsidian cria
sua própria pasta `.obsidian/` de configuração ali — as notas do projeto
ficam em `notas/`, que é o que aparece no grafo e no explorador de arquivos.

### 4. Abrir o Claude Code dentro de brain/ e iniciar a sessão

```bash
cd brain/
```

/project:start-session

Responda o tipo e escopo quando solicitado. Pode começar.

### 5. Ao final de cada sessão

/project:end-session

O resumo é salvo automaticamente no Obsidian e as pendências são atualizadas.
Cada nota criada é conectada por `[[wikilinks]]` às notas relacionadas — é
isso que alimenta o grafo do Obsidian (ver `.claude/CLAUDE.md > Uso de links`).

---

## Estrutura

projeto/
├── brain/                    # vault do Obsidian
│ ├── .claude/
│ │ ├── CLAUDE.md # comportamento automático
│ │ ├── settings.json # hooks (SessionStart/SessionEnd)
│ │ ├── hooks/
│ │ └── commands/
│ │ ├── start-session.md # /project:start-session
│ │ └── end-session.md # /project:end-session
│ ├── .obsidian/ # gerado pelo Obsidian — não é conteúdo do vault (gitignored)
│ ├── notas/
│ │ ├── 00-contexto/ # decisões estruturais
│ │ ├── 01-sessoes/ # resumos por sessão (um por branch/dia)
│ │ ├── 02-aprendizado/ # conceitos estudados
│ │ └── 03-pendencias/ # pendencias.md
│ ├── CONTEXT.md # estático — contexto geral
│ └── SESSION-<branch>.md # dinâmico — um por branch git, evita colisão entre sessões paralelas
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
