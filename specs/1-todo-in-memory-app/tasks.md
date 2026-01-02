---
description: "Task list for Todo In-Memory Python Console App implementation"
---

# Tasks: Todo In-Memory Python Console App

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

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Create src directory structure (src/models/, src/services/, src/cli/)
- [x] T003 [P] Initialize pyproject.toml with project metadata

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create base TodoTask model in src/models/todo.py
- [x] T005 Create TodoService in src/services/todo_service.py
- [x] T006 Create CLI interface in src/cli/todo_cli.py
- [x] T007 Create main application entry point in src/main.py
- [x] T008 Implement error handling infrastructure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add Todo Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list through the console interface

**Independent Test**: Can be fully tested by adding a task through the console and verifying it appears in the list of tasks

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement TodoTask model with validation in src/models/todo.py
- [x] T010 [US1] Implement add_task method in TodoService in src/services/todo_service.py
- [x] T011 [US1] Implement add task functionality in CLI interface in src/cli/todo_cli.py
- [x] T012 [US1] Add user input validation for empty descriptions
- [x] T013 [US1] Integrate add task functionality with main application in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View Todo Tasks (Priority: P2)

**Goal**: Enable users to view all their current todo tasks through the console interface

**Independent Test**: Can be fully tested by adding tasks and then viewing the complete list of tasks

### Implementation for User Story 2

- [x] T014 [P] [US2] Implement get_all_tasks method in TodoService in src/services/todo_service.py
- [x] T015 [US2] Implement view tasks functionality in CLI interface in src/cli/todo_cli.py
- [x] T016 [US2] Implement proper task display formatting with status indicators
- [x] T017 [US2] Integrate view tasks functionality with main application in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P3)

**Goal**: Enable users to mark tasks as complete to track their progress

**Independent Test**: Can be fully tested by marking a task as complete and verifying its status changes in the view

### Implementation for User Story 3

- [x] T018 [P] [US3] Implement mark_complete method in TodoService in src/services/todo_service.py
- [x] T019 [US3] Implement mark complete functionality in CLI interface in src/cli/todo_cli.py
- [x] T020 [US3] Add validation for task ID existence
- [x] T021 [US3] Integrate mark complete functionality with main application in src/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---
## Phase 6: User Story 4 - Update Todo Task (Priority: P4)

**Goal**: Enable users to modify existing tasks if their requirements change

**Independent Test**: Can be fully tested by updating a task description and verifying the change is reflected when viewing tasks

### Implementation for User Story 4

- [x] T022 [P] [US4] Implement update_task method in TodoService in src/services/todo_service.py
- [x] T023 [US4] Implement update task functionality in CLI interface in src/cli/todo_cli.py
- [x] T024 [US4] Add validation for task ID existence and new description
- [x] T025 [US4] Integrate update task functionality with main application in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---
## Phase 7: User Story 5 - Delete Todo Task (Priority: P5)

**Goal**: Enable users to remove tasks that are no longer needed

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list

### Implementation for User Story 5

- [x] T026 [P] [US5] Implement delete_task method in TodoService in src/services/todo_service.py
- [x] T027 [US5] Implement delete task functionality in CLI interface in src/cli/todo_cli.py
- [x] T028 [US5] Add validation for task ID existence
- [x] T029 [US5] Integrate delete task functionality with main application in src/main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T030 [P] Add comprehensive error handling for all user inputs
- [x] T031 [P] Implement proper console menu navigation
- [x] T032 [P] Add pretty printing for task lists with status indicators
- [x] T033 [P] Add input sanitization and validation across all features
- [x] T034 [P] Add docstrings to all functions and classes
- [x] T035 [P] Add README.md with setup and usage instructions
- [x] T036 Run quickstart.md validation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
- [ ] T009 [P] [US1] Implement TodoTask model with validation in src/models/todo.py
- [ ] T010 [US1] Implement add_task method in TodoService in src/services/todo_service.py
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify functionality works after implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence