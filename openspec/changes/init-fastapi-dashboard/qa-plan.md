## Capability: public-portal

### Test: CRITICAL - Render Landing Page
**Traces**: `specs/public-portal/spec.md` → Requirement: Public Landing Page
- **GIVEN** a running FastAPI server
- **WHEN** client sends a GET request to `/`
- **THEN** response status SHALL be 200 and the returned HTML contains the public landing page elements and Tailwind CSS link.

### Test: Navigation Link to Dashboard
**Traces**: `specs/public-portal/spec.md` → Requirement: Public Navigation and Call-to-Action
- **GIVEN** the public landing page rendered
- **WHEN** inspecting the call-to-action button or navigation link
- **THEN** the target href SHALL point to `/dashboard`.

### Test: EDGE - Invalid subpath on public route
**Traces**: `specs/public-portal/spec.md` → (edge case)
- **GIVEN** a running FastAPI server
- **WHEN** client sends a GET request to `/non-existent-public-path`
- **THEN** response status SHALL be 404 Not Found.

## Capability: metrics-dashboard

### Test: CRITICAL - Render Dashboard Overview
**Traces**: `specs/metrics-dashboard/spec.md` → Requirement: Metrics Dashboard Overview Page
- **GIVEN** a running FastAPI server
- **WHEN** client sends a GET request to `/dashboard`
- **THEN** response status SHALL be 200, returning the dark theme dashboard layout containing KPI cards, Chart.js container canvas, the `#dashboard-data` JSON tag, and recent activity records.

### Test: Metrics Service Isolation
**Traces**: `specs/metrics-dashboard/spec.md` → Requirement: Metrics Service Isolation
- **GIVEN** `src/app/services/metrics.py`
- **WHEN** `get_dashboard_metrics()` is called
- **THEN** it returns structured dictionaries with KPI totals, revenue series, and category breakdown.

### Test: Auth Dependency Injected
**Traces**: `specs/metrics-dashboard/spec.md` → Requirement: Pluggable Authentication Dependency
- **GIVEN** the `get_current_user` dependency in `src/app/dependencies/auth.py`
- **WHEN** `/dashboard` endpoint executes
- **THEN** the endpoint receives user context and passes `user` into the template context.

### Test: EDGE - Overridden auth dependency in testing
**Traces**: `specs/metrics-dashboard/spec.md` → (edge case)
- **GIVEN** FastAPI app dependency override on `get_current_user`
- **WHEN** client requests `/dashboard` with custom user mock
- **THEN** response status is 200 and renders customized user data.

## Edge Cases

- Acesso a arquivos estáticos inexistentes em `/static/*` deve retornar 404 tratado.
- Validação de que a tag `<script id="dashboard-data" type="application/json">` contém JSON válido.
- Respostas HTML devem possuir `Content-Type: text/html; charset=utf-8`.

## Integration Points

- Integração entre `src/app/main.py` e os roteadores `public.py` e `dashboard.py`.
- Montagem correta dos arquivos estáticos (`static/js/dashboard.js`) e templates Jinja2 sob `src/app/`.

## Review Notes

- Nenhuma ambiguidade ou especificação não-testável detectada.
