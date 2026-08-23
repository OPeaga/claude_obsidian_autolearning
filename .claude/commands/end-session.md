# Comando: end-session

Execute o encerramento de sessão do projeto na seguinte ordem:

## Passo 1 — Geração do resumo

Gere um resumo estruturado da sessão com:

```
## O que foi feito
[lista do que foi implementado/resolvido]

## Decisões tomadas
[decisão]: [motivo]

## Aprendizados
[conceito ou descoberta relevante da sessão]

## Pendências
[o que ficou em aberto ou surgiu durante a sessão]
```

## Passo 2 — Salvamento no Obsidian

- Salve o resumo em `.obsidian/01-sessoes/YYYY-MM-DD.md`
- Se houver aprendizados ou correção de erros relevantes, salve também em `.obsidian/02-aprendizado/[tema].md`
- Se houver decisões estruturais (modelagem, arquitetura, regras de negócio), atualize o arquivo correspondente em `.obsidian/00-contexto/`

## Passo 3 — Atualização de pendências

- Leia `.obsidian/03-pendencias/pendencias.md`
- Remova as pendências resolvidas nessa sessão
- Adicione as novas pendências geradas
- Salve o arquivo atualizado

## Passo 4 — Fechamento do SESSION.md

- Preencha o campo `Resultado da sessão` no `SESSION.md` com o resumo gerado
- Salve o arquivo

## Passo 5 — Confirmação final

Exiba:

```
Sessão encerrada.

Resumo salvo em: .obsidian/01-sessoes/[data].md
Pendências atualizadas: [N pendências abertas]

Até a próxima sessão.
```
