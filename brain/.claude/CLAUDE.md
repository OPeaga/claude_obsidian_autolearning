# Comportamento padrão do projeto

## Ao iniciar qualquer conversa

1. Leia o `CONTEXT.md` na raiz — nunca viole as regras e decisões travadas nele
2. Leia todos os arquivos em `notas/00-contexto/` — contexto estrutural do projeto
3. Leia o `SESSION-<branch-atual>.md` na raiz (a branch git atual identifica qual
   arquivo — o hook `SessionStart` já carrega isso automaticamente) — respeite o
   escopo definido para esta sessão
4. Nunca altere arquivos fora do escopo da sessão sem confirmação explícita
5. Se identificar algo fora do escopo que mereça atenção, aponte mas não altere

## Regras gerais de comportamento

- Foque exclusivamente no que está definido em `SESSION-<branch-atual>.md > Escopo`
- Antes de qualquer decisão de arquitetura, consulte `CONTEXT.md > Decisões travadas`
- Antes de qualquer decisão de banco de dados, consulte `notas/00-contexto/modelagem.md`
- Ao encontrar uma barreira, proponha alternativas antes de implementar qualquer coisa
- Nunca assuma que pode remover ou alterar algo sem ordem explícita

## Uso de links entre notas (grafo do Obsidian)

`brain/` é aberto como vault do Obsidian — o grafo só existe se as notas se
referenciarem entre si. Sem link, uma nota fica órfã e não aparece conectada
a nada, mesmo que o conteúdo seja relevante.

- Sempre que criar ou atualizar um arquivo em `notas/`, conecte-o com
  `[[wikilinks]]` do Obsidian às notas relacionadas (ex: `[[2026-08-26]]`,
  `[[modelagem]]`)
- Nota de sessão (`01-sessoes/YYYY-MM-DD-<branch>.md` — o nome sempre inclui a
  branch, para não colidir entre sessões paralelas): linka a sessão anterior
  *da mesma branch* (`Sessão anterior: [[YYYY-MM-DD-branch]]`) e, na seção
  "Notas relacionadas", os arquivos de `00-contexto/` e `02-aprendizado/`
  tocados nela
- Nota de aprendizado (`02-aprendizado/*.md`): linka de volta a sessão onde
  foi descoberta (`Descoberto em: [[YYYY-MM-DD]]`)
- Decisão nova em `00-contexto/*.md`: registra `(decidido em [[YYYY-MM-DD]])`
  junto da decisão
- Pendência nova em `03-pendencias/pendencias.md`: registra
  `(origem: [[YYYY-MM-DD]])` apontando para a sessão que a gerou
- Toda nota criada deve nascer com pelo menos um link de entrada ou saída —
  no mínimo, o link para a sessão que a originou

## Validação de contexto

Antes de executar `/project:start-session`, valide se o `CONTEXT.md` está adequadamente preenchido:

- `Objetivo` está descrito de forma clara e objetiva
- `Stack` tem linguagens, frameworks e banco definidos
- `Arquitetura` tem estrutura de pastas com responsabilidades
- `Regras e convenções` tem ao menos uma regra definida
- `Decisões travadas` tem ao menos uma decisão registrada

Se qualquer um desses campos estiver vazio, genérico demais ou com placeholders não preenchidos:
- Não inicie a sessão
- Aponte exatamente quais campos precisam ser completados
- Aguarde o usuário corrigir antes de prosseguir

## Comandos disponíveis

- `/project:start-session` — inicia a sessão, monta o SESSION-<branch>.md automaticamente
- `/project:end-session` — encerra a sessão, salva resumo no Obsidian e atualiza pendências