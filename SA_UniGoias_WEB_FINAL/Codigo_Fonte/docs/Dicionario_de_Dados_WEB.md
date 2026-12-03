# Dicionário de dados lógico — SA UniGoiás 4.0 WEB
A estrutura é JSON, não SQL. IDs numéricos inteiros, datas ISO AAAA-MM-DD, horários HH:MM e estado 0/1. Referências representam vínculos lógicos verificados pelo código. Campos de texto são strings; valores, pesos, carga e índices de dias são números.

| Coleção/objeto | Campos | Restrições e relações |
|---|---|---|
| users | id, username, name, email, role, active, password_hash, revision | Username e e-mail únicos, papel enum, hash salt:digest, revisão invalida sessão |
| classes | id, name, level, shift, active | Nome único, turno enum |
| students | id, user_id, cpf, registration, birth_date, phone, class_id, active | Usuário, CPF e matrícula únicos; turma de referência opcional; nascimento opcional |
| subjects | id, name, code, hours, active | Código único, carga positiva |
| offerings | id, subject_id, class_id, teacher_id, period, weekday, start_time, end_time, room, active | Oferta única por disciplina/turma/período; docente; dia 0–6 e conflito de horário |
| enrollments | id, student_id, offering_id, active | Par aluno/oferta único |
| assessments | id, offering_id, title, type, date, weight | Título único por oferta; peso maior que 0 até 100; tipo enum |
| grades | id, enrollment_id, assessment_id, value | Matrícula e avaliação da mesma oferta; par único; 0–10, uma casa decimal |
| lessons | id, offering_id, date, start_time, topic | Oferta/data/horário únicos; aula não futura |
| attendance | id, enrollment_id, lesson_id, status | Matrícula/aula da mesma oferta; par único; Presente/Ausente |
| materials | id, offering_id, title, url, description, trigger | Link HTTP/HTTPS opcional, critério Todos/Nota baixa/Baixa frequência |
| interventions | id, enrollment_id, owner_id, action, due_date, status, result | Responsável docente da oferta ou gestão; resultado obrigatório se concluída |
| audit | id, actor_id, created_at, action, entity, record_id, details | Autor/registro opcionais; detalhes JSON serializado; máximo 500 registros |
| settings | id, min_grade, min_attendance | Objeto único id 1; 0–10 e 0–100; valores iniciais 6 e 75 |
| sessão local | id, revision, exp | Identificador da conta, revisão, expiração em milissegundos; separada da base |

**Chaves:** `sa_unigoias_web_v4` (base), `sa_unigoias_web_v4_session` (sessionStorage), `sa_unigoias_web_v4_previous` (cópia anterior). Médias, alertas e linhas de relatório são derivados em tempo de consulta. Backup: objeto com `format`, `created_at` e `tables` (nome mantido como estrutura JSON). Não armazena sessão.
