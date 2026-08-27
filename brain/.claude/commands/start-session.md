# Comando: start-session

Execute o início de sessão do projeto na seguinte ordem:

## Passo 1 — Leitura de contexto

- Detecte a branch git atual (`git rev-parse --abbrev-ref HEAD`, a partir de `brain/`)
  e monte o nome do arquivo de sessão desta branch: `SESSION-<branch-sanitizada>.md`
  (troque `/` e outros caracteres inválidos por `-`)
- Leia o `CONTEXT.md` na raiz de `brain/`
- Leia todos os arquivos em `brain/notas/00-contexto/`
- Leia o `SESSION-<branch>.md` atual em `brain/`, se existir, e extraia o conteúdo de
  `Resultado da sessão`; se não existir, é a primeira sessão desta branch — não há
  estado anterior
- Leia todos os arquivos em `brain/notas/03-pendencias/`
- Leia os títulos de `brain/notas/01-sessoes/*-<branch>.md` (mesma branch) e identifique
  o arquivo mais recente (sessão anterior desta linha de trabalho)
- Leia os títulos de `brain/notas/02-aprendizado/` para identificar notas relevantes ao pedido do usuário

## Passo 2 — Montagem do novo SESSION-<branch>.md

Gere um novo `SESSION-<branch>.md` em `brain/` com:

- Data de hoje no título (formato: YYYY-MM-DD)
- Campo `Estado anterior` preenchido com o `Resultado da sessão` anterior (desta mesma branch)
- Campo `Contexto extra` preenchido com as pendências encontradas em `03-pendencias/`
- Campo `Notas relacionadas` com wikilinks: `Sessão anterior: [[YYYY-MM-DD-branch]]` (a mais
  recente em `01-sessoes/` desta branch, se existir) e qualquer nota de `02-aprendizado/` que
  pareça relevante ao pedido do usuário
- Campos `Tipo`, `Escopo`, `Arquivos envolvidos`, `Fora de escopo` e `Entregável` em branco
- Campo `Resultado da sessão` em branco

## Passo 3 — Confirmação do escopo

Após salvar o SESSION-<branch>.md, exiba:

Sessão iniciada em [data].

Estado anterior carregado.
Pendências carregadas: [N itens]

Qual o tipo e escopo da sessão de hoje?

Tipos disponíveis:

[estrutura] — setup, migrations, configuração base
[feature] — implementação de funcionalidade nova
[bug] — correção de erro específico
[revisão] — análise sem alteração de código
[refactor] — melhoria de código existente sem nova feature

(Informe o tipo + objetivo + arquivos envolvidos + o que NÃO tocar + entregável esperado)

## Passo 4 — Preenchimento final

Com a resposta do usuário, preencha os campos em branco do `SESSION-<branch>.md` e salve em `brain/`.
Confirme: "Pronto. Pode começar."
