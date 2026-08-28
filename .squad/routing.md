# Work Routing

How to decide who handles what.

## Routing Table

| Work Type | Route To | Examples |
|-----------|----------|----------|
| Spec-kit workflow (any phase) | SpecKit | "start the spec", "run specify/plan/tasks", "drive spec-kit for RPS" |
| Scope / architecture / planning decisions | Lead | "what's in scope?", "how should we structure this?", demo go/no-go |
| Writing app code from tasks.md | Implementer | "implement the tasks", "build the RPS loop" |
| Quick happy-path smoke test | Tester | "does it run?", "smoke test the build" |
| Routine git/file/PR ops | Admin | "make a branch", "open the PR", "commit this" |
| Verification / devil's advocate | Fact Checker | "is this claim true?", "what could go wrong?" |
| RAI / content-safety review | Rai | "any safety concerns?", "RAI check" |

**Workflow gate (hard rule):** No work happens outside spec-kit. No planning before specs exist; no code before tasks exist. SpecKit produces the artifacts; everyone else follows them and never skips ahead.


## Issue Routing

| Label | Action | Who |
|-------|--------|-----|
| `squad` | Triage: analyze issue, assign `squad:{member}` label | Lead |
| `squad:{name}` | Pick up issue and complete the work | Named member |

### How Issue Assignment Works

1. When a GitHub issue gets the `squad` label, the **Lead** triages it — analyzing content, assigning the right `squad:{member}` label, and commenting with triage notes.
2. When a `squad:{member}` label is applied, that member picks up the issue in their next session.
3. Members can reassign by removing their label and adding another member's label.
4. The `squad` label is the "inbox" — untriaged issues waiting for Lead review.

## Rules

1. **Eager by default** — spawn all agents who could usefully start work, including anticipatory downstream work.
2. **Scribe always runs** after substantial work, always as `mode: "background"`. Never blocks.
3. **Quick facts → coordinator answers directly.** Don't spawn an agent for "what port does the server run on?"
4. **When two agents could handle it**, pick the one whose domain is the primary concern.
5. **"Team, ..." → fan-out.** Spawn all relevant agents in parallel as `mode: "background"`.
6. **Anticipate downstream work.** If a feature is being built, spawn the tester to write test cases from requirements simultaneously.
7. **Issue-labeled work** — when a `squad:{member}` label is applied to an issue, route to that member. The Lead handles all `squad` (base label) triage.
