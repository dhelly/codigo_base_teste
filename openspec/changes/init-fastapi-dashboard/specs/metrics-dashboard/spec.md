## ADDED Requirements

### Requirement: Metrics Dashboard Overview Page
The system SHALL render a dashboard overview page at `/dashboard` featuring KPI metric cards, interactive charts, and recent activity records with a modern dark theme layout.

#### Scenario: User visits dashboard overview
- **WHEN** user requests `GET /dashboard`
- **THEN** the system SHALL return HTTP status 200 and render the dashboard template containing summary KPIs, Chart.js container canvas, a safe JSON data script tag (`#dashboard-data`), and a recent activities table.

### Requirement: Metrics Service Isolation
The system SHALL retrieve dashboard metrics from a dedicated service module (`src/app/services/metrics.py`) before injecting them into the template context.

#### Scenario: Service provides structured metrics
- **WHEN** the dashboard endpoint handles a request
- **THEN** the metrics service SHALL return structured summary metrics (KPIs, time-series chart data, category distributions, recent transactions).

### Requirement: Pluggable Authentication Dependency
The system SHALL route dashboard requests through a dependency (`get_current_user`) in `src/app/dependencies/auth.py` to allow seamless future auth enforcement without route restructure.

#### Scenario: Dashboard route consumes auth dependency
- **WHEN** a request is dispatched to `/dashboard`
- **THEN** the FastAPI route SHALL inject the user context provided by `get_current_user` into the template context.
