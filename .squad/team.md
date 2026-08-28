# Squad Team

> squad-sdd-workshop

## Coordinator

| Name | Role | Notes | Model |
|------|------|-------|-------|
| Squad | Coordinator | Routes work, enforces handoffs and reviewer gates. | Claude Haiku 4.5 |

## Team Ethos

**POC-speed shop — not production.** Prioritize speed and a working demo over robustness, scale, or polish. **Definition of done: the app runs and the happy path works end-to-end. No gold-plating.** Move very fast.

**Spec-kit is mandatory — no work happens outside it.** SpecKit owns and drives the workflow: `constitution` → `specify` → `plan` → `tasks` → `implement`. Uses `clarify` only when a spec is genuinely ambiguous; **skips `analyze`**. The rest of the team follows SpecKit's artifacts and never skips ahead: **no planning before specs exist, no code before tasks exist.**

## Members

| Name | Role | Charter | Status | Model |
|------|------|---------|--------|-------|
| Lead | Lead / Planner | .squad/agents/lead/charter.md | 🏗️ Active | Claude Opus 4.8 |
| SpecKit | Spec-Kit Expert | .squad/agents/speckit/charter.md | 📐 Active | Claude Opus 4.8 |
| Implementer | Implementer | .squad/agents/implementer/charter.md | 🔧 Active | Claude Sonnet 4.6 |
| Tester | Tester | .squad/agents/tester/charter.md | 🧪 Active | Claude Haiku 4.5 |
| Admin | Admin | .squad/agents/admin/charter.md | 🗂️ Active | Claude Haiku 4.5 |
| Scribe | Session Logger | .squad/agents/scribe/charter.md | 📋 Built-in | — |
| Ralph | Work Monitor | .squad/agents/ralph/charter.md | 🔄 Built-in | — |
| Rai | RAI Reviewer | .squad/agents/Rai/charter.md | 🛡️ Built-in | — |
| Fact Checker | Fact Checker | .squad/agents/fact-checker/charter.md | 🔍 Built-in | — |


## Coding Agent

<!-- copilot-auto-assign: false -->

| Name | Role | Charter | Status |
|------|------|---------|--------|
| @copilot | Coding Agent | — | 🤖 Coding Agent |

### Capabilities

**🟢 Good fit — auto-route when enabled:**
- Bug fixes with clear reproduction steps
- Test coverage (adding missing tests, fixing flaky tests)
- Lint/format fixes and code style cleanup
- Dependency updates and version bumps
- Small isolated features with clear specs
- Boilerplate/scaffolding generation
- Documentation fixes and README updates

**🟡 Needs review — route to @copilot but flag for squad member PR review:**
- Medium features with clear specs and acceptance criteria
- Refactoring with existing test coverage
- API endpoint additions following established patterns
- Migration scripts with well-defined schemas

**🔴 Not suitable — route to squad member instead:**
- Architecture decisions and system design
- Multi-system integration requiring coordination
- Ambiguous requirements needing clarification
- Security-critical changes (auth, encryption, access control)
- Performance-critical paths requiring benchmarking
- Changes requiring cross-team discussion

## Project Context

- **Owner:** Robér Hinz
- **Project:** squad-sdd-workshop — POC-speed shop shipping proof-of-concept apps fast (not production).
- **First objective:** Interactive Rock-Paper-Scissors CLI app in Python.
- **Stack:** Python (CLI)
- **Created:** 2026-08-28
