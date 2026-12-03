# SA UniGoiás — Plataforma Acadêmica Inteligente
## Documentação técnica 4.0 WEB | Dezembro de 2026
**Curso:** Engenharia de Software · **Disciplina:** Implantação de Software · **Projeto III/IV**  
**Equipe:** João Vítor Prudente Leite — Gerente de Projeto; Gabriel Craveiro — Desenvolvedor Líder.

### 1. Visão e decisão de arquitetura
A versão 4.0 WEB conserva os requisitos acadêmicos da revisão de 01/12/2026 e as melhorias funcionais da versão 4.0. Por solicitação do responsável pelo projeto, volta ao padrão de execução direta por `index.html`, sem servidor, instalação, framework, dependência externa de runtime ou banco SQL. A lógica de negócio é organizada em JavaScript e os dados são persistidos em JSON no `localStorage`.

A plataforma é demonstrativa e destinada a dados fictícios. Ela não é um serviço multiusuário, não sincroniza dispositivos e não implementa segurança de produção. Perfis e regras são aplicados pela aplicação no navegador e podem ser burlados por quem altera seu armazenamento ou código. Não há acesso remoto compartilhado. O modelo lógico preserva relacionamentos acadêmicos (não tabelas SQL físicas). A versão relacional 4.0 anterior continua sendo uma alternativa de evolução para implantação real.

**Escopo:** cadastros, ofertas/horários, matrículas, avaliações, notas, frequência, indicadores, alertas, intervenções, materiais, relatórios, auditoria, backup e parâmetros. Quatro perfis: administrador, coordenador, professor e aluno. Fora do escopo: aplicativo nativo, biblioteca, integração institucional, e-mail externo, recuperação de senha por e-mail, sincronização e IA generativa.

### 2. Requisitos funcionais e rastreabilidade
RF01–RF17 preservam a numeração da documentação v2.1; RF18–RF20 representam ampliações. Os números T correspondem aos cenários do arquivo `tests/test_local.cjs`.

| RF | Funcionalidade | Implementação | Evidência |
|---|---|---|---|
| RF01 | Autenticação e perfil | Login local, verificação PBKDF2 e seleção do perfil | T01–02 |
| RF02 | Sessão e logout | sessionStorage, expiração em 8 h, revogação por revisão da conta | T27 |
| RF03 | Cadastro de professor | Usuários com papel docente; vínculo via oferta | T05, interface |
| RF04 | Cadastro de aluno | Conta + CPF válido + matrícula automática; oferta opcional | T16–18 |
| RF05 | Turmas | Criação, edição, inativação e exclusão protegida | T14–15 |
| RF06 | Disciplinas | Catálogo com código único; professor na oferta | T15, T19 |
| RF07 | Dashboard administrativo | KPIs e indicadores recalculados | T01, interface |
| RF08 | Professor consulta alunos | Escopo de ofertas próprias | T05 |
| RF09 | Notas | Matrícula/avaliação; edição e validação de duplicidade | T07–10 |
| RF10 | Frequência | Matrícula/aula; presença ou ausência | T11–13 |
| RF11 | Média e frequência | Ponderada por avaliação; percentual de chamadas | T01, T07, T13, T18 |
| RF12 | Alertas | Limites editáveis e risco combinado | T01, T18, T22 |
| RF13 | Portal do aluno | Agenda, avaliações, notas, frequência, apoio e perfil | T04, interface |
| RF14 | Relatórios | Filtros, visões individuais e consolidadas, CSV e impressão/PDF | T23, interface |
| RF15 | Auditoria | Até 500 eventos, autor, data, antes/depois; não inviolável | T24 |
| RF16 | Backup JSON | Exportação por administrador, sem sessão | T25 |
| RF17 | Restauração | Importação JSON, reset e recuperação da cópia anterior | T25–26 |
| RF18 | Ofertas e matrículas | Turma, disciplina, docente, período, horário; conflito e vínculo | T17, T19 |
| RF19 | Apoio pedagógico | Materiais e intervenções, prazo e resultado | T20–21 |
| RF20 | Parâmetros e senha | Limites acadêmicos e troca de senha | T22, T27–28 |

### 3. Requisitos não funcionais e regras
- Interface responsiva, rótulos e navegação por teclado; uso em navegador moderno. Abertura de arquivo local depende das políticas do navegador.
- Persistência entre recargas no mesmo navegador e contexto de origem. Se o armazenamento for bloqueado, a aplicação pode operar com armazenamento temporário; exporte backup antes de fechar. Não abrir várias instâncias para editar simultaneamente.
- Validações, perfis e conteúdo dinâmico escapado na interface; senhas derivadas com PBKDF2-HMAC-SHA256, salt de 16 bytes e 260 mil iterações. Web Crypto é preferido; há implementação JavaScript de compatibilidade validada contra a biblioteca nativa. Não equivale à autenticação de servidor.
- Auditoria mantém os 500 eventos mais recentes; backup manual JSON, importação e cópia anterior local. Sem backup automático externo.
- CSV compatível com planilhas (proteção de fórmulas) e impressão/PDF pelo diálogo do navegador. Disponibilidade de 99%, prazo de 3 s, pentest e homologação institucional não comprovados.

**Regras de negócio:**
usuário, e-mail, CPF e matrícula únicos; CPF validado por dígitos; nome da turma e código de disciplina únicos sem distinção de caixa; professor deve ser ativo na oferta; catálogo independente; semestre AAAA.1/AAAA.2; horários não se sobrepõem; intervalos adjacentes são permitidos; matrícula única por aluno/oferta; avaliação única por título/oferta; nota 0–10 com até uma casa decimal e data da avaliação não futura para lançamento; aula não futura; presença única por matrícula/aula; referências de nota/presença precisam da mesma oferta; aluno, conta, matrícula e oferta ativos para lançamento; histórico impede excluir registros pais; conta somente inativa; último administrador ativo protegido; intervenção concluída exige resultado e responsável docente vinculado à oferta; alteração de credencial/conta invalida sessões locais.

**Cálculos:** média parcial = soma(nota × peso) / soma(pesos das avaliações com nota). Exemplo: (5×4 + 4×6)/10 = 4,4. Frequência = presenças ÷ registros ×100. Exemplo: 2/4 = 50%. Ausência de nota ou chamada é indefinida, não zero. Alertas quando média < limite e/ou frequência < limite; quando ambos, três tipos (nota baixa, baixa frequência, risco acadêmico). Histórico inativo continua consultável, mas não gera novo alerta. Dashboard geral utiliza média das médias das matrículas e frequência total por registros; relatórios identificam turma, disciplina e semestre.

### 4. Casos de uso (visão e detalhamento)
Atores: administrador (A), coordenador (C), professor (P), aluno (E). A/C têm acesso acadêmico global; P opera somente ofertas próprias; E consulta somente suas matrículas. A coordenação não cria credenciais, mas pode cadastrar aluno acadêmico usando uma conta previamente criada pelo administrador. A autenticação é precondição dos demais casos; a separação de perfis é lógica local e não uma barreira de segurança contra adulteração do navegador.

```mermaid
flowchart LR
 A[Administrador] --> U1([Autenticar e encerrar sessão])
 C[Coordenador] --> U1
 P[Professor] --> U1
 E[Aluno] --> U1
 A --> U2([Gerenciar contas / backup / parâmetros / auditoria])
 A --> U3([Cadastros, ofertas e matrículas])
 C --> U3
 A --> U4([Avaliações, notas, aulas e frequência])
 C --> U4
 P --> U4
 A --> U5([Alertas, materiais, intervenções e relatórios])
 C --> U5
 P --> U5
 E --> U6([Consultar histórico, agenda e apoio individual])
```

| Caso v2.1 | Ator | Fluxo principal | Exceções / pós-condição |
|---|---|---|---|
| UC01 Autenticar | Todos | Informar credenciais, validar e criar sessão | Credencial inválida/expiração → rejeitar; sessão auditada |
| UC02 Cadastrar professor | A | Criar conta docente em Usuários, vincular em Ofertas | Duplicidade/senha inválida; conta disponível |
| UC03 Cadastrar aluno | A/C | A cria conta+aluno; C vincula conta; registrar CPF, matrícula e turma | CPF/conta duplicados ou inválidos; gravação conjunta da conta e do aluno |
| UC04 Turmas | A/C | Criar, editar, inativar/excluir | Dependências bloqueiam exclusão |
| UC05 Disciplinas | A/C | Criar código/carga, vincular via oferta | Código duplicado/vínculos bloqueiam operação |
| UC06 Dashboard administrativo | A/C | Consultar KPIs, desempenho e alertas | Sem dados, exibir estado vazio/indefinido |
| UC07 Alertas | A/C/P/E | Calcular por matrícula, explicar motivos e sugerir apoio | Sem dados não há alerta; escopo por perfil |
| UC08 Relatório administrativo | A/C | Filtrar visão, gerar CSV/impressão | Sem dados, exibir vazio; exportação auditada |
| UC09 Auditoria/backup | A | Consultar eventos, exportar/importar JSON pela interface | Proibição a outros perfis; sessão revogada após restauração |
| UC10 Alunos e dashboard | P | Consultar alunos e indicadores de ofertas próprias | Não consultar alunos de oferta alheia |
| UC11 Nota | A/C/P | Escolher matrícula e avaliação, validar/gravar/corrigir | Duplicidade, nota inválida, oferta alheia, data futura bloqueadas |
| UC12 Frequência | A/C/P | Criar aula, escolher matrícula, marcar presença/ausência | Duplicidade, aula futura ou de outra oferta bloqueadas |
| UC13 Relatório do professor | P | Selecionar filtros dentro do escopo docente | Sem dados de outras ofertas |
| UC14 Dashboard aluno | E | Consultar indicadores pessoais | Sem dados, exibir traço |
| UC15 Horários | E/P | Consultar grade semanal por semestre | Sem oferta/matrícula, grade vazia |
| UC16 Notas | E | Consultar notas e média ponderada por disciplina | Somente dados próprios pela interface |
| UC17 Frequência | E | Consultar presença, faltas e percentual por disciplina | Sem chamada, sem falta automática |
| UC18 Apoio | E | Consultar alertas, materiais e intervenções próprias | Sem alerta, mostrar situação regular |
| UC19 Logout | Todos | Encerrar sessão local, retornar ao login | Histórico acadêmico preservado |
| UC20 Ofertas | A/C | Associar disciplina, turma, professor, horário e semestre | Conflito e vínculos inválidos bloqueados |
| UC21 Matrículas | A/C | Vincular aluno à oferta; inativar se necessário | Duplicidade e vínculos inativos bloqueados |
| UC22 Intervenções | A/C/P | Definir ação, responsável, prazo e resultado | Conclusão exige resultado |
| UC23 Parâmetros/senha | A / todos para senha própria | Ajustar limites (A); trocar senha atual (todos) | Intervalo/senha inválidos bloqueados |

### 5. Arquitetura e modelo de dados

```mermaid
flowchart LR
 UI[index.html / styles.css] --> APP[app.js: apresentação e interação]
 APP --> DOM[storage.js: regras e persistência]
 DOM --> LS[(localStorage JSON)]
 DOM --> SS[sessionStorage]
 SEED[seed.js: dados fictícios] --> DOM
 DOM --> BACKUP[Exportação/importação JSON]
```
A função assíncrona `SA_LOCAL.api` é uma interface de chamadas internas em JavaScript, não uma API HTTP. As alterações são validadas em uma cópia da base e gravadas após a conclusão da operação. Não há transações ACID de banco relacional nem coordenação entre abas. O objeto persistido possui 12 coleções editáveis, uma coleção de auditoria e um objeto de parâmetros. A sessão fica separada; a cópia anterior tem chave própria. IDs e referências são validados em JavaScript. DER lógico (não físico):

```mermaid
erDiagram
 USERS ||--o| STUDENTS : identidade
 CLASSES o|--o{ STUDENTS : turma_referencia
 USERS ||--o{ OFFERINGS : professor
 CLASSES ||--o{ OFFERINGS : turma
 SUBJECTS ||--o{ OFFERINGS : disciplina
 STUDENTS ||--o{ ENROLLMENTS : aluno
 OFFERINGS ||--o{ ENROLLMENTS : oferta
 OFFERINGS ||--o{ ASSESSMENTS : avalia
 OFFERINGS ||--o{ LESSONS : realiza
 OFFERINGS ||--o{ MATERIALS : disponibiliza
 ENROLLMENTS ||--o{ GRADES : recebe
 ASSESSMENTS ||--o{ GRADES : resultado
 ENROLLMENTS ||--o{ ATTENDANCE : chamada
 LESSONS ||--o{ ATTENDANCE : aula
 ENROLLMENTS ||--o{ INTERVENTIONS : apoio
 USERS ||--o{ INTERVENTIONS : responsavel
 USERS o|--o{ AUDIT : autor
 USERS ||--o{ SESSIONS : sessao_local
```

### 6. Operações internas e segurança
| Operação | Chamada interna |
|---|---|
| Login e sessão | login, me, logout, password |
| Consulta de dados | state |
| Conta e aluno | onboard |
| CRUD | nome da entidade / identificador; POST, PUT, DELETE como convenções internas |
| Relatórios | report, consulta e exportação |
| Parâmetros | settings |
| Recuperação | backup, restore, reset, undo |

As exceções usam códigos internos 400 (validação), 401 (sessão/credencial), 403 (permissão), 404 (registro), 409 (conflito). Não são respostas HTTP. Os registros de backup não incluem sessão. Backups contêm os hashes de credenciais e dados acadêmicos; mantenha-os protegidos. A restauração verifica formato, referências, duplicidades e campos principais; não equivale a uma validação forense ou restauração segura de arquivo não confiável. Use somente backups próprios. Um backup novo não é compatível diretamente com JSON legado 2.1 ou SQLite da versão servidor.

### 7. Testes e critérios de aceite
- 28/28 testes automatizados de lógica, persistência simulada e regras em Node.js, incluindo comparação da implementação alternativa PBKDF2 com a biblioteca nativa.
- 62 verificações de interface em Chromium: navegação nos quatro perfis, exportação CSV, edição de nota e reflexo no aluno. Código real da aplicação, DOM real, storage simulado. A política do ambiente bloqueou `file://`; não houve homologação integral da abertura do arquivo direto no ambiente de destino.
- Evidências: `testes_node.txt`, `testes_interface.txt`; testes em `../tests/`. Nenhuma garantia de ausência de defeitos. Execute o roteiro do README no navegador do computador de apresentação.

### 8. Implantação e evolução
Para produção: recuperar backend, banco relacional central, autenticação e autorização no servidor, HTTPS, políticas LGPD, backup externo, monitoramento, testes de carga e segurança e aceite institucional. Para demonstração, a aplicação estática pode ser publicada como um site estático (por exemplo, GitHub Pages), porém cada navegador manterá sua própria base. Nenhuma publicação/push foi efetuado.

### 9. Referências
- Documentação Completa v2.1, 01/12/2026 (RF, UC, DER e aceite).
- Dossiê 3.0, 01/10/2026, e apresentação 3.0 (evolução acadêmica e técnica).
- Repositório de referência: https://github.com/ojoaao10/Projeto-III.
- Código 4.0 WEB: index.html, styles.css, app.js, storage.js e seed.js. Esta é uma adaptação do pacote 4.0 anterior, não uma alteração direta no GitHub.
