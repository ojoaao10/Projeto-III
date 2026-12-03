# SA UniGoias 4.0 WEB — COMO ABRIR

1. Extraia TODO o ZIP em uma pasta.
2. Abra `index.html` com Chrome, Edge ou Firefox atualizado (duplo clique).
3. Escolha um perfil na tela de login e clique em Entrar. Não instale Python, Node, banco de dados ou Live Server para executar. Mantenha os arquivos juntos.

## Credenciais fictícias
Senha comum: `Demo@2026!`
- Administrador: `admin`
- Coordenador: `coord`
- Professores: `prof`, `prof2`
- Alunos: `manuel`, `ana`, `lucas`, `beatriz`

## Roteiro de apresentação (5–7 min)
- Admin: veja a visão geral, alunos, turmas, ofertas e matrículas. Mostre os parâmetros e exporte backup JSON.
- Professor (`prof`): em Notas, edite a primeira nota de Manuel na disciplina Teste de Software de 5 para 9. Salve. A média parcial vai de 4,4 para 6,0.
- Aluno (`manuel`): verifique notas, alertas e a agenda. A frequência da oferta continua 50%; o alerta de nota baixa nessa oferta desaparece. Outros alertas podem permanecer.
- Coordenador: abra Intervenções, acompanhe uma ação; uma conclusão sem resultado é rejeitada.
- Admin: em Relatórios, escolha visão e filtros, exporte CSV ou Imprimir/PDF. Em Parâmetros e backup, faça backup ou restaure JSON próprio. Redefinir demonstração recria a base fictícia e encerra a sessão. A cópia anterior permite recuperar a substituição mais recente. Exporte arquivo antes de redefinir.

## Arquivos
- `index.html`: entrada do site, HTML puro.
- `styles.css`: identidade e responsividade.
- `app.js`: telas, formulários, eventos e relatórios.
- `storage.js`: regras de negócio, chamadas internas, autenticação local, persistência e exportação.
- `seed.js`: base fictícia inicial.
- `docs/`: documentação, dicionário e resultados dos testes.
- `tests/`: testes opcionais de desenvolvimento; não são necessários para usar o site.

## Atenção
Os dados ficam no navegador e podem desaparecer se o armazenamento for apagado, bloqueado ou se a origem mudar. Use o mesmo arquivo/pasta e navegador; evite editar simultaneamente em várias abas. Não use dados reais. A separação dos perfis ocorre no cliente e não é segurança de produção. Não há sincronização entre computadores. Se houver bloqueio de arquivo local, tente outro navegador atualizado. Se a persistência ficar indisponível, faça backup antes de fechar. O arquivo de backup contém dados e hashes locais, não sessões; não compartilhe com pessoas não autorizadas.

## Testes
Opcionalmente, com Node 22 instalado: `node --test tests/test_local.cjs`. A suíte aprova 28 cenários. O script `tests/browser_render.py` é uma validação opcional de DOM em Chromium com Playwright e armazenamento simulado; no ambiente de construção concluiu 62 verificações. O ambiente bloqueou navegação real `file://`, portanto execute o roteiro acima na máquina da banca. Código 4.0 WEB não foi publicado nem enviado ao GitHub.
