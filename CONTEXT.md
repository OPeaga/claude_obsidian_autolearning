# Sistema de Agendamento para Psicólogos

## Projeto
Objetivo: Sistema web para gerenciamento de agenda de psicólogos, permitindo
que pacientes agendem sessões e profissionais gerenciem seus horários e prontuários.
Status: em desenvolvimento

## Stack
- Linguagem(ns): JavaScript / Node.js
- Framework(s): Next.js (frontend + API routes)
- Banco de dados: PostgreSQL
- Ferramentas externas: (a definir — notificações, pagamentos)
- Repositório: [link do GitHub]

## Arquitetura

/src
├── app/ # páginas e rotas Next.js
├── components/ # componentes reutilizáveis
├── services/ # regras de negócio
├── repository/ # acesso ao banco de dados
└── lib/ # utilitários e configurações


## Regras e convenções
- Commits em português no imperativo
- Nomenclatura de funções em camelCase
- Nomenclatura de arquivos em kebab-case
- Nunca alterar estrutura do banco sem criar migration
- Toda função de serviço deve tratar erro antes de retornar

## Decisões travadas
- Separação em camadas (app → service → repository): evita acoplamento direto com o banco
- Next.js como fullstack: reduz complexidade de infraestrutura para o estágio atual do projeto

## Integrações externas
- (nenhuma definida ainda)