## Why

A criação deste projeto visa estabelecer uma fundação moderna, robusta e modular em Python utilizando FastAPI, Jinja2 e Tailwind CSS. O objetivo é fornecer uma página pública de apresentação e uma área de dashboard analítico com métricas e gráficos interativos, com estrutura já preparada em `src/` para proteção futura via autenticação sem necessidade de refatoração do roteamento.

## What Changes

- Inicialização do projeto Python gerenciado via `uv` com estrutura organizada no diretório `src/`.
- Configuração do FastAPI com renderização de templates Jinja2 e suporte a arquivos estáticos.
- Integração do Tailwind CSS para estilização moderna e responsiva.
- Implementação de página pública (`/`) com apresentação institucional e chamadas para ação.
- Implementação do Dashboard de métricas e gráficos (`/dashboard`) com visualização dinâmica via Chart.js.
- Criação de dependência de autenticação plugável (`src/app/dependencies/auth.py`) preparando o dashboard para controle de acesso futuro.
- Configuração de testes automatizados com pytest e TestClient.

## Capabilities

### New Capabilities
- `public-portal`: Rota e template da página pública inicial com navegação, hero section e chamada para acesso ao dashboard.
- `metrics-dashboard`: Rotas, dependência de autenticação mock e templates do painel de controle com cards de KPI, gráficos interativos e tabela de atividades.

### Modified Capabilities
<!-- Nenhuma capacidade existente modificada -->

## Impact

- Novos módulos de aplicação e templates no diretório `src/app/`.
- Dependências gerenciadas via `pyproject.toml` (uv): `fastapi`, `uvicorn`, `jinja2`, `python-multipart`, `pytest`, `httpx`.
- Nova suíte de testes em `tests/`.
