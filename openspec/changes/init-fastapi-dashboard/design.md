## Context

O projeto requer a criação de uma aplicação web em Python com FastAPI, Jinja2 e Tailwind CSS, onde todo o código-fonte principal reside sob a pasta `src/`. A aplicação deve dispor de uma página pública (`/`) e uma área de dashboard analítico (`/dashboard`) com métricas e gráficos interativos, já arquitetada para receber controle de autenticação no futuro.

## Goals / Non-Goals

**Goals:**
- Estruturar a aplicação seguindo o layout padrão `src/app/`.
- Configurar o gerenciamento de dependências e ambiente virtual com `uv`.
- Configurar Jinja2Templates e arquivos estáticos (CSS, JS).
- Implementar a página pública (`/`) com layout responsivo em Tailwind CSS (Dark Mode) e chamada para o dashboard.
- Implementar o Dashboard (`/dashboard`) com KPI cards, gráficos interativos via Chart.js alimentados por `src/app/services/metrics.py` e tabela de atividades recentes.
- Estabelecer a dependência injetável `get_current_user` em `src/app/dependencies/auth.py`.
- Fornecer suite de testes automatizados com `pytest` e `httpx` (TestClient).

**Non-Goals:**
- Implementação de persistência em banco de dados relacional nesta fase (dados serão servidos via modelos/estruturas mock).
- Implementação completa de tela de login e fluxo JWT/OAuth nesta fase (será objeto de uma mudança posterior).

## Decisions

### 1. Estrutura de Diretórios em `src/`
- **Decisão**: Organizar a aplicação dentro de `src/app/` (`routers/`, `services/`, `dependencies/`, `templates/`, `static/`).
- **Alternativas consideradas**: Código na raiz do repositório (`app/`).
- **Justificativa**: O layout `src/` evita problemas de importação cruzada e segue as melhores práticas de empacotamento Python.

### 2. Camada de Serviço de Métricas (`src/app/services/metrics.py`)
- **Decisão**: Isolar a geração de dados mock e formatação de métricas em um serviço Python dedicado.
- **Alternativas consideradas**: Dicionários inline nos controladores ou API REST separada com fetch client-side.
- **Justificativa**: Garante desacoplamento de responsabilidades e facilita transição futura para queries em banco de dados sem alterar rotas e templates.

### 3. Renderização de Gráficos e Estilos
- **Decisão**: Tailwind CSS com tema escuro moderno (paleta Slate/Zinc com realces Indigo/Violet). Os dados do dashboard são serializados de forma segura em uma tag `<script id="dashboard-data" type="application/json">` e lidos pelo arquivo `src/app/static/js/dashboard.js` para inicialização dos gráficos Chart.js.
- **Alternativas consideradas**: Scripts JS inline com Jinja2 interpolation ou passagem via `data-*` attributes.
- **Justificativa**: Evita problemas de escaping, reforça a segurança contra injeção e mantém separação limpa entre template e comportamento JS.

### 4. Mecanismo de Proteção Futura
- **Decisão**: Criar a dependência `get_current_user` em `src/app/dependencies/auth.py` e injetá-la nas rotas do dashboard via `Depends(get_current_user)`.
- **Alternativas consideradas**: Middlewares globais por prefixo de URL.
- **Justificativa**: `Depends` é a forma canônica e mais testável do FastAPI para gerenciar autenticação e autorização por endpoint ou roteador.

## Risks / Trade-offs

- **[Acesso irrestrito inicial ao Dashboard]** → Mitigação: A injeção da dependência `get_current_user` já está posicionada no roteador `/dashboard`, tornando a ativação do bloqueio futuro trivial (apenas atualizar a lógica da dependência para lançar `HTTPException(401)` ou redirecionar).
- **[Dependência de CDN para Tailwind/Chart.js]** → Mitigação: Adequado para desenvolvimento e prototipagem ágil; pode ser empacotado localmente em builds futuros se necessário.
