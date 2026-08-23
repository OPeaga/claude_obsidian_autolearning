# Comando: start-session

Execute o início de sessão do projeto na seguinte ordem:

## Passo 1 — Leitura de contexto

- Leia o `CONTEXT.md` na raiz de `brain/`
- Leia todos os arquivos em `brain/.obsidian/00-contexto/`
- Leia o `SESSION.md` atual em `brain/` e extraia o conteúdo de `Resultado da sessão`
- Leia todos os arquivos em `brain/.obsidian/03-pendencias/`

## Passo 2 — Montagem do novo SESSION.md

Gere um novo `SESSION.md` em `brain/` com:

- Data de hoje no título (formato: YYYY-MM-DD)
- Campo `Estado anterior` preenchido com o `Resultado da sessão` anterior
- Campo `Contexto extra` preenchido com as pendências encontradas em `03-pendencias/`
- Campos `Tipo`, `Escopo`, `Arquivos envolvidos`, `Fora de escopo` e `Entregável` em branco
- Campo `Resultado da sessão` em branco

## Passo 3 — Confirmação do escopo

Após salvar o SESSION.md, exiba:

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

Com a resposta do usuário, preencha os campos em branco do `SESSION.md` e salve em `brain/`.
Confirme: "Pronto. Pode começar."
