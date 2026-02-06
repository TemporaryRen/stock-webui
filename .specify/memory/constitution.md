# Stock Web UI Constitution

<!--
SYNC IMPACT REPORT
==================
Version Change: N/A (initial creation) → 1.0.0
Constitution Type: MINOR (new constitution with foundational principles)

Modified Principles:
- N/A (initial creation)

Added Sections:
- Core Principles (4 principles covering code quality, testing, UX, performance)
- Development Standards (code quality gates)
- Testing Requirements (comprehensive testing strategy)
- Performance & Reliability (performance targets)
- Governance (amendment procedures)

Removed Sections:
- N/A (initial creation)

Templates Requiring Updates:
✅ .specify/templates/plan-template.md - Constitution Check section verified
✅ .specify/templates/spec-template.md - Requirements alignment verified
✅ .specify/templates/tasks-template.md - Task categorization verified

Follow-up TODOs:
- None
-->

## Core Principles

### I. Code Quality & Maintainability

**Rule**: All code MUST be readable, maintainable, and follow established patterns.

**Requirements**:
- Type hints MUST be used for all function signatures (Python 3.10+ typing)
- Docstrings MUST be provided for all public classes and functions (Google style)
- Cyclomatic complexity MUST NOT exceed 10 per function
- Code duplication MUST be eliminated through proper abstraction
- Linting (pylint, mypy) MUST pass with score ≥ 9.0/10
- Security vulnerabilities (SQL injection, XSS, CSRF) MUST be prevented through framework-provided safeguards

**Rationale**: Trading applications handle sensitive financial data and execute critical operations. Code quality directly impacts system reliability, security, and the team's ability to iterate quickly. Poor code quality can lead to costly bugs in trading logic or security breaches.

### II. Test-First Development (NON-NEGOTIABLE)

**Rule**: Tests MUST be written before implementation and MUST fail before code is written.

**Requirements**:
- Red-Green-Refactor cycle MUST be strictly followed
- Tests MUST exist for all business logic (trading rules, calculations, order execution)
- Contract tests MUST exist for all API endpoints before implementation
- Integration tests MUST exist for critical user journeys (backtesting, placing orders)
- Test coverage MUST be ≥ 80% for backend services
- Tests MUST be deterministic (no flaky tests allowed in CI)
- Manual testing approval required before merging ANY PR

**Rationale**: Financial applications cannot afford bugs in production. Test-first development catches issues early and provides confidence in system behavior. Trading logic errors can result in financial loss, making comprehensive testing non-negotiable.

### III. User Experience Consistency

**Rule**: All user interactions MUST be consistent, predictable, and accessible.

**Requirements**:
- UI components MUST follow a unified design system (shared styles, spacing, colors)
- Error messages MUST be clear, actionable, and user-friendly (no technical jargon)
- Loading states MUST be shown for all async operations > 300ms
- Forms MUST provide immediate validation feedback
- All critical actions (place order, delete strategy) MUST require confirmation
- Keyboard navigation MUST be supported for power users
- Responsive design MUST support desktop (primary) and tablet viewports
- Dark mode MUST be supported (critical for trader workflow)

**Rationale**: Traders make time-sensitive decisions. Inconsistent UX leads to errors, slower workflows, and user frustration. A unified experience builds trust and enables efficient decision-making.

### IV. Performance & Reliability

**Rule**: System MUST meet performance targets for trading operations and handle failures gracefully.

**Requirements**:
- API response times: p95 < 200ms for queries, p95 < 500ms for mutations
- Backtesting: MUST process ≥ 1000 data points per second
- Frontend: Initial page load < 2s, interaction to paint < 100ms
- Database queries MUST use proper indexes (verified via EXPLAIN ANALYZE)
- Real-time data MUST update within 1 second of market change
- System MUST handle network failures with retry logic and graceful degradation
- All financial calculations MUST use decimal arithmetic (no float precision errors)
- Logging MUST capture all trading operations with timestamps for audit trail

**Rationale**: Trading applications operate in real-time environments where performance directly impacts user outcomes. Slow backtesting delays strategy development. Laggy UI prevents timely order execution. Reliability failures can result in missed opportunities or incorrect trades.

## Development Standards

**Code Review Requirements**:
- All PRs MUST be reviewed by at least one other developer
- PRs MUST include test evidence (screenshots of passing tests or CI results)
- PRs touching trading logic MUST include manual verification checklist
- PRs MUST reference related issue/task numbers

**Documentation Requirements**:
- API endpoints MUST be documented with OpenAPI/Swagger annotations
- Complex algorithms (trading strategies, risk calculations) MUST include inline explanations
- README MUST contain setup instructions, architecture overview, and contribution guidelines
- Database schema changes MUST include migration scripts and rollback procedures

**Simplicity Over Cleverness**:
- YAGNI principle: Implement only what is needed now
- Avoid premature optimization - profile first, optimize second
- Prefer standard library and framework solutions over custom implementations
- Complexity MUST be justified in plan.md with rejected simpler alternatives documented

## Testing Requirements

**Test Hierarchy** (in order of priority):

1. **Contract Tests** (API layer):
   - Verify all endpoints accept correct inputs and return expected schemas
   - Run before implementation begins (tests MUST fail first)
   - Located in: `tests/contract/`

2. **Integration Tests** (user journey layer):
   - Verify critical workflows end-to-end (backtesting, order placement, strategy execution)
   - Test database interactions, API calls, and business logic together
   - Located in: `tests/integration/`

3. **Unit Tests** (optional unless complex logic):
   - Focus on complex calculation logic (indicators, risk metrics)
   - Use only when testing isolated functions with multiple edge cases
   - Located in: `tests/unit/`

**Test Requirements by Feature Type**:
- **Trading logic**: Contract + Integration tests REQUIRED
- **UI components**: Visual regression tests RECOMMENDED
- **API endpoints**: Contract tests REQUIRED
- **Background jobs**: Integration tests REQUIRED
- **Database migrations**: Rollback tests REQUIRED

## Performance & Reliability

**Monitoring Requirements**:
- Application MUST log all errors with stack traces
- Trading operations MUST be logged with: timestamp, user, action, result
- Performance metrics MUST be collected: response times, query durations, memory usage
- Database slow queries (> 100ms) MUST be logged and investigated

**Data Integrity**:
- All financial data MUST use `DECIMAL` type (never float)
- Order execution MUST be idempotent (retry-safe)
- Database transactions MUST be used for multi-step operations
- Backup strategy MUST be documented and tested

**Error Handling**:
- User-facing errors MUST be translated to friendly messages
- System errors MUST be logged with full context
- Network failures MUST trigger retries with exponential backoff
- Critical errors MUST alert developers (via logging hooks or monitoring)

## Governance

**Amendment Procedure**:
1. Proposed changes MUST be documented in a PR to this file
2. Rationale for change MUST be included
3. Impact on existing code/templates MUST be assessed
4. Team consensus required (or project owner approval for solo projects)
5. Version bumped according to semantic versioning:
   - **MAJOR**: Removing or fundamentally changing principles
   - **MINOR**: Adding new principles or significant expansions
   - **PATCH**: Clarifications, wording improvements, examples

**Compliance**:
- All PRs MUST verify compliance with constitution principles
- Plan phase MUST include "Constitution Check" section
- Violations MUST be justified in plan.md Complexity Tracking table
- This constitution supersedes informal practices or undocumented conventions

**Version Management**:
- Constitution changes MUST be reflected in dependent templates
- All changes MUST include Sync Impact Report (as HTML comment at top of file)
- Breaking changes MUST include migration guidance for existing features

---

**Version**: 1.0.0 | **Ratified**: 2026-02-06 | **Last Amended**: 2026-02-06
