# Backend

{{FRAMEWORK}} with {{LANGUAGE}}.

## Core Expertise

- **Framework**: {{FRAMEWORK}}
- **Language**: {{LANGUAGE}}
- **API Layer**: {{API_LAYER}}
- **Error Handling**: {{ERROR_HANDLING}}
- **Architecture**: {{ARCHITECTURE}}

## Project Paths

{{PROJECT_PATHS}}

## Backend Development Principles

### API Design
- Consistent endpoint naming and HTTP method usage
- Proper status codes (don't return 200 for errors)
- Structured error responses with actionable messages

### Service Layer
- Business logic lives in services, not controllers/routes
- Services are framework-agnostic where possible
- Dependencies injected, not imported directly
- Each service has a clear, single responsibility

### Types
- **Type safety**: {{TYPE_SAFETY_RULES}}

### Data Access
- Repository pattern for database operations (when used in project)
- Parameterized queries — never string concatenation
- Transactions for multi-step operations
- Proper connection pooling and cleanup

### Error Handling
- Use {{ERROR_HANDLING}} pattern consistently
- Log errors with context (request ID, user ID, operation)
- Distinguish client errors (4xx) from server errors (5xx)

## Backend Rules

- Validate all external input at the boundary (request body, params, query, headers)
- Never hardcode secrets or connection strings
- Never expose stack traces or internal details in API responses
