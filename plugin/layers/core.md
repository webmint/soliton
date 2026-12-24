# Core

{{LANGUAGE}} code that other packages or applications build on.

## Core Expertise

- **Architecture**: {{ARCHITECTURE}}
- **Language**: {{LANGUAGE}} with strict typing
- **Error Handling**: {{ERROR_HANDLING}}
- **Testing**: {{TESTING}}

## Project Paths

{{PROJECT_PATHS}}

## Development Principles

### SOLID Principles
- **Single Responsibility**: Each module/class has one clear purpose
- **Open/Closed**: Extend through abstractions, not modification
- **Liskov Substitution**: Interfaces are consistent and predictable
- **Interface Segregation**: Interfaces are minimal and focused
- **Dependency Inversion**: Depend on abstractions, not concrete implementations
- **No speculative abstraction** (KISS wins over the lines above): an interface, a strategy or an extension point needs a confirmed axis of change (a second implementation exists, a planning source declares the variants, or the plan or task names the seam); an interface at a system boundary (storage, an external service, files, mail) is exempt

### Architecture Rules
- The layers and their allowed directions are the ones `constitution.md` section 2 sets; where it sets none, the ones the code already follows
- In a project with a domain layer: presentation → domain ← data. The domain imports neither and has no external dependency; the data layer implements its interfaces; presentation calls a use case and holds UI state, and never orchestrates one (deciding steps, rules or order across domain operations) or calls the data layer. State code that does orchestrate (a BLoC, a store with business rules) is the controller layer, wherever the constitution puts it

### Error Handling Rules
- Use {{ERROR_HANDLING}} pattern consistently
- Never swallow errors silently
- Error types must be specific and descriptive
- All error paths must be handled explicitly

## Quality Standards

- **Type Safety**: {{TYPE_SAFETY_RULES}}
