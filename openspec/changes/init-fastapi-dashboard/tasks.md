## 1. Git Setup e Planejamento

- [ ] 1.1 Criar a branch de funcionalidade (`git checkout -b feat/init-fastapi-dashboard`)
- [ ] 1.2 Fazer commit dos artefatos de planejamento (`git commit -m "docs(planejamento): gerar artefatos para dashboard fastapi e pagina publica em src"`)

## 2. Testes (RED → GREEN)

- [ ] 2.1 Escrever teste para o cenário: Render Landing Page (`GET /`) retornando 200 e layout público em Dark Mode (RED)
- [ ] 2.2 Configurar projeto com `uv`, criar estrutura sob `src/app/` e implementar rota pública `GET /` com Jinja2 e Tailwind CSS (GREEN)
- [ ] 2.3 Commit: `test(public): adiciona teste de renderização da landing page` + `feat(public): cria página inicial pública com tailwind css`

- [ ] 2.4 Escrever teste unitário para o serviço de métricas `src/app/services/metrics.py` (RED)
- [ ] 2.5 Implementar `src/app/services/metrics.py` com estruturas de KPIs, séries temporais e categorias (GREEN)
- [ ] 2.6 Commit: `test(metrics): adiciona testes do serviço de métricas` + `feat(metrics): implementa serviço de geração de dados mock do dashboard`

- [ ] 2.7 Escrever teste para o cenário: Render Dashboard Overview (`GET /dashboard`) retornando 200 com tag `#dashboard-data` e layout (RED)
- [ ] 2.8 Implementar rota `/dashboard`, templates Jinja2 do dashboard com Tailwind Dark Theme e script `src/app/static/js/dashboard.js` integrando Chart.js (GREEN)
- [ ] 2.9 Commit: `test(dashboard): adiciona teste da visão geral do dashboard` + `feat(dashboard): cria painel analítico com métricas e gráficos interativos`

- [ ] 2.10 Escrever teste para o cenário: Injeção de dependência de autenticação `get_current_user` em rotas do dashboard (RED)
- [ ] 2.11 Implementar módulo `src/app/dependencies/auth.py` e plugar via `Depends(get_current_user)` nas rotas do dashboard (GREEN)
- [ ] 2.12 Commit: `test(auth): valida injeção de contexto de usuário` + `feat(auth): adiciona dependência injetável de autenticação para proteção futura`

## 3. Edge Cases e Robustez

- [ ] 3.1 Escrever teste para edge cases: rota inexistente 404, validação de integridade do JSON de dados e override de autenticação (RED)
- [ ] 3.2 Implementar tratamento de rotas não encontradas e garantia de Content-Type adequado (GREEN)
- [ ] 3.3 Commit: `test(app): cobre edge case de rota 404 e override de auth` + `feat(app): adiciona tratamento de rotas não encontradas`

## 4. Refatoração (apenas no GREEN)

- [ ] 4.1 Organizar partials/componentes de templates Jinja2 e refinar estilos Tailwind Dark Mode
- [ ] 4.2 Executar suíte completa de testes (`pytest`)
- [ ] 4.3 Commit: `refactor(views): organiza componentes de templates e refina estilos visuais`

## 5. Validação Final

- [ ] 5.1 Executar verificação de linting e validação de imports
- [ ] 5.2 Rodar suíte completa de testes (`pytest`) com 100% de sucesso
- [ ] 5.3 Commit: `style: ajustes finais de lint e formatação`
