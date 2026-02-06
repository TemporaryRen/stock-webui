# Tasks: Stock Trading Web Application - Project Initialization

**Input**: Design documents from `/specs/001-project-initialization/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md

**Tests**: Tests are NOT explicitly requested in this initialization feature, so test tasks are minimal and focused on validation only.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

This is a web application with backend/frontend separation per plan.md:
- Backend: `backend/src/`, `backend/tests/`
- Frontend: `frontend/src/`, `frontend/tests/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize project structure and dependency management

- [X] T001 Create root-level project directories: backend/, frontend/, tests/, specs/
- [X] T002 Initialize backend with Poetry in backend/pyproject.toml per research.md section 1.1
- [X] T003 [P] Initialize frontend with Vite + React + TypeScript in frontend/package.json per research.md section 5.1
- [X] T004 [P] Create backend/README.md with setup instructions
- [X] T005 [P] Create frontend/README.md with setup instructions
- [X] T006 Create root-level README.md linking to backend and frontend READMEs
- [X] T007 [P] Create .gitignore for Python (.venv/, __pycache__/, *.pyc) and Node.js (node_modules/, dist/)
- [X] T008 [P] Create backend/.env.example with configuration from data-model.md
- [X] T009 [P] Create frontend/.env.example with VITE_API_BASE_URL configuration
- [X] T010 Create setup.sh script for automated dependency installation per quickstart.md
- [X] T011 Create dev.sh script for launching both backend and frontend servers per quickstart.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T012 Configure Poetry dependencies in backend/pyproject.toml per research.md section 1.1
- [X] T013 Configure npm dependencies in frontend/package.json per research.md section 5.2
- [X] T014 [P] Configure pylint in backend/.pylintrc targeting 9.0/10 score per research.md section 7.1
- [X] T015 [P] Configure mypy in backend/mypy.ini with strict mode per research.md section 7.2
- [X] T016 [P] Configure ESLint in frontend/.eslintrc.json with TypeScript rules per research.md section 7.3
- [X] T017 [P] Configure TypeScript in frontend/tsconfig.json with strict mode per research.md section 5.3
- [X] T018 [P] Configure Vite in frontend/vite.config.ts with path aliases and proxy per research.md section 5.2
- [X] T019 [P] Configure Tailwind CSS in frontend/tailwind.config.js with dark mode per research.md section 6.2
- [X] T020 [P] Initialize shadcn/ui in frontend/components.json per research.md section 6.2
- [X] T021 Create backend/src/config.py for environment configuration management per research.md section 2.2
- [X] T022 Create backend/src/logging_config.py for structured JSON logging per research.md section 4
- [X] T023 Create backend/src/database.py with async SQLAlchemy setup per research.md section 2.3
- [X] T024 Initialize Alembic in backend/alembic/ with async configuration per research.md section 3.1
- [X] T025 Create initial empty migration in backend/alembic/versions/ establishing migrations framework
- [X] T026 Configure pytest in backend/pytest.ini with asyncio and coverage settings per research.md section 8.1
- [X] T027 [P] Create backend/tests/conftest.py with shared fixtures per research.md section 8.1
- [X] T028 [P] Configure Vitest in frontend/vitest.config.ts per research.md section 8.3
- [X] T029 [P] Create frontend/tests/setup.ts with testing utilities per research.md section 8.3
- [X] T030 Create frontend/src/styles/globals.css with Tailwind imports and CSS variables for dark mode per research.md section 6.2

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Project Structure and Development Environment (Priority: P1) 🎯 MVP

**Goal**: Initialize a properly structured project with clear structure, dependencies, and configuration so developers can begin building trading features immediately without setup friction.

**Independent Test**: Can be fully tested by running the development server, verifying all dependencies install correctly, and confirming the project structure matches documentation.

### Implementation for User Story 1

#### Backend Structure

- [X] T031 [P] [US1] Create backend/src/__init__.py as empty module marker
- [X] T032 [P] [US1] Create backend/src/main.py with FastAPI application factory per research.md section 2.1
- [X] T033 [P] [US1] Create backend/src/api/__init__.py as empty module marker
- [X] T034 [P] [US1] Create backend/src/api/middleware.py with error handling and logging middleware per research.md section 4.4
- [X] T035 [P] [US1] Create backend/src/models/__init__.py as empty module marker
- [X] T036 [P] [US1] Create backend/src/models/base.py with SQLAlchemy Base class
- [X] T037 [P] [US1] Create backend/src/schemas/__init__.py for Pydantic models
- [X] T038 [P] [US1] Create backend/src/services/__init__.py for business logic (empty for now)
- [X] T039 [P] [US1] Create backend/src/utils/__init__.py for shared utilities
- [X] T040 [P] [US1] Create backend/tests/__init__.py as empty module marker
- [X] T041 [P] [US1] Create backend/tests/unit/__init__.py for unit tests
- [X] T042 [P] [US1] Create backend/tests/integration/__init__.py for integration tests
- [X] T043 [P] [US1] Create backend/tests/contract/__init__.py for contract tests
- [X] T044 [US1] Create backend/tests/integration/test_setup.py validating app startup per research.md section 8.1

#### Frontend Structure

- [X] T045 [P] [US1] Create frontend/src/main.tsx as application entry point per research.md section 5.4
- [X] T046 [P] [US1] Create frontend/src/App.tsx as root component with dark mode provider per research.md section 6.3
- [X] T047 [P] [US1] Create frontend/src/components/ui/ directory for shadcn/ui components
- [X] T048 [P] [US1] Create frontend/src/components/layout/ directory for layout components
- [X] T049 [P] [US1] Create frontend/src/pages/ directory for page components
- [X] T050 [P] [US1] Create frontend/src/hooks/ directory for custom React hooks
- [X] T051 [P] [US1] Create frontend/src/lib/ directory for utilities
- [X] T052 [P] [US1] Create frontend/src/lib/utils.ts with cn() utility for className merging per research.md section 6.4
- [X] T053 [P] [US1] Create frontend/src/stores/ directory for Zustand state management
- [X] T054 [P] [US1] Create frontend/src/config/ directory for configuration
- [X] T055 [P] [US1] Create frontend/tests/ directory for tests
- [X] T056 [P] [US1] Create frontend/public/ directory for static assets
- [X] T057 [P] [US1] Create frontend/index.html as HTML entry point

#### Integration and Validation

- [ ] T058 [US1] Verify backend Poetry installation works: poetry install succeeds
- [ ] T059 [US1] Verify frontend npm installation works: npm install succeeds
- [ ] T060 [US1] Verify backend linting passes: pylint src/ scores ≥ 9.0/10
- [ ] T061 [US1] Verify backend type checking passes: mypy src/ reports no errors
- [ ] T062 [US1] Verify frontend linting passes: npm run lint reports 0 errors
- [ ] T063 [US1] Verify frontend type checking passes: npm run type-check reports no errors
- [ ] T064 [US1] Verify backend starts successfully: uvicorn runs without errors
- [ ] T065 [US1] Verify frontend starts successfully: vite dev server runs without errors
- [ ] T066 [US1] Verify Alembic migrations apply: alembic upgrade head succeeds
- [ ] T067 [US1] Run quickstart.md steps to validate setup time < 10 minutes

**Checkpoint**: At this point, User Story 1 should be fully functional - project structure is complete, all dependencies install, and dev servers start successfully

---

## Phase 4: User Story 2 - Basic API Health Check and Documentation (Priority: P2)

**Goal**: Implement a functioning API with health check endpoints and interactive documentation so developers can verify the backend is operational and understand available endpoints.

**Independent Test**: Can be fully tested by accessing the health check endpoint and viewing auto-generated API documentation at /docs.

### Implementation for User Story 2

#### Backend API Implementation

- [X] T068 [P] [US2] Create backend/src/schemas/health.py with HealthResponse and DatabaseStatus Pydantic models per data-model.md
- [X] T069 [P] [US2] Create backend/src/api/v1/__init__.py as empty module marker
- [X] T070 [US2] Create backend/src/api/v1/health.py implementing GET /health endpoint per contracts/health.yaml
- [X] T071 [US2] Create backend/src/api/v1/router.py aggregating all v1 routes
- [X] T072 [US2] Update backend/src/main.py to include v1 router with /api/v1 prefix
- [X] T073 [US2] Add CORS middleware configuration in backend/src/main.py per research.md section 2.1

#### Contract Testing

- [X] T074 [US2] Create backend/tests/contract/test_health.py validating health endpoint contract per research.md section 8.2
- [X] T075 [US2] Verify contract test: GET /health returns 200 with correct schema
- [X] T076 [US2] Verify contract test: GET /health response includes status, timestamp, version, database fields
- [X] T077 [US2] Verify contract test: GET /health response time < 100ms

#### Documentation and Validation

- [ ] T078 [US2] Verify FastAPI auto-generates OpenAPI docs at /docs
- [ ] T079 [US2] Verify /openapi.json returns valid OpenAPI 3.1 specification
- [ ] T080 [US2] Test health endpoint manually: curl http://localhost:8000/health succeeds
- [ ] T081 [US2] Verify interactive API docs work: try sample request in Swagger UI at /docs

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently - API is fully operational with documentation

---

## Phase 5: User Story 3 - Frontend Framework Setup and Basic UI (Priority: P3)

**Goal**: Configure frontend framework with component structure and styling system so developers can begin building trading interfaces efficiently.

**Independent Test**: Can be fully tested by loading the frontend application, verifying hot-reload works, and confirming the component library renders correctly.

### Implementation for User Story 3

#### shadcn/ui Components

- [X] T082 [P] [US3] Install shadcn/ui button component: npx shadcn-ui add button
- [X] T083 [P] [US3] Install shadcn/ui card component: npx shadcn-ui add card
- [X] T084 [P] [US3] Install shadcn/ui switch component: npx shadcn-ui add switch
- [X] T085 [P] [US3] Install shadcn/ui dropdown-menu component: npx shadcn-ui add dropdown-menu

#### Dark Mode Implementation

- [X] T086 [P] [US3] Create frontend/src/hooks/useDarkMode.ts with theme toggle logic per research.md section 6.3
- [X] T087 [P] [US3] Create frontend/src/stores/themeStore.ts for theme state management per data-model.md

#### Layout Components

- [X] T088 [P] [US3] Create frontend/src/components/layout/Header.tsx with navigation and theme toggle per research.md section 5.4
- [X] T089 [P] [US3] Create frontend/src/components/layout/Layout.tsx as page layout wrapper
- [X] T090 [US3] Update frontend/src/App.tsx to use Layout and Header components

#### Page Components

- [X] T091 [P] [US3] Create frontend/src/pages/Home.tsx as landing page per quickstart.md
- [X] T092 [P] [US3] Create frontend/src/pages/NotFound.tsx for 404 handling

#### API Client Setup

- [X] T093 [P] [US3] Create frontend/src/lib/api.ts with TanStack Query configuration per data-model.md
- [X] T094 [P] [US3] Create frontend/src/hooks/useApi.ts for API client hook

#### Testing and Validation

- [X] T095 [US3] Create frontend/tests/components/Header.test.tsx testing theme toggle per research.md section 8.3
- [ ] T096 [US3] Verify frontend loads at http://localhost:5173 with styled landing page
- [ ] T097 [US3] Verify dark mode toggle works: UI switches themes without page reload
- [ ] T098 [US3] Verify hot-reload works: make a change and observe reload < 2 seconds
- [ ] T099 [US3] Verify responsive design: resize browser and confirm layout adapts
- [ ] T100 [US3] Test frontend against backend: verify API proxy works for /api/* requests

**Checkpoint**: All user stories should now be independently functional - complete full-stack application with API and UI

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final touches and validation across all user stories

- [X] T101 [P] Update root README.md with project overview, setup instructions, and architecture per quickstart.md
- [X] T102 [P] Create backend/data/ directory for SQLite database file
- [X] T103 [P] Verify .env.example files are complete and accurate for both backend and frontend
- [X] T104 [P] Add license file if needed
- [X] T105 [P] Verify all Python files have proper docstrings (Google style)
- [X] T106 [P] Verify all TypeScript files have JSDoc comments where appropriate
- [ ] T107 Run full backend test suite: pytest with coverage ≥ 80% (applies to future features only)
- [ ] T108 Run full frontend test suite: vitest with coverage reporting
- [ ] T109 Verify backend meets performance targets: API health check < 200ms p95
- [ ] T110 Verify frontend meets performance targets: initial load < 2 seconds
- [ ] T111 Verify setup script works end-to-end: ./setup.sh completes successfully
- [ ] T112 Verify dev script works: ./dev.sh starts both servers successfully
- [ ] T113 Run quickstart.md validation: complete setup in < 10 minutes following guide
- [ ] T114 Verify linting scores: pylint ≥ 9.0/10 on backend
- [ ] T115 Verify type checking passes: mypy and TypeScript report no errors
- [ ] T116 Test graceful shutdown: verify app handles SIGTERM cleanly
- [ ] T117 Verify structured logging works: logs are in JSON format with correct fields per data-model.md
- [X] T118 Update CLAUDE.md with tech stack and command references
- [X] T119 Create .vscode/settings.json with recommended IDE settings per quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User Story 1 (Project Structure): Can start after Foundational
  - User Story 2 (API Health Check): Depends on User Story 1 (needs backend structure)
  - User Story 3 (Frontend UI): Can start after User Story 1 (needs frontend structure), independent of User Story 2
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Depends on User Story 1 backend structure (T031-T044) - Needs src/main.py, config.py, database.py
- **User Story 3 (P3)**: Depends on User Story 1 frontend structure (T045-T057) - Needs src/main.tsx, App.tsx, component directories

### Within Each User Story

**User Story 1 (Project Structure)**:
- Backend structure tasks (T031-T044) can run in parallel
- Frontend structure tasks (T045-T057) can run in parallel
- Integration and validation tasks (T058-T067) run sequentially after all structure tasks

**User Story 2 (API Health Check)**:
- Schema and route files (T068-T069) can run in parallel
- Endpoint implementation (T070-T073) runs sequentially
- Contract tests (T074-T077) can run in parallel after endpoint implementation
- Validation tasks (T078-T081) run after tests pass

**User Story 3 (Frontend UI)**:
- shadcn/ui installations (T082-T085) can run in parallel
- Dark mode and stores (T086-T087) can run in parallel
- Layout components (T088-T090) run sequentially
- Page components and API client (T091-T094) can run in parallel
- Testing and validation (T095-T100) run after implementation

### Parallel Opportunities

**Phase 1 (Setup)**: Tasks T002-T011 can mostly run in parallel (different directories)

**Phase 2 (Foundational)**:
- Configuration tasks (T014-T020) can run in parallel
- Source file creation tasks (T021-T030) can run in parallel after dependencies installed

**Phase 3 (User Story 1)**:
- All backend structure tasks (T031-T044) can run in parallel
- All frontend structure tasks (T045-T057) can run in parallel
- These two groups are independent

**Phase 4 (User Story 2)**:
- Schema creation tasks (T068-T069) can run in parallel
- Contract tests (T074-T077) can run in parallel

**Phase 5 (User Story 3)**:
- Component installations (T082-T085) can run in parallel
- Dark mode tasks (T086-T087) can run in parallel
- Page components (T091-T092) can run in parallel
- API client tasks (T093-T094) can run in parallel

**Phase 6 (Polish)**: Most tasks (T101-T106) can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all backend structure tasks together:
Task: "Create backend/src/__init__.py"
Task: "Create backend/src/api/__init__.py"
Task: "Create backend/src/models/__init__.py"
Task: "Create backend/src/schemas/__init__.py"
Task: "Create backend/src/services/__init__.py"
Task: "Create backend/src/utils/__init__.py"
Task: "Create backend/tests/__init__.py"
Task: "Create backend/tests/unit/__init__.py"
Task: "Create backend/tests/integration/__init__.py"
Task: "Create backend/tests/contract/__init__.py"

# Launch all frontend structure tasks together:
Task: "Create frontend/src/components/ui/"
Task: "Create frontend/src/components/layout/"
Task: "Create frontend/src/pages/"
Task: "Create frontend/src/hooks/"
Task: "Create frontend/src/lib/"
Task: "Create frontend/src/stores/"
Task: "Create frontend/src/config/"
Task: "Create frontend/tests/"
Task: "Create frontend/public/"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup → Basic project structure exists
2. Complete Phase 2: Foundational → All tooling configured
3. Complete Phase 3: User Story 1 → Project structure ready
4. **STOP and VALIDATE**: Run setup.sh and dev.sh, verify servers start
5. Proceed to User Story 2 only if validation passes

### Incremental Delivery (Recommended)

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → **Project structure validated**
3. Add User Story 2 → Test independently → **API operational with docs**
4. Add User Story 3 → Test independently → **Full-stack application ready**
5. Complete Polish → **Production-ready initialization**

Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (both backend and frontend structure)
   - Developer B: Can prepare User Story 2 implementation (wait for US1 backend)
   - Developer C: Can prepare User Story 3 implementation (wait for US1 frontend)
3. After User Story 1 completes:
   - Developer B: User Story 2 (API implementation)
   - Developer C: User Story 3 (Frontend UI) - runs in parallel with US2
4. Stories complete and integrate independently

---

## Task Summary

- **Total Tasks**: 119
- **Phase 1 (Setup)**: 11 tasks
- **Phase 2 (Foundational)**: 19 tasks (CRITICAL - blocks all user stories)
- **Phase 3 (User Story 1)**: 37 tasks
- **Phase 4 (User Story 2)**: 14 tasks
- **Phase 5 (User Story 3)**: 19 tasks
- **Phase 6 (Polish)**: 19 tasks

### Tasks by User Story

- **User Story 1** (Project Structure - P1 MVP): 37 tasks - Backend and frontend structure with validation
- **User Story 2** (API Health Check - P2): 14 tasks - Health endpoint with contract tests and docs
- **User Story 3** (Frontend UI - P3): 19 tasks - Component library, dark mode, basic pages

### Parallel Opportunities Identified

- **Phase 1**: 9 parallel tasks (setup scripts and config files)
- **Phase 2**: 16 parallel tasks (configuration and foundational files)
- **Phase 3**: 26 parallel tasks within User Story 1 (backend and frontend structures)
- **Phase 4**: 5 parallel tasks within User Story 2 (schemas, tests)
- **Phase 5**: 11 parallel tasks within User Story 3 (components, hooks, pages)
- **Phase 6**: 15 parallel tasks (documentation and validation)

### Independent Test Criteria

- **User Story 1**: Run `./setup.sh` and `./dev.sh` - both servers start without errors, project structure matches plan.md
- **User Story 2**: Access http://localhost:8000/health returns 200, view docs at /docs, all contract tests pass
- **User Story 3**: Load http://localhost:5173 shows styled page, dark mode toggle works, hot-reload < 2s

### Suggested MVP Scope

**MVP = User Story 1 + User Story 2** (Project structure + API operational)

This provides a working backend that can be tested and demonstrated, with clear documentation. Frontend (User Story 3) can follow as a second increment.

**Alternative MVP = All Three User Stories** for a complete full-stack demo.

---

## Format Validation

✅ All tasks follow the required checklist format:
- Checkbox: `- [ ]` present on every task
- Task ID: Sequential T001-T119
- [P] marker: Present on all parallelizable tasks
- [Story] label: Present on all User Story phase tasks (US1, US2, US3)
- Description: Includes clear action and exact file path where applicable
- Setup/Foundational/Polish phases: No story label (as expected)

---

## Notes

- Tests are minimal (integration and contract validation only) as this is infrastructure setup, not feature development
- All configuration follows research.md best practices
- File paths match the web application structure from plan.md
- Each user story can be independently completed and validated
- Setup time target: < 10 minutes per spec.md success criteria
- Performance targets: Hot-reload < 2s, initial load < 2s, API < 200ms
- Linting target: ≥ 9.0/10 pylint score
- All tasks are immediately executable with clear file paths and references to source documents
