# Appendices

# Appendix A. Glossary

Terms are ordered by appearance, not alphabetically. This helps read the glossary as a concise summary.

| Term | Definition |
|---|---|
| Architect | The one who makes expensive decisions and accepts the result |
| Executor | A mid-level developer or agent implementing the spec |
| Reviewer | The one who checks that the result matches the criteria |
| Doc-keeper | The one responsible for documentation and the runbook |
| KISS | A solution that fully solves the task and does not get in the way of the next one |
| Module | A unit with explicit responsibility, input, output, and prohibitions |
| Coupling | The dependency of modules on each other; the lower, the better |
| Cohesion | The degree to which the contents of a module relate to a single task |
| Coupling (EN) | Same as coupling |
| Cohesion (EN) | Same as cohesion |
| Abstractions | Generalizations; justified when there is a consumer or a requirement |
| Default | The default solution that requires no discussion |
| NFR | Non-functional requirement: speed, reliability, security |
| p95 | The value below which 95% of measurements fall |
| Acceptance criteria | A verifiable statement about behavior |
| Given / When / Then | Criterion format: condition, action, result |
| Traceability | The link requirement → task → test → document |
| DoR | Definition of Ready, the condition for starting a task |
| DoD | Definition of Done, the condition for completing a task |
| Vertical slice | A task that passes through all layers but does one thing |
| Horizontal slice | Work by layers; gives no demonstrable result |
| ADR | Architecture Decision Record, a record of one decision |
| Decision log | A log of small decisions |
| Contract | A description of a boundary: requests, responses, errors, data |
| Contract-first | Contract first, implementation after |
| Spec-first | Specification first, changes after |
| Idempotency | The property of an operation not to change the result when repeated |
| Error envelope | A single error format |
| Request ID | A request identifier for correlation with logs |
| Guardrails | Verifiable limits on the executor's rights |
| Allowed paths | Paths that are allowed to be changed |
| Forbidden paths | Paths that are forbidden to be changed |
| Diff limit | A limit on the size of a change |
| Stop condition | A situation requiring a stop and escalation |
| Escalation | Handing the decision over to the architect |
| Permission matrix | A table of role permissions |
| Review gate | A point that cannot be passed without a check |
| Handoff | Transfer of a task and artifacts between roles |
| Lifecycle | Task states and transitions between them |
| TSkRun | An execution discipline: context, questions, plan, minimal diff, report |
| Minimal diff | Changing only what the spec requires |
| Busywork | Simulating work: extra reads and edits |
| Exploratory call | A tool call made to study the context |
| Lead time | Time from the start of work to acceptance |
| Rework | The share of tasks returned for rework |
| Defect rate | The share of defects after acceptance |
| Doc drift | Divergence between documentation and code |
| Postmortem | An incident review without looking for the guilty |
| Deprecation | Planned obsolescence of a feature |
| Migration | A change of schema or data |
| Runbook | A step-by-step instruction for a failure |
| Capstone | The final defense of the project and decisions |
| Won't | Deliberately out of scope |
| Context | The information needed to complete a task |
| Mandate | The set of powers of a role |
| Role brief | A short description of a role for an agent or a person |

# Appendix B. Templates

## B.1. Spec template for an agent

```
# TASK-___. <title>

## Reference
REQ-__, contract ___

## Goal
One sentence: what result is needed.

## Input
Parameters, data, preconditions.

## Output
Response, files, behavior.

## Boundaries
Allowed to change:
- ...
Forbidden:
- ...

## Acceptance criteria
1. ...
2. ...

## Verification
    <command>

## Documents
What to update.

## Stop conditions
- ...

## Report format
changed / touched / verified / risks
```

## B.2. ADR template

```
# ADR-___. <decision>

Status: proposed / accepted / deprecated
        / superseded / rejected
Date: ____

## Context
Why the question arose.

## Options
1. ...
2. ...

## Decision
What was chosen.

## Consequences
+ ...
- ...

## Verification
How we will make sure it works.
```

## B.3. Agent brief template

```
# Role: <executor / reviewer>

## Mandate
___

## Input
- ___

## Output
- ___

## Allowed
- ___

## Forbidden
- ___

## Stop conditions
- ___

## Report
___
```

## B.4. Permission matrix

| Action | Executor | Reviewer | Architect |
|---|---|---|---|
| Read code | Yes | Yes | Yes |
| Change allowed | Yes | No | Yes |
| Change forbidden | No | No | Yes |
| Dependencies | No | No | ADR |
| Migrations | No | No | Yes |
| Tests | Yes | Yes | Yes |
| git push | No | No | Yes |
| Acceptance | No | Yes | Yes |

## B.5. Review checklist

```
[ ] Diff matches the spec
[ ] Guardrails respected
[ ] Criteria met
[ ] Tests added and passing
[ ] Static checks passing
[ ] Errors per contract
[ ] No secrets and no junk
[ ] Docs updated
[ ] Risks recorded
```

## B.6. Runbook

```
## Scenario: ___

1. How to detect
2. What to check
3. Commands
4. What to restart
5. Rollback
6. Whom to notify
7. How to confirm recovery
```

## B.7. tskrun report

```
## Changed
- ...

## Touched
- ...

## Verified
- ...

## Risks
- ...
```

## B.8. Definition of Ready / Done

```
DoR:
[ ] Requirement and contract
[ ] Input and output
[ ] Boundaries and prohibitions
[ ] Criteria
[ ] Verification
[ ] Dependencies

DoD:
[ ] Criteria met
[ ] Tests passing
[ ] Static checks passing
[ ] Docs updated
[ ] Report honest
[ ] Review completed
```

## B.9. Decision log

```
Date  Task   Decision   Reason
```

## B.10. Postmortem

```
# Incident <date>. <title>

## What happened
## Impact
## Cause
## How it was detected
## What worked
## What did not work
## Actions (owner, deadline)
```
