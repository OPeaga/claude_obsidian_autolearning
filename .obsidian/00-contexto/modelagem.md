## Modelagem de dados

### Entidades
- `psicologos` — cadastro dos profissionais (id, nome, crp, email, telefone, criado_em)
- `pacientes` — cadastro dos pacientes (id, nome, email, telefone, criado_em)
- `horarios` — slots de agenda (id, psicologo_id FK, paciente_id FK nullable, data, hora, disponivel, criado_em)

### Relações
- Psicólogo tem muitos horários (1:N)
- Paciente agenda muitos horários (1:N)
- paciente_id em horarios é nullable — preenchido somente no agendamento

### Regra de negócio
- Horário disponível: disponivel = true e paciente_id = null
- Horário agendado: disponivel = false e paciente_id preenchido