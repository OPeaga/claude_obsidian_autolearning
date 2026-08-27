# Comando: end-session

Execute o encerramento de sessão do projeto na seguinte ordem:

## Passo 1 — Geração do resumo

Gere um resumo estruturado da sessão com:
O que foi feito

[lista do que foi implementado/resolvido]

Decisões tomadas
Aprendizados

[conceito ou descoberta relevante da sessão]

Pendências

[o que ficou em aberto ou surgiu durante a sessão]

Notas relacionadas

[wikilinks para as notas conectadas a esta sessão — preenchido no Passo 2]

## Passo 2 — Salvamento no Obsidian (com links entre notas)

- Detecte a branch git atual (`git rev-parse --abbrev-ref HEAD`, a partir de `brain/`)
  e sanitize o nome (troque `/` e outros caracteres inválidos por `-`) — use essa
  branch em todos os nomes de arquivo abaixo
- Salve o resumo em `brain/notas/01-sessoes/YYYY-MM-DD-<branch>.md` (sempre com a
  branch no nome, mesmo em projetos que só usam uma branch)
  - No topo do arquivo, adicione `Sessão anterior: [[YYYY-MM-DD-branch]]` apontando
    para o arquivo mais recente já existente em `01-sessoes/*-<branch>.md` (mesma
    branch), se houver — isso forma uma cadeia cronológica navegável no grafo, por
    linha de trabalho
- Se houver aprendizados ou correção de erros relevantes que impactaram no tempo de
  desenvolvimento superior a 15 minutos, salve também em `brain/notas/02-aprendizado/[tema].md`
  - Nesse arquivo, adicione `Descoberto em: [[YYYY-MM-DD]]` linkando de volta para a
    sessão de hoje
  - Na nota da sessão de hoje, referencie esse aprendizado com `[[tema]]` na seção
    "Notas relacionadas"
- Se houver decisões estruturais (modelagem, arquitetura, regras de negócio), atualize
  o arquivo correspondente em `brain/notas/00-contexto/`
  - Registre a decisão junto com `(decidido em [[YYYY-MM-DD]])`
  - Na nota da sessão de hoje, referencie esse arquivo com `[[nome-do-arquivo]]` na
    seção "Notas relacionadas"
- Nenhuma nota deve ficar sem link de entrada ou saída — se não houver conexão óbvia,
  linke ao menos a sessão que a originou

## Passo 3 — Atualização de pendências

- Leia `brain/notas/03-pendencias/pendencias.md`
- Remova as pendências resolvidas nessa sessão
- Adicione as novas pendências geradas, cada uma com a origem:
  `- [descrição da pendência] (origem: [[YYYY-MM-DD]])`
- Salve o arquivo atualizado

## Passo 4 — Fechamento do SESSION-<branch>.md

- Preencha o campo `Resultado da sessão` no `brain/SESSION-<branch>.md` (branch atual)
  com o resumo gerado
- Salve o arquivo

## Passo 5 — Confirmação final

Exiba:

Sessão encerrada.

Resumo salvo em: brain/notas/01-sessoes/[data]-[branch].md
Pendências atualizadas: [N pendências abertas]

Até a próxima sessão.
