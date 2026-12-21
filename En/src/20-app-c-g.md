# Appendix C. "Good / Bad" Examples

All examples relate to the same project. Compare not the text, but the presence of boundaries, criteria, and evidence.

## C.1. Spec

### Bad

```
Add filters to the ticket list.
Make it convenient and beautiful.
```

Why bad:

- no input and output;
- no allowed values;
- no boundaries;
- no criteria;
- "convenient" is not verifiable;
- the agent will improvise.

### Good

```
TASK-07. Filter by status

Input: status ∈ {new, in_progress, closed},
       optional.
Output: list per the GET /tickets contract.
Error: 400 invalid_status.
Boundaries: app/http/tickets.py,
            app/repo/tickets.py,
            tests/http/test_tickets_filter.py,
            docs/api.md.
Forbidden: migrations, domain, templates.
Criteria:
  1. status=new — only new ones.
  2. Without the parameter — all.
  3. status=done — 400.
  4. Combination with limit works.
Verification: pytest tests/http -q.
```

Why good: the executor asks no questions about the format, knows the boundaries and the way to verify.

## C.2. Diff

### Bad

```
- renamed status → state across the whole project
- added list caching
- updated 12 files
- added the cachetools dependency
- the filter works too
```

Why bad: unrequested changes, a broken contract, a new dependency without an ADR, the diff cannot be reviewed.

### Good

```
app/http/tickets.py     +18 −2
app/repo/tickets.py     +9  −1
tests/http/...          +34 −0
docs/api.md             +6  −0

Total: 67 lines, 4 files, 0 dependencies.
```

Why good: the changes are localized, match the spec, and are easy to review.

## C.3. Report

### Bad

```
Did everything, it works. Improved the structure,
added caching for the future. Did not run the tests,
but the code is simple. It should probably work.
```

Why bad: no facts, there are unrequested changes, no verification was performed, the risk is hidden.

### Good

```
## Changed
- status filter in GET /tickets
- invalid_status error

## Touched
- app/http/tickets.py
- app/repo/tickets.py
- tests/http/test_tickets_filter.py
- docs/api.md

## Verified
- pytest tests/http — 4 passed
- ruff — ok
- Manually: new, done

## Risks
- The combination with limit was verified manually,
  no test added.
```

Why good: facts, checks, and risks are distinguishable; nothing is embellished.

## C.4. Decomposition

### Bad

```
1. Do the backend
2. Do the frontend
3. Do the tests
4. Do the documentation
```

Why bad: horizontal layers, no demonstrable result, dependencies are unclear, acceptance is impossible.

### Good

```
1. TASK-03 Create a ticket (form + API + DB)
2. TASK-04 Ticket list
3. TASK-05 View a ticket
4. TASK-06 Assign an executor
5. TASK-07 Change status
```

Why good: every slice is demonstrable, verified separately, and the dependencies are linear.

## C.5. Executor prompt

### Bad

```
You are a senior developer. Do it well,
suggest improvements, if you see a problem —
fix it. You have complete freedom.
```

Why bad: no boundaries, initiative is allowed, "quality" is undefined, the result is unpredictable.

### Good

```
You are an executor. Implement one task per the spec.
Change only allowed_paths. Do not add
dependencies. Do not change contracts.
Questions first, then plan, then edits.
Stop if the contract is incomplete.
Report: changed / touched / verified / risks.
```

Why good: mandate, boundaries, order, stop condition, report format.

## C.6. Escalation

### Bad

```
It's not working, help.
```

Why bad: no cause, state, options, or risk. The architect cannot make a decision quickly.

### Good

```
STOP: the contract does not describe status=archived

Done: implementation paused,
tests not added.
Options:
  A. Add archived to the reference list.
  B. Return 400.
  C. Postpone to a separate task.
Risk: without a decision the task cannot be completed.
```

Why good: the decision can be made immediately, the consequences are clear.

## C.7. Documentation

### Bad

```
# Project
This is a cool project. At some point we wanted
to build it on another stack. Launch
is described in the chat. Details from Vasily.
```

Why bad: no commands, no owner, no currency.

### Good

```
# Ticket Service

## Launch
    cp .env.example .env
    make install && make migrate
    make run

## Tests
    make test

## Documentation
- Architecture: docs/architecture.md
- API: docs/api.md
- Runbook: RUNBOOK.md
```

Why good: the commands are verifiable, the links lead to current documents.

# Appendix D. Self-check Answers

The answers are given in a compressed form. Full formulations are in the chapters.

| Chapter | Key answer |
|---|---|
| 1 | The architect owns expensive decisions; the author does not accept their own work |
| 2 | KISS is about structure, not speed; a module without prohibitions is a folder |
| 3 | Requirement = condition + behavior + verification |
| 4 | The stack is chosen by criteria; a dependency is a decision with an owner |
| 5 | A document exists if it changes a decision and has an owner |
| 6 | Contract before code; errors and data are part of the contract |
| 7 | A task is a vertical slice with input, output, boundaries, verification |
| 8 | Guardrails are verifiable; going beyond the boundaries is a stop |
| 9 | Acceptance by criteria; the unverified is marked |
| 10 | A role without an artifact is not needed; the author is not the reviewer |
| 11 | Narrow mandate, prohibition of initiative, stop conditions |
| 12 | The same lifecycle; handoff through files |
| 13 | Minimum rights + a detailed spec; freedom within boundaries |
| 14 | Context → questions → plan → minimal diff → honest report |
| 15 | Five metrics with thresholds and actions |
| 16 | Artifacts reference each other |
| 17 | Change: reason → ADR → tasks → verification → record |
| 18 | Defense around decisions, evidence, and risks |

# Appendix E. The 8-Week Route

| Week | Chapters | Exercise | Artifact |
|---|---|---|---|
| 1 | 1–2 | Responsibility map, simplifying the diagram | ownership.md, ARCHITECTURE |
| 2 | 3–4 | Requirements, stack matrix, ADR | requirements.md, ADR-001 |
| 3 | 5–6 | Doc-set, API contract, data model | docs/api.md, data-model |
| 4 | 7–8 | Decomposition, guardrails | tasks/, permissions.md |
| 5 | 9–10 | Acceptance, roles | review checklist, team.md |
| 6 | 11–12 | Role brief, task route | agents/, queue.md |
| 7 | 13–15 | Policy, tskrun, metrics | policy.md, reports, metrics |
| 8 | 16–18 | Assembly, change, defense | Complete set |

Two to three chapters per week. Eight weeks assume 6–8 hours per week. At 3 hours per week the route stretches to 12 weeks without losing content.

## Checkpoints

- **End of week 2:** there are requirements and an ADR on the stack.
- **End of week 4:** there is a contract, tasks, and guardrails.
- **End of week 6:** at least one agent task is completed, a review is held.
- **End of week 8:** defense and all artifacts.

If a checkpoint is not reached, do not speed up. Cut the scope of the project, but keep the artifacts. A small agreed project is better than a big chaos.

# Appendix F. FAQ

**What to do if the agent suggests an improvement?**

Record it in Risks or the backlog, evaluate it, create a separate task. Do not accept it "along the way". A good idea does not justify crossing the boundaries.

**When can refactoring be allowed?**

When there is a spec with a reason, boundaries, and the criterion "behavior does not change". Refactoring without a spec is an unrequested change.

**How many agents are needed?**

Three roles at the start: architect, executor, reviewer. Doc-keeper — when necessary. Growth is justified by recurring work, not by the wish to be "like in the article".

**What to do if the spec turns out to be incomplete?**

Stop, escalate, complete the spec, continue. Do not guess. Responsibility for incompleteness lies with the architect.

**Can one chat be used for all tasks?**

No. Context gets mixed, history gets in the way, decisions are lost. One task — one session with a spec and guardrails.

**Is a planner agent needed?**

Usually not. Planning is a function of the architect. A planner is useful only with a large volume of tasks and complex dependencies.

**What to do if the agent does not follow guardrails?**

Check that the restrictions are visible and verifiable. Add an automated check. Simplify the prompt. If it repeats — change the model or the role.

**Can acceptance be delegated to an agent?**

Verification by checklist can be delegated, but the acceptance decision remains with the architect. The reviewer agent must not be the author.

**How to deal with a legacy project?**

Do not rewrite it entirely. Select one boundary, cover it with tests, move it. Every step is a task with a criterion.

**What to do if the metrics get worse?**

Find the cause, not pressure the executor. Deterioration is a signal about the process: the spec, the boundaries, the dependencies, or the load.

**Is CI needed?**

A minimal one: tests, linter, guardrail checks. A full pipeline — as it grows. CI reduces manual routine and makes checks reproducible.

**How to understand that the architecture is ready?**

When every expensive decision has an ADR, every boundary has a contract, every task has a criterion, and a new executor can start without verbal guesses.

# Appendix G. Handbook Readiness Checklist

For the instructor and for self-checking.

```
[ ] Every term is defined before use
[ ] Every template is filled with an example
[ ] Every antipattern has a replacement
[ ] Every chapter has an exercise
[ ] Every chapter has a self-check with answers
[ ] All promises are verifiable
[ ] The end-to-end project is consistent
[ ] The capstone has criteria
[ ] There is no "obvious" without an explanation
[ ] The route is realistic in time
```

## What the Reader Should Be Able to Do After the Book

1. Formulate a KISS architecture.
2. Justify the stack through an ADR.
3. Define the boundaries of modules, API, data, and errors.
4. Assemble a minimal doc-set.
5. Break a feature down into executable tasks.
6. Write a spec for a mid-level developer or an agent.
7. Set up roles and minimal rights.
8. Introduce review-gates.
9. Apply tskrun.
10. Carry out a change without chaos.
11. Defend the project and the team.

If the reader can perform all eleven points without hints, the handbook has achieved its goal.

---

## Conclusion

Architecture Under Control is not about distrust of agents. It is about respect for their time and for your own. The clearer the boundaries, the freer the work within them. The more honest the report, the faster the acceptance. The simpler the architecture, the cheaper the next change.

KISS is applied twice: to the application and to management. TSkRun sets the rhythm: context, questions, plan, minimal diff, short report. Everything else is discipline that the reader chooses every day.

The book ends where practice begins. Take one task, one spec, one guardrail, and one report. If this cycle works, scale it. If not — return to the chapter that answers the question that arose. No guesses are needed: in this book there is a procedure for every "but how exactly?".
