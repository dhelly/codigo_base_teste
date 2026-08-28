## ADDED Requirements

### Requirement: Public Landing Page
The system SHALL render a public landing page at the root route (`/`) without requiring authentication.

#### Scenario: User visits root URL
- **WHEN** an unauthenticated or authenticated user accesses the root route (`GET /`)
- **THEN** the system SHALL return HTTP status 200 and render the public landing page template styled with Tailwind CSS.

### Requirement: Public Navigation and Call-to-Action
The public landing page SHALL include navigation links, presentation hero section, and a call-to-action button leading to the dashboard.

#### Scenario: User navigates to dashboard from landing page
- **WHEN** user clicks on the "Acessar Dashboard" call-to-action button or navigation link
- **THEN** the browser SHALL navigate to the `/dashboard` route.
