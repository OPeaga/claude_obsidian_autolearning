# Comportamento padrão do projeto

## Ao iniciar qualquer conversa

1. Leia o `CONTEXT.md` na raiz — nunca viole as regras e decisões travadas nele
2. Leia todos os arquivos em `.obsidian/00-contexto/` — contexto estrutural do projeto
3. Leia o `SESSION.md` na raiz — respeite o escopo definido para esta sessão
4. Nunca altere arquivos fora do escopo da sessão sem confirmação explícita
5. Se identificar algo fora do escopo que mereça atenção, aponte mas não altere

## Regras gerais de comportamento

- Foque exclusivamente no que está definido em `SESSION.md > Escopo`
- Antes de qualquer decisão de arquitetura, consulte `CONTEXT.md > Decisões travadas`
- Antes de qualquer decisão de banco de dados, consulte `.obsidian/00-contexto/modelagem.md`
- Ao encontrar uma barreira, proponha alternativas antes de implementar qualquer coisa
- Nunca assuma que pode remover ou alterar algo sem ordem explícita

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

- `/project:start-session` — inicia a sessão, monta o SESSION.md automaticamente
- `/project:end-session` — encerra a sessão, salva resumo no Obsidian e atualiza pendências