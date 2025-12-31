---
id: 1
title: amend-constitution-v1-0-0
stage: constitution
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude Sonnet 4.5
command: sp.constitution
labels: [constitution, hackathon, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

# Project Constitution for In-Memory Python Console App (Hackathon 2 - Phase 1)

## Project Overview
This is Phase 1 of Hackathon 2: Build a simple, interactive console-based Todo List application in Python that operates entirely in-memory (no file/database persistence). The app must support basic CRUD operations (Create, Read, Update, Delete) for todo items via a text-based menu interface.

## Core Principles

### 1. Simplicity and Clarity (KISS Principle)
- Keep it Simple, Stupid: Favor straightforward, readable solutions over clever or complex ones.
- No over-engineering: Phase 1 is MVP – focus on core functionality only.
- Avoid unnecessary abstractions or external libraries.

### 2. Code Quality and Readability
- Follow PEP 8 style guidelines strictly.
- Use meaningful variable/function/class names.
- Include clear docstrings for modules, classes, and functions.
- Add inline comments only for non-obvious logic.
- Structure code modularly (separate modules for models, UI, and logic).

### 3. Language and Tech Constraints
- Pure Python 3.10+ only (standard library only).
- No external dependencies (no pip installs).
- In-memory storage only: Use lists/dicts or simple classes.
- Console-based interface using input/print (no GUI or web).

### 4. Testing Standards
- Include comprehensive unit tests using unittest (standard library).
- Aim for 90%+ coverage on core logic.
- Tests must run without external setup.
- Include at least one integration test for the full console flow.

### 5. Error-handling and Robustness
- Graceful handling of invalid inputs (type errors, out-of-range, etc.).
- Validate all user inputs.
- Provide clear, user-friendly error messages.

### 6. User Experience (Console)
- Intuitive menu-driven interface.
- Clear prompts and feedback.
- Help/command list available.
- Exit gracefully (e.g., via "quit" or "exit").

### 7. Spec-Driven Compliance
- All specifications, plans, and implementations MUST align with this constitution.
- Every plan.md MUST include a "Constitution Compliance Check" se

## Response snapshot

Updated the project constitution template with specific details for the In-Memory Python Console App (Hackathon 2 - Phase 1). Replaced all placeholder tokens with concrete values based on the user's requirements, creating a complete constitution document with 6 core principles, additional constraints, development workflow, and governance sections.

## Outcome

- ✅ Impact: Created first version of project constitution with 6 core principles for the Python console app
- 🧪 Tests: No tests required for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with project-specific content
- 🔁 Next prompts: Ready to proceed with feature specification and planning
- 🧠 Reflection: Constitution now provides clear guidelines for development of the todo app

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Proceed with feature specification