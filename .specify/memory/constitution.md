<!-- Sync Impact Report:
Version change: 0.1.0 → 1.0.0
Modified principles: All principles replaced with project-specific content
Added sections: Core Principles (6 principles), Additional Constraints, Development Workflow
Removed sections: Template placeholders
Templates requiring updates: ✅ Updated - All placeholders have been replaced with specific content
Follow-up TODOs: None
-->
# In-Memory Python Console App Constitution

## Core Principles

### 1. Simplicity and Clarity (KISS Principle)
Keep it Simple, Stupid: Favor straightforward, readable solutions over clever or complex ones. No over-engineering: Phase 1 is MVP – focus on core functionality only. Avoid unnecessary abstractions or external libraries.

### 2. Code Quality and Readability
Follow PEP 8 style guidelines strictly. Use meaningful variable/function/class names. Include clear docstrings for modules, classes, and functions. Add inline comments only for non-obvious logic. Structure code modularly (separate modules for models, UI, and logic).

### 3. Language and Tech Constraints
Pure Python 3.10+ only (standard library only). No external dependencies (no pip installs). In-memory storage only: Use lists/dicts or simple classes. Console-based interface using input/print (no GUI or web).

### 4. Testing Standards
Include comprehensive unit tests using unittest (standard library). Aim for 90%+ coverage on core logic. Tests must run without external setup. Include at least one integration test for the full console flow.

### 5. Error-handling and Robustness
Graceful handling of invalid inputs (type errors, out-of-range, etc.). Validate all user inputs. Provide clear, user-friendly error messages.

### 6. User Experience (Console)
Intuitive menu-driven interface. Clear prompts and feedback. Help/command list available. Exit gracefully (e.g., via "quit" or "exit").

## Additional Constraints
All specifications, plans, and implementations MUST align with this constitution. Every plan.md MUST include a "Constitution Compliance Check" section to verify adherence to these principles. The application must operate entirely in-memory with no file/database persistence. Support basic CRUD operations (Create, Read, Update, Delete) for todo items via a text-based menu interface.

## Development Workflow
Follow Spec-Driven Development practices with specifications, plans, and tasks documents. Create Prompt History Records (PHRs) for all significant development activities. Document architecturally significant decisions in Architecture Decision Records (ADRs) when appropriate. Maintain 90%+ test coverage on core logic with comprehensive unit and integration tests.

## Governance
This constitution supersedes all other development practices for this project. All code reviews must verify compliance with these principles. Amendments require documentation, approval, and migration plan. The constitution version follows semantic versioning: MAJOR for backward incompatible changes, MINOR for new principles, PATCH for clarifications.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31