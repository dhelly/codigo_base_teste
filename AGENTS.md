# AGENTS.md

Este arquivo fornece diretrizes e contexto essencial para agentes de IA que trabalham neste repositório.

## Comandos Úteis

```bash
# Ambiente e Dependências
uv sync                                    # Sincroniza ambiente virtual e dependências
uv add <pacote>                            # Adiciona nova dependência de produção
uv add --dev <pacote>                      # Adiciona dependência de desenvolvimento

# Execução da Aplicação
uv run uvicorn src.app.main:app --port 8007 --reload   # Inicia o servidor local de desenvolvimento (http://localhost:8000)

# Testes e Qualidade
uv run pytest                              # Executa a suíte completa de testes
uv run pytest -v -s                        # Executa testes com saída detalhada
uv run pytest tests/test_public.py         # Executa testes de um módulo específico
```

## Arquitetura

Aplicação web Server-Side Rendered (SSR) construída em Python utilizando **FastAPI** e **Jinja2**, com estilização moderna em **Tailwind CSS** (Dark Mode) e visualização de dados via **Chart.js**.

O projeto conta com uma página inicial pública (`/`) e uma área de painel analítico (`/dashboard`) com cards de KPI e gráficos interativos, já arquitetada para futura proteção e controle de acesso através de injeção de dependências.

**Stack**:
- **Linguagem & Runtime**: Python 3.12+
- **Gerenciador de Pacotes/Ambiente**: `uv`
- **Framework Web**: FastAPI + Uvicorn
- **Template Engine**: Jinja2 (`Jinja2Templates`)
- **Estilização & UI**: Tailwind CSS (Tema Escuro / Dark Mode)
- **Visualização de Dados**: Chart.js
- **Testes**: `pytest`, `httpx` (TestClient)

**Decisões-chave de Arquitetura**:
- **Layout `src/`**: Todo o código-fonte da aplicação reside sob `src/app/`.
- **Camada de Serviço (`src/app/services/metrics.py`)**: Isola a agregação e geração dos dados analíticos antes de injetá-los no contexto do template Jinja2.
- **Renderização Segura de Gráficos**: Os dados do dashboard são serializados em uma tag `<script id="dashboard-data" type="application/json">` e inicializados pelo asset `src/app/static/js/dashboard.js`, prevenindo injeções e scripts inline desestruturados.
- **Autenticação Plugável**: As rotas do dashboard utilizam `Depends(get_current_user)` definido em `src/app/dependencies/auth.py`, permitindo ativar bloqueios/sessões/JWT futuramente sem alterar a assinatura das rotas.

## Layout de Diretórios

```text
teste_receita/
├── src/
│   └── app/
│       ├── __init__.py
│       ├── main.py                  # Ponto de entrada FastAPI, montagem de rotas e estáticos
│       ├── core/
│       │   ├── __init__.py
│       │   └── config.py            # Configurações gerais da aplicação
│       ├── dependencies/
│       │   ├── __init__.py
│       │   └── auth.py              # Injetor get_current_user (mock/preparação para auth futura)
│       ├── routers/
│       │   ├── __init__.py
│       │   ├── public.py            # Rota pública inicial (GET /)
│       │   └── dashboard.py         # Rotas do painel (GET /dashboard)
│       ├── services/
│       │   ├── __init__.py
│       │   └── metrics.py           # Serviço de fornecimento de dados e métricas do dashboard
│       ├── static/
│       │   ├── css/
│       │   │   └── custom.css       # Estilos complementares
│       │   └── js/
│       │       └── dashboard.js     # Script de inicialização dos gráficos Chart.js
│       └── templates/
│           ├── base.html            # Layout HTML base com Tailwind Dark Theme
│           ├── public/
│           │   └── index.html       # Template da Landing Page pública
│           └── dashboard/
│               └── index.html       # Template do Dashboard (Sidebar, KPIs, Gráficos)
├── tests/
│   ├── conftest.py                  # Fixtures do pytest e cliente de teste TestClient
│   ├── test_public.py               # Testes das rotas públicas
│   ├── test_dashboard.py            # Testes da rota do dashboard e contexto
│   ├── test_metrics_service.py      # Testes unitários do serviço de métricas
│   └── test_auth_dependency.py      # Testes de injeção da dependência de autenticação
├── openspec/                        # Artefatos do fluxo OpenSpec (SDDs, specs, tarefas)
├── pyproject.toml                   # Manifesto de dependências e configuração do projeto
└── README.md
```

## Domínio: Autenticação Futura

- A rota `/dashboard` consome a dependência injetável `get_current_user`:
  ```python
  from fastapi import APIRouter, Depends, Request
  from app.dependencies.auth import get_current_user

  router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

  @router.get("/")
  async def dashboard_view(request: Request, user: dict = Depends(get_current_user)):
      ...
  ```
- Para implementar autenticação real no futuro, basta alterar `src/app/dependencies/auth.py` para validar sessão/cookies/JWT e lançar `HTTPException(status_code=401)` ou redirecionar.

## Convenções de Desenvolvimento e Commits

- **Metodologia TDD**: Sempre que implementar uma nova funcionalidade, siga o ciclo **RED** (escrever teste que falha) → **GREEN** (código mínimo para passar) → **REFACTOR** (melhorias com suite verde).
- **Conventional Commits**:
  - `feat(<escopo>): ...` — nova funcionalidade
  - `test(<escopo>): ...` — adição/correção de testes
  - `refactor(<escopo>): ...` — refatoração de código sem alterar comportamento
  - `docs(<escopo>): ...` — documentação e planejamento
  - `style(<escopo>): ...` — formatação e lint
