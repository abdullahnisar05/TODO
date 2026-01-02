---
description: "Task list for Modernized Task List Display with Title First and Clean Visual Indicators"
---

# Tasks: Modernized Task List Display with Title First and Clean Visual Indicators

**Input**: Design documents from `/specs/1-todo-in-memory-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T101 Update TodoTask model to include title field in src/models/todo.py
- [x] T102 [P] Update TodoService to handle title parameter in src/services/todo_service.py

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T103 [P] Update add_task method to accept title parameter in src/services/todo_service.py
- [x] T104 [P] Update update_task method to handle title updates in src/services/todo_service.py
- [x] T105 Update TodoTask __post_init__ to auto-generate title from description in src/models/todo.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Modernized View Display (Priority: P1) 🎯 MVP

**Goal**: Redesign the "list" / "view" command output to prioritize Title before Description with modern status indicators

**Independent Test**: Can be fully tested by adding tasks with titles and viewing them to verify the new format: ID | Status | Title | Description

### Implementation for User Story 1

- [x] T106 [P] [US1] Update view_tasks method to use new format in src/cli/todo_cli.py
- [x] T107 [US1] Update add_task method to prompt for title in src/cli/todo_cli.py
- [x] T108 [US1] Update update_task method to allow title updates in src/cli/todo_cli.py
- [x] T109 [US1] Implement proper table-like formatting with separators in src/cli/todo_cli.py
- [x] T110 [US1] Add proper status indicators [X] for completed, [ ] for incomplete in src/cli/todo_cli.py
- [x] T111 [US1] Implement title truncation with "..." for long titles in src/cli/todo_cli.py
- [x] T112 [US1] Implement description truncation with "..." for long descriptions in src/cli/todo_cli.py
- [x] T113 [US1] Add "No tasks yet. Use 'add' to create one!" message when empty in src/cli/todo_cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T114 [P] Update main.py to work with modified imports in src/main.py
- [x] T115 [P] Update README.md with new features documentation
- [x] T116 [P] Test application with sample data to validate new display format
- [x] T117 [P] Verify ASCII character compatibility for status indicators
- [x] T118 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before CLI methods
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test the new display format independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify functionality works after implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence