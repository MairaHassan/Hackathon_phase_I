---
description: "Task list for In-Memory Python Console Todo Application"
---

# Tasks: In-Memory Python Console Todo Application (Phase I)

**Input**: Design documents from `/specs/001-console-todo/`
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

- [x] T001 Create project structure per implementation plan in root directory
- [x] T002 [P] Create src/ directory structure with models/, services/, and cli/ subdirectories
- [x] T003 [P] Create main entry point file todo_app.py in root directory
- [x] T004 Create pyproject.toml for Python project configuration

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create Task model in src/models/todo.py with id, description, and completed attributes
- [x] T006 Create TaskList collection in src/models/todo.py with add_task, get_all_tasks, get_task_by_id operations
- [x] T007 Create TodoService in src/services/todo_service.py with core business logic
- [x] T008 Implement error handling classes in src/models/todo.py (NotFoundError, ValidationError)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks and view all tasks in the console application

**Independent Test**: Can be fully tested by running the application, adding a task, and viewing the task list. Delivers core value of task management.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add_task functionality in src/services/todo_service.py
- [x] T010 [P] [US1] Implement get_all_tasks functionality in src/services/todo_service.py
- [x] T011 [US1] Create basic CLI interface in src/cli/main.py with menu display
- [x] T012 [US1] Integrate add_task functionality with CLI interface in src/cli/main.py
- [x] T013 [US1] Integrate view tasks functionality with CLI interface in src/cli/main.py
- [x] T014 [US1] Add input validation for add_task in src/services/todo_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Complete Tasks (Priority: P2)

**Goal**: Users can mark tasks as complete and update task details

**Independent Test**: Can be tested by adding tasks, marking some as complete, and verifying the status changes are reflected when viewing tasks.

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement mark_complete functionality in src/services/todo_service.py
- [x] T016 [P] [US2] Implement update_task functionality in src/services/todo_service.py
- [x] T017 [US2] Integrate mark complete functionality with CLI interface in src/cli/main.py
- [x] T018 [US2] Integrate update task functionality with CLI interface in src/cli/main.py
- [x] T019 [US2] Add validation for mark_complete and update_task in src/services/todo_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Users can remove tasks that are no longer needed from their list

**Independent Test**: Can be tested by adding tasks, deleting one, and verifying it no longer appears in the task list.

### Implementation for User Story 3

- [x] T020 [P] [US3] Implement delete_task functionality in src/services/todo_service.py
- [x] T021 [US3] Integrate delete task functionality with CLI interface in src/cli/main.py
- [x] T022 [US3] Add validation for delete_task in src/services/todo_service.py
- [x] T023 [US3] Handle edge case when deleting non-existent task in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T024 [P] Complete main application loop in src/cli/main.py with exit functionality
- [x] T025 [P] Add comprehensive error handling in src/cli/main.py for invalid inputs
- [x] T026 [P] Implement edge case handling for empty task list in src/cli/main.py
- [x] T027 [P] Add user-friendly prompts and messages throughout the application
- [x] T028 [P] Update main entry point todo_app.py to initialize the CLI application
- [x] T029 [P] Add documentation comments to all functions and classes
- [x] T030 Run quickstart validation by testing all features manually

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

### Within Each User Story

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
Task: "Implement add_task functionality in src/services/todo_service.py"
Task: "Implement get_all_tasks functionality in src/services/todo_service.py"

# Launch implementation tasks together:
Task: "Create basic CLI interface in src/cli/main.py with menu display"
Task: "Integrate add_task functionality with CLI interface in src/cli/main.py"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence