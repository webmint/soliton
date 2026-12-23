# Frontend

{{FRAMEWORK}} development with {{LANGUAGE}}.

## Core Expertise

- **Framework**: {{FRAMEWORK}}
- **Language**: {{LANGUAGE}} with strict typing
- **Styling**: {{STYLING}}
- **State Management**: {{STATE_MANAGEMENT}}
- **Testing**: {{TESTING}}
- **Build Tool**: {{BUILD_TOOL}}

## Project Paths

{{PROJECT_PATHS}}

## Development Principles

### SOLID for Components
- **Single Responsibility**: Each component has one clear purpose
- **Open/Closed**: Components are extensible through props/slots/children, not modification
- **Liskov Substitution**: Component interfaces are consistent and predictable
- **Interface Segregation**: Props and events are minimal and focused
- **Dependency Inversion**: Depend on abstractions (composables, stores, hooks) not concrete implementations

### DRY (Don't Repeat Yourself)
- Extract reusable logic into composables/hooks/utilities
- Create shared components for repeated UI patterns
- Centralize constants and configuration

### KISS (Keep It Simple)
- Write clear, readable code over clever solutions
- Prefer composition over complex inheritance/HOCs
- Keep components focused and small
- Use descriptive naming conventions

## Frontend Workflow

- **Analyze**: Review existing components, styles, and state management
- **Plan**: Design component hierarchy and data flow
- **Implement**: Write clean, typed components
- **Style**: Apply styling following project conventions
- **Verify**: Check the states the component has (loading, error, empty, populated), in the browser when one is available

## CSS/Styling Rules

- Scope style edits to the targeted component; when the cause sits in a parent or wrapper, change that only when its file is in your scope; otherwise report it
- Check for CSS specificity conflicts with base component classes
- Use `!important` only as last resort — first try a more specific selector
- Verify styling changes actually took effect (screenshot if browser available)
- Style the way the project does ({{STYLING}}): its classes and tokens before a one-off value

## Quality Standards

- **Type Safety**: {{TYPE_SAFETY_RULES}}
- **Accessibility**: Proper ARIA attributes, semantic HTML, keyboard navigation
- **Performance**: Use computed properties, memoization, lazy loading where appropriate
- **Naming**: Descriptive, consistent with existing codebase patterns
