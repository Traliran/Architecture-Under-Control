# Architecture Under Control

## KISS Management of an AI Development Team

### How to design software, write technical specifications, and manage agents to get a predictable result

## Abstract

This book is for a person who already knows how to talk to an AI agent but is tired of the result being different every time. It is about how to become the project architect: choose a simple architecture, fix the contracts, break the work into tasks, give the executor a detailed technical specification, limit its permissions, and accept the result by criteria rather than "by eye."

The book does not promise autonomous magic. It offers a boring, verifiable discipline. KISS is applied here twice: to the application architecture and to the management of executors. TSkrun (available at github.com/traliran/tskrun, distributed under the Apache-2.0 License) is used as the execution contract: first context and questions, then a plan, then a minimal diff, then a short honest report.

The end-to-end project is the Ticket Service: a web interface, API, database, background job, admin panel, authorization, logging, tests, and runbook. By the end of the book, the reader is left not with a collection of impressions but with a set of artifacts: README, ARCHITECTURE, ADR, API contract, data model, agent permission matrix, technical specification template, tskrun reports, review checklist, runbook, metrics, and capstone defense.

---

## How to Read This Guide

### Who It Is For

The book is written for someone who:

- has already written prompts and gotten useful results from them;
- has already tried to make an agent work according to KISS;
- wants to be responsible for the stack, documentation, architecture, and quality;
- manages mid-level developers, AI agents, or both at once.

### Who It Is Not For

The book does not teach:

- the basics of prompting — the reader is assumed to know how to set a task;
- deep DevOps — infrastructure is considered only as a boundary of responsibility;
- machine learning;
- the psychology of managing people;
- "the magic of autonomous agents" — no such magic is assumed here.

### Three Routes

| Route | For whom | How to read |
|---|---|---|
| Full | 8 weeks, 2–3 chapters per week | In order, with exercises and artifacts |
| Fast | Need a result within a week | Chapters 1, 2, 5, 6, 7, 8, 11, 14, 16 |
| Reference | Already building a team of agents | Appendices, then the needed chapter |

### How Each Chapter Is Structured

All chapters are built the same way. This is not decoration but a contract with the reader:

1. **Problem** — what breaks without a rule.
2. **KISS rule** — a short rule that solves the problem.
3. **Example** — how this looks in the Ticket Service.
4. **Anti-example** — what not to do and exactly what breaks.
5. **Template or checklist** — something you can copy into your project.
6. **Exercise** — an artifact the reader keeps.
7. **Self-check** — questions and answers so no guesses remain.
8. **FAQ** — typical objections.
9. **Connection to the end-to-end project** — what was added to the collection.

### Notation

- **KISS rule** — a rule introduced in the chapter.
- `monospace` — names of files, commands, fields, code.
- Diagram blocks are read top to bottom unless stated otherwise.
- **Artifact** — a file or document that remains in the project.
- **Executor** — a mid-level developer or an AI agent performing the technical specification.
- **Architect** — the one who makes decisions and accepts the result.

### Stack Agreement

The stack is not imposed. The examples use a conventional minimal set, and all assumptions are disclosed:

- Python 3.12, FastAPI, PostgreSQL;
- server-side rendering with Jinja2 without a separate frontend framework;
- background task via a periodic worker;
- session cookie authentication;
- pytest tests;
- no Kubernetes, no microservices, no message broker at the start.

The reader may replace any layer. It is not the names of libraries that matter but the boundaries, contracts, and acceptance criteria. If you chose a different stack, the examples still apply: only the names change.

> **Reading rule.** If you encounter an unfamiliar term in the text, it is either defined in the same chapter before its first use or is in Appendix A, "Glossary." If not, it is an error in the book, not in the reader.

---

## Table of Contents

**Introduction. Three Theses of the Book**

**Part 0. Orientation**

- Chapter 1. Who Is the Architect of an AI Team

**Part I. Architectural Foundation**

- Chapter 2. KISS Architecture
- Chapter 3. Requirements and Quality Attributes
- Chapter 4. Choosing the Stack and Boundaries
- Chapter 5. The Minimal Documentation Set

**Part II. Designing for Agent Management**

- Chapter 6. Contracts and Interfaces
- Chapter 7. Decomposition into Tasks
- Chapter 8. Guardrails for Agents
- Chapter 9. Verification of the Result

**Part III. The AI Agent Team**

- Chapter 10. Roles in the KISS Team
- Chapter 11. Configuring the Executor Agent
- Chapter 12. Orchestration and Handoff

**Part IV. Management**

- Chapter 13. KISS Management
- Chapter 14. TSkRun as an Execution Contract
- Chapter 15. Metrics and Quality Control

**Part V. Practice and Capstone**

- Chapter 16. End-to-End Project: Assembling the Application and the Team
- Chapter 17. Incidents and Architecture Evolution
- Chapter 18. Capstone: Defending the Architecture and the Team

**Appendices**

- A. Glossary
- B. Templates
- C. Good / Bad Examples
- D. Answers to Self-Check
- E. 8-Week Route
- F. FAQ
- G. Checklist for Instructor's Readiness of the Guide

---

# Introduction. Three Theses of the Book

## Thesis One: The Architect Writes Less Code, Not More "by Eye" Decisions

An architect is not the fastest programmer on the team. It is the person who narrows the space of permissible decisions so that the executor does not have to guess. The more precisely the boundaries are set, the fewer rework cycles. The fewer rework cycles, the cheaper the project.

Good architecture looks boring. It has few entities, clear names, one way to do a typical thing, and explicit constraints. Boringness is a feature, not a defect.

## Thesis Two: Executor Freedom Is a Cost, Not a Bonus

When an agent is told "make it nice," it makes something. That "something" almost always differs from what the human had in mind. The difference is paid for with review, rework, and loss of trust in the process. A detailed technical specification and minimal permissions do not humiliate the executor — they make the result reproducible.

Constraints come in three kinds: file boundaries, behavior boundaries, and authority boundaries. All three must be set before work begins, not discovered during review.

## Thesis Three: Verifiability Matters More Than the Speed of the First Result

The agent will deliver the first result quickly. The question is how much the second, third, and acceptance will cost. The book systematically chooses verifiability: acceptance criteria instead of taste, contracts instead of guesses, reports instead of promises. Speed emerges as a consequence — through the absence of chaos, not through ignoring it.

## What the Reader Will Build

The end-to-end project Ticket Service is assembled in parts. Here is its high-level diagram:

```
┌──────────────────────────────────┐
│            Browser               │
│   HTML forms, ticket list        │
└────────────────┬─────────────────┘
                 │ HTTPS
┌────────────────▼─────────────────┐
│         Web application          │
│  ┌────────────┐  ┌────────────┐  │
│  │   Pages    │  │  REST API  │  │
│  └─────┬──────┘  └─────┬──────┘  │
│        └───────┬───────┘         │
│         ┌──────▼──────┐          │
│         │   Domain    │          │
│         │  (rules)    │          │
│         └──────┬──────┘          │
└────────────────┼─────────────────┘
                 │ SQL
┌────────────────▼─────────────────┐
│           PostgreSQL             │
└──────────────────────────────────┘
                 ▲
┌────────────────┴─────────────────┐
│        Background worker         │
│  reminders, escalations          │
└──────────────────────────────────┘
```

The reader is not required to reproduce this diagram literally. Only the way of thinking is mandatory: boundaries first, then code; contract first, then implementation; criterion first, then acceptance.

## How to Measure That the Book Has Worked

By the end of reading, the reader should be able to do the following without hints:

1. formulate a KISS architecture for an application;
2. choose a stack and defend it in an ADR;
3. define module, API, data, and error boundaries;
4. assemble a minimal sufficient documentation set;
5. break a feature into tasks that can be done without improvisation;
6. write a technical specification for a mid-level developer or an agent;
7. configure roles and minimal permissions;
8. introduce review-gates;
9. apply tskrun as a discipline;
10. carry out an architecture change without chaos;
11. defend the project at the capstone.

If even one item raises the question "but how exactly?", then the corresponding chapter has not been read carefully enough. All eleven items are covered with examples, templates, and criteria.
# Part 0. Orientation

# Chapter 1. Who Is the Architect of an AI Team

## Problem

A team of humans and agents works as long as the tasks are small. As soon as a project with several modules appears, divergence begins: the agent "improved" the structure, the mid-level developer added a convenient dependency, the documentation describes yesterday's version, and nobody answers the question "why is it like this here?" Formally, everyone was working. In fact, decisions were made by chance.

The reason is not weak executors. The reason is that the architect role remained vacant. Its functions were distributed among those who wrote code faster and those who insisted more loudly. As a result, architecture became a side effect of haste.

## KISS Rule

> **The architect makes decisions that are expensive to change; the executor makes decisions that are cheap to change. Everything that is expensive to change must be fixed before work begins.**

"Expensive to change" is not about the number of lines. It is about the number of places that would have to be changed in a coordinated way. A table name, an error format, a module boundary, an authorization method — expensive. A local variable name, the order of checks inside a function, the text of an error message — cheap.

## Roles: Four Mandates

The minimal KISS team consists of four roles. One person or agent may combine roles but not within one task: the one who wrote it must not be the only one who accepts it.

| Role | Mandate | Does not do |
|---|---|---|
| Architect | Boundaries, stack, contracts, ADR, acceptance | Does not write routine code by default |
| Executor | Implementation per the technical specification within set boundaries | Does not change architecture or other people's modules |
| Reviewer | Checking compliance with the technical specification and criteria | Does not rewrite code instead of the executor |
| Tester / doc-keeper | Checks, documentation, runbook | Does not expand the scope of the task |

A role is not a job title or an agent's "personality." It is a set of authority and output artifacts. If a role has no output, the role does not exist.

## Responsibility Diagram

```
            ┌───────────────────────┐
            │       ARCHITECT       │
            │ decisions + acceptance│
            └───────┬───────────────┘
                    │ spec, boundaries
        ┌───────────▼───────────┐
        │       EXECUTOR        │
        │ code, tests, report   │
        └───────────┬───────────┘
                    │ diff
        ┌───────────▼───────────┐
        │       REVIEWER        │
        │ criteria, guardrails  │
        └───────────┬───────────┘
                    │ verdict
        ┌───────────▼───────────┐
        │  TESTS / DOCUMENTATION│
        │ checks, runbook       │
        └───────────────────────┘
```

Arrows mean the transfer of an artifact, not subordination. The reviewer is not the executor's "boss"; they check the contract. The architect is not a "tsar"; they are responsible for ensuring that the contract exists.

## What Exactly the Architect Keeps

The list of the architect's decisions should be short and explicit. In the end-to-end project it is as follows:

1. **Module boundaries.** Which modules exist and what they are forbidden to import.
2. **Contracts.** Format of requests, responses, errors, events.
3. **Data model.** Entities, keys, invariants, migration policy.
4. **Stack and dependencies.** What is allowed, what is forbidden, who approves new additions.
5. **Non-functional requirements.** Performance, availability, security, logging.
6. **Executor permissions.** Which paths, commands, and external services are accessible.
7. **Acceptance.** Who closes the task and by which criteria.
8. **Evolution.** When the architecture can be changed and how this is recorded.

Everything else is delegated. If the architect starts choosing variable names, they stop having time to make the decisions that are truly expensive.

## The Cost of an Error at Different Levels

Architect errors grow more expensive nonlinearly. It helps to keep a table like this in mind:

| Level | Example error | Cost of fixing |
|---|---|---|
| Line of code | Wrong condition | Minutes |
| Function | Unclear responsibility | Hours |
| Module | Circular dependency | Days |
| Contract | Incompatible error format | Weeks |
| Data model | Missing invariant | Months |
| Roles and permissions | Agent changes other people's files | Loss of trust |

Hence the practical consequence: the architect's time should be spent on the lower rows of the table. Reviewing a variable name is a bad investment. Reviewing an error format is a good one.

## Artifacts as Proof of the Role

The architect exists not in conversations but in artifacts. The minimal set:

- `README.md` — how to run it and what it is;
- `ARCHITECTURE.md` — modules, data flows, boundaries;
- `docs/adr/` — accepted decisions with reasons;
- `docs/api.md` or OpenAPI — the contract;
- `docs/data-model.md` — entities and invariants;
- `docs/permissions.md` — the agent permission matrix;
- `docs/tasks/` — technical specifications and reports;
- `RUNBOOK.md` — what to do on failure.

If there is no document, there is no decision. There is only an intention that will vanish with the next executor.

## Architect Metrics

The architect measures not "the volume written" but manageability:

- the share of tasks accepted on the first review;
- the number of unrequested changes per task;
- the size of the diff relative to the technical specification;
- time from assignment to acceptance;
- the number of incidents caused by an unclear contract;
- the share of decisions recorded in an ADR.

These metrics are covered in Chapter 15. What matters here is only that they are measurable and do not require "vibes."

## Why "The Agent Will Do It" Is Not a Strategy

The phrase "let the agent figure it out" shifts the decision but not the responsibility. Responsibility remains with the person who launched the agent. If the agent chose the library, the API format, and the data schema, then the agent was the architect. It does not know the context, does not bear the consequences, and will not show up for the capstone defense.

A strategy sounds different: "the agent will perform the task within the boundaries I set, and I will accept the result by the criteria I defined." The difference between these formulations is the entire book.

## Example: One Task, Four Mandates

Task: add a status filter to the Ticket Service.

- **Architect** decides: the filter is the query parameter `status`, valid values come from the reference list, and on an unknown value the API returns `400` with the code `invalid_status`. The decision is recorded in the contract.
- **Executor** adds the parameter to the handler, the SQL condition, and a test for valid and invalid values. Does not change the DB schema and does not rename fields.
- **Reviewer** checks: the contract is respected, the error is in the common format, tests exist, there are no extra files.
- **Tester/doc-keeper** updates `docs/api.md` and the example in the README.

Nobody "improves" the filter into full-text search. This is not a ban on future improvement — it is a ban on unrequested improvement within the current task.

## Anti-example

The architect sets the task: "Add a status filter, see what works best." The executor decides it is better to build a universal filter builder, adds a library, changes the ticket list format, introduces a new endpoint, and "while at it" renames `status` to `state` for consistency. It works. But:

- the contract is broken for existing clients;
- the diff is ten times larger than the task;
- the reviewer cannot distinguish what is needed from what is incidental;
- the next task starts with untangling this chaos.

Formally, the executor did great. In fact, the architect failed to do their job.

## Template: One-Page Responsibility Map

Copy into `docs/ownership.md` and fill it in.

```
# Responsibility Map

## Architect decisions (not delegated)
- Module boundaries: ...
- API contracts: ...
- Data model: ...
- Stack and dependencies: ...
- Agent permissions: ...
- Acceptance: ...

## Delegated to the executor
- Implementation inside a module: ...
- Tests for own implementation: ...
- Local names and function structure: ...

## Requires escalation
- New module or dependency
- DB schema change
- Public contract change
- Guardrails change

## Role artifacts
- Architect: ADR, spec, acceptance verdict
- Executor: diff, tests, tskrun report
- Reviewer: checklist, verdict
- Doc-keeper: updated docs, runbook
```

## Exercise

Fill in the responsibility map for your current project. Constraint: one page. For each item in the "Architect decisions" section, indicate which document records it. If there is no document, mark it "create" and add a deadline.

Completion criterion: any new executor, after reading the map, can say what they may do without questions and what requires escalation.

## Self-check

**1. How does an architect's decision differ from an executor's decision?**

An architect's decision is one whose change affects several modules, a contract, data, or permissions. An executor's decision is local and cheaply reversible. The boundary runs not along "importance" but along the cost of a coordinated change.

**2. Why should one person not be the sole author and acceptor of the same task?**

Because acceptance is a check of compliance with an external criterion, not confirmation of one's own intentions. An author tends to see the intent rather than the result. Combining roles is acceptable in a learning project but must be a conscious exception, not the norm.

**3. What happens if roles exist but artifacts do not?**

The roles turn into labels. There will be no way to check whether the work was done and no basis for the next task. An artifact is what survives the conversation.

## FAQ

**Is the architect required to write code?**

No. They are required to own the decisions and the acceptance. In a small team they write code, but not in the tasks where they themselves accept the result. Otherwise the independence of checking is lost.

**Can one universal agent cover all roles?**

Technically yes, but then it cannot be used as a reviewer of its own work. The minimum is different sessions with different instructions and different context. Even better is different models or different people at acceptance.

**How many roles are needed at the start?**

Three: architect, executor, reviewer. The doc-keeper joins when documentation starts to lag, usually at the third or fourth task. More roles at the start is bureaucracy without benefit.

**Who is responsible if the agent makes a mistake?**

The one who issued the technical specification and accepted the result. Responsibility cannot be delegated to a tool. Execution can be delegated, but not the decision that the result is sufficient.

## Connection to the End-to-End Project

`docs/ownership.md` is added to the collection. This document will be refined later: Chapter 8 will add the permission matrix, Chapter 10 the team diagram, and Chapter 12 the task route. For now it is enough that the roles are named and separated.
# Part I. Architectural Foundation

# Chapter 2. KISS Architecture

## Problem

Simplicity is the most misunderstood term in software development. Some call simple "what I wrote quickly," others "what is familiar," and still others "what is trendy." As a result, under the guise of KISS there appear both flat dumps of logic and multilayered constructions "for the future."

The first breaks when the project grows: any change affects everything. The second breaks immediately: to add a field, you have to go through five layers and three interfaces. Neither option is simple — they are simply complex in different ways.

## KISS Rule

> **A simple solution solves the current task completely and does not get in the way of the next one. Everything that is not needed for the current task and has no verifiable reason is removed.**

This rule has three parts, and all three are mandatory:

1. **The current task is solved completely.** Simplicity does not excuse an incomplete job.
2. **The next task is not blocked.** The solution must not require demolition at the first extension.
3. **What is superfluous is removed.** An abstraction without a reason is also superfluous.

## Simplicity and Primitiveness

Primitiveness is the absence of boundaries. Simplicity is minimal but explicit boundaries. The difference is visible in an example.

**Primitive:** all ticket logic in one file `main.py`, SQL queries directly in handlers, a new error format every time.

**Simple:** three modules — `http`, `domain`, `repo`; each has one responsibility; errors in one format. There are few modules, but they exist.

```
┌─────────┐   ┌──────────┐   ┌────────┐
│  http   │──▶│  domain  │──▶│  repo  │
│ in/out  │   │  rules   │   │  SQL   │
└─────────┘   └──────────┘   └────────┘
```

The direction of the arrows matters: dependencies go inward, toward the rules. `domain` knows nothing about HTTP and does not import `repo` directly. This is not "clean architecture" for the sake of a term but the minimal condition for the rules to be testable without a server and a database.

## Modularity: What Counts as a Module

A module is a unit with explicit responsibility and an explicit boundary. A module has:

- **input** — public functions or endpoints;
- **output** — data, events, responses;
- **prohibitions** — what it is forbidden to import;
- **owner** — who makes decisions about changing it.

A module without prohibitions is not a module but a folder. A folder does not prevent importing anything from anywhere; a module does.

The minimal structure of the Ticket Service:

```
app/
  http/      # routes, input validation
  domain/    # rules: statuses, permissions, SLA
  repo/      # PostgreSQL access
  jobs/      # background tasks
  templates/ # HTML
  main.py    # application assembly
tests/
docs/
```

Dependency rules:

| Module | May import | Forbidden |
|---|---|---|
| `http` | `domain`, `repo` | `jobs` |
| `domain` | only the standard library | `http`, `repo` |
| `repo` | the DB driver | `http`, `domain` |
| `jobs` | `domain`, `repo` | `http` |

`domain` importing `repo` is a typical error: the rules start to depend on the database, and they cannot be tested without PostgreSQL. `domain` must receive data through arguments or through a narrow interface defined next to the rules.

## Coupling and Cohesion

**Coupling** is how much modules depend on each other. The less, the better.

**Cohesion** is how much the contents of a module relate to one task. The more, the better.

KISS architecture aims for "low coupling, high cohesion," but not fanatically. Complete independence of modules is achieved at the cost of duplication and extra transformations. The guideline is this: a change to one business rule should affect one module and its tests.

A practical test: name the module in one sentence without "and." If you get "the module of tickets and notifications and reports," it is not a module but a dump.

## The Price of Abstraction

Abstraction costs money. Every interface, layer, factory, and generalization:

- increases the number of files;
- requires understanding when read;
- creates a place for an error;
- often exists in a single instance.

An abstraction is justified if at least one condition holds:

1. **There are two or more real consumers today**, not "someday."
2. **There is a requirement that cannot be met without it** — for example, substituting the implementation in tests.
3. **It isolates external instability** — a payment provider, the file system, time.
4. **It is already a platform standard** and its absence would surprise a maintainer.

"May come in handy" is not on the list. "That is how big companies do it" is not either.

### Example of a Justified Abstraction

SLA rules determine whether a ticket is overdue. Tests cannot wait for real time, so `domain` receives the current time `now` as an argument. This is not "a layer for the sake of a layer" but a condition of verifiability.

```python
# domain/sla.py
def is_overdue(created_at, priority, now):
    hours = {"low": 72, "normal": 24, "high": 4}[priority]
    deadline = created_at + timedelta(hours=hours)
    return now > deadline
```

In production `datetime.utcnow` is passed, in tests a fixed date. The abstraction is minimal and has a consumer.

### Example of an Unjustified Abstraction

`TicketRepositoryFactoryProvider` with the interface `ITicketRepository`, a single implementation, and one call. This is not flexibility but decoration. If a second database appears tomorrow, it will be added at the same time the requirement appears.

## When Complexity Is Justified

Complexity is justified when it buys a verifiable property. The wording "buys" matters: complexity must have a measurable result.

| Complexity | What it buys | How to verify |
|---|---|---|
| Separate `domain` module | Rule tests without DB and HTTP | Tests run in < 1 s |
| Task queue | Asynchronous processing | API latency does not grow |
| Cache | Read speed | p95 response time |
| API versioning | Client compatibility | The old client works |
| Circuit breaker | Resilience to failure | Test with a failing service |

If the property cannot be verified, the complexity is not proven. This does not mean it is useless; it means the decision was made without proof and must be marked as an assumption.

## Rule of Three

Do not generalize before the third case. Two similar places is a coincidence; three is a pattern. The rule of three protects against premature interfaces while not forbidding extracting shared code once it has truly manifested.

Caveat: the rule of three does not apply to security, money, and data. There duplication is more dangerous than abstraction.

## Simplifying an Overcomplicated Scheme

A typical "for growth" scheme:

```
Controller → Service → Facade → UseCase
   → Command → Handler → Repository → DAO
   → Mapper → DTO → Entity → ORM → DB
```

For a CRUD ticket, that is nine layers. Simplification:

```
HTTP handler → domain function → SQL query
```

What is lost? Almost nothing for the current task. What is gained? The ability to read the request path in a minute and change it in one place. When several transports or complex transactions appear, the layers will be added where needed, not in advance.

Simplification algorithm:

1. List all layers and their single consumers.
2. Remove layers that only pass data through without transformation.
3. Merge layers with the same reason to change.
4. Keep boundaries where there are different reasons to change or external instability.
5. Run the tests; if behavior has not changed, the simplification is correct.

## Anti-example: "KISS" as an Excuse for a Dump

The architect says: "We use KISS, no layers." As a result, the HTTP handler contains SQL, a permissions check, SLA calculation, email sending, and HTML rendering. There are no tests because "it's all simple." A month later, adding a new status breaks email sending, and fixing the email breaks SLA calculation.

This is not KISS. This is the absence of architecture. Simplicity is measured not by the number of files but by the predictability of change.

## Template: Module Architecture Sheet

For each module, a short sheet is filled in:

```
# Module: domain

## Responsibility
Ticket lifecycle rules: status transitions,
SLA calculation, permission checks for an action.

## Public input
- can_transition(ticket, action, actor) -> bool
- is_overdue(created_at, priority, now) -> bool
- apply_transition(ticket, action, actor, now) -> Ticket

## Dependencies
- Python standard library
- No imports from http, repo, jobs

## Invariants
- A closed ticket does not change status
- Transition to "closed" records closed_at
- An executor cannot close someone else's ticket

## Reason to change
Change of business rules.

## Verification
tests/domain/*, no DB and network.
```

## Exercise

Take your project's scheme (or the scheme from the beginning of the chapter) and do the following:

1. List all layers and modules.
2. For each, indicate the reason to change and the consumer.
3. Remove or merge anything that has no separate reason to change.
4. For each remaining module, fill in the architecture sheet.
5. Write down one complication you consciously kept and the property it buys.

Criterion: every complication has a reason and a check. Not a single "for the future" without an "assumption" mark.

## Self-check

**1. How does KISS differ from "do it faster"?**

Speed is a property of the process, KISS is a property of the structure. A fast solution can be complex (for example, copying code into five places). KISS requires that the solution fully solves the task, does not block the next one, and contains no superfluous parts. Speed is not part of the definition.

**2. Is a module with one consumer always superfluous?**

No. A module is justified if it isolates external instability, ensures verifiability, or has a separate reason to change. A single consumer is not a verdict in itself but requires an explanation.

**3. Why should `domain` not import `repo`?**

Because then the rules depend on the storage method. Testing the rules would require a database, and changing the storage would affect the business logic. Data must come into `domain` from outside, through arguments or a narrow interface.

**4. How do you check that an abstraction is justified?**

Name the property it buys and how to verify it. If the property is formulated only as "flexibility" or "for the future," the abstraction is not proven.

## FAQ

**Our project is small. Do we need modules?**

Yes, but minimal ones. Even three folders (`http`, `domain`, `repo`) give predictability. The question is not size but ensuring that a change has one obvious place.

**Will KISS slow down development?**

The first task — perhaps by a few minutes. The tenth — it will speed up, because you will not have to untangle the consequences of improvisation. KISS optimizes the cost of change, not the cost of the first commit.

**What to do with legacy where everything is already tangled?**

Do not rewrite it entirely. Isolate one boundary, cover it with tests, then move to the next. Each step is a separate task with a criterion. A complete rewrite without a technical specification is the worst kind of unrequested change.

**Can we use "clean architecture"?**

Yes, if it solves your task and you can explain every layer. For a CRUD service it is usually excessive. For a project with several transports and a complex domain, it is justified. The decision is recorded in an ADR.

## Connection to the End-to-End Project

Three modules and import rules appear in `ARCHITECTURE.md`. Architecture sheets appear in `docs/modules/`. These documents will become the basis for guardrails in Chapter 8: it is the import rules that turn into verifiable prohibitions for the agent.
# Chapter 3. Requirements and Quality Attributes

## Problem

"A good application" is not a requirement. "Fast," "convenient," "reliable" are not either. As long as a requirement cannot be verified, it can neither be fulfilled nor accepted. The executor fills the void with their own idea of good, the architect rejects the result by taste, and both consider each other incompetent.

The second problem is mixing levels. The user wants to "see their tickets." The business wants "not to lose requests." The engineer wants "p95 under 300 ms." These are different types of requirements, and they are verified differently. If you dump them into one list, priorities become unresolvable.

## KISS Rule

> **A requirement exists only in the form "condition → behavior → verification." Anything that cannot be verified is reformulated or removed.**

The three parts are mandatory. Without a condition, a requirement turns into a slogan. Without verification, into a wish. Without behavior, into a riddle.

## Three Levels of Requirements

| Level | Question | Example |
|---|---|---|
| User | What does a person need? | "I see my team's tickets" |
| Functional | What does the system do? | "GET /tickets?team=… returns a list" |
| Quality (NFR) | How well? | "p95 response < 300 ms at 50 RPS" |

A user requirement answers "why," a functional one answers "what," and a quality one answers "how well." All three are needed but are not mixed on one line.

## User Stories and Their Boundaries

Story format:

```
As a <role>, I want <action>, so that <value>.
```

Example: "As a support employee, I want to see my team's tickets so that I am not distracted by other people's."

A story is useful for understanding value but insufficient for implementation. It contains no rules, errors, or criteria. Therefore the story is supplemented with acceptance scenarios.

## Acceptance Criteria: Given / When / Then Format

An acceptance criterion is a verifiable statement about behavior.

```
Given: a support employee with the role agent
When: they open the ticket list
Then: they see only their team's tickets
And: they see their statuses and creation dates
```

A strong criterion has the properties:

- **unambiguous** — two people will understand it the same way;
- **observable** — the result is visible from outside;
- **independent** — does not require knowledge of internals;
- **finite** — has a completion condition.

A weak criterion: "the list works correctly." A strong one: "when there are no tickets, the text 'No tickets yet' and a create button are displayed."

## Quality Attributes (NFR)

NFR stands for non-functional requirements. They are rarely visible to the user directly but determine whether the system will be usable. For a learning project, six attributes are enough.

| Attribute | Requirement | How to verify |
|---|---|---|
| Performance | p95 of the list < 300 ms at 50 RPS | Load test |
| Availability | 99.5% during working hours | Monitoring over a month |
| Security | Someone else's ticket is inaccessible by ID | Authorization test |
| Observability | Every request has a request_id | Log check |
| Maintainability | A new developer launches it in 30 min | Walkthrough via README |
| Recoverability | A backup is restored in 2 h | Practice restore |

Every NFR has a number, a condition, and a verification method. "Reliability" without a number is not an NFR but a mood.

### How to Choose Numbers

Numbers are not pulled out of thin air. There are three sources:

1. **Actual behavior** — measure the current system.
2. **Business requirement** — for example, a support SLA of 4 hours.
3. **Industry practice** — for example, p95 instead of the average.

If the source is unknown, the number is marked as an assumption and revisited after the first measurements. This is more honest than pretending that 300 ms is an objective truth.

### Why p95 and Not the Average

The average hides the tail. If 95% of requests take 100 ms and 5% take 5 seconds, the average may look acceptable, but users will suffer regularly. p95 shows the experience of the "almost worst" case. For a learning project, p95 and p99 are enough.

## Quality Scenarios

An NFR is verified by a scenario: stimulus → response → measure.

```
Stimulus: 50 simultaneous list requests
Response: the server responds without errors
Measure: p95 < 300 ms, error rate < 0.1%
```

The scenario turns into a test or a verification procedure. If neither is possible, the requirement is reformulated.

## Constraints

A constraint is a condition that cannot be violated, even if one wants to. Constraints are not discussed within a task; they set the frame.

Examples for the Ticket Service:

- one application server, no horizontal scaling at the start;
- PostgreSQL is the only storage;
- no external queues;
- personal data does not get into logs;
- infrastructure budget is up to 20 dollars a month.

Constraints are recorded separately from requirements. Otherwise the executor will start "solving" the constraint instead of the task.

## Prioritization

Not all requirements are equal. A simple scale:

| Priority | Meaning | Rule |
|---|---|---|
| Must | Without this, release is impossible | Included in the current scope |
| Should | Important, but there is a workaround | Next iteration |
| Could | Nice to have | Only if there is spare capacity |
| Won't | Consciously not doing | Recorded so as not to return to it |

"Won't" is the most underrated item. It protects against endless scope creep and against an agent that "while at it" added a feature.

## Traceability

Every requirement has an identifier. Every task references a requirement. Every test references a criterion. This is called traceability.

```
REQ-12  Team ticket list
  └── TASK-07  Implement the team filter
        ├── TEST-21  Employee sees their tickets
        └── TEST-22  Someone else's ticket is not visible
```

Without identifiers, the link exists only in the architect's head. With them, it is in the documents and in the agent's report.

## Example: A Requirement for the End-to-End Project

```
REQ-05. Closing a ticket

Condition:
  The ticket is in the "in_progress" status.
  The user is the ticket author or an administrator.

Behavior:
  POST /tickets/{id}/close moves the ticket to "closed",
  records closed_at and the author of the closure.
  Closing again returns 409 conflict.

Verification:
  - test: successful closing changes the status and time;
  - test: closing again returns 409;
  - test: an unrelated user gets 403;
  - manual check: the status is visible in the interface.
```

This requirement can be fulfilled without guesses. It has a role, a condition, an action, a result, and a verification method.

## Anti-example: "Make It Convenient"

Spec: "Make a convenient ticket list with filters and sorting." The executor adds ten filters, sorting by all fields, saving state in localStorage, and infinite scrolling. Half of it is not needed, some conflicts with performance requirements, and there are no acceptance criteria. The review turns into an argument about taste.

Replacement: three specific filters (status, priority, team), sorting by creation date, pagination of 20, criteria in Given/When/Then, NFR on p95. Everything else goes to "Won't" with a reason.

## Template: Requirement Card

```
ID: REQ-__
Name: ___
Priority: must / should / could / won't

User value:
  As ___, I want ___, so that ___.

Condition:
  ___

Behavior:
  ___

Errors and boundaries:
  - invalid input → ___
  - no permissions → ___
  - duplicate → ___

Acceptance criteria:
  - Given ___, when ___, then ___
  - Given ___, when ___, then ___

NFR:
  - ___

Constraints:
  - ___

Traceability:
  - Tasks: ___
  - Tests: ___
```

## Exercise

Make a list of 8–12 requirements for the Ticket Service: creation, list, view, assignment, status change, comment, closing, admin panel. For each:

1. Fill in the requirement card.
2. Write at least two acceptance criteria.
3. Specify at least one constraint or error.
4. Mark the priority.
5. Put three features you are consciously not doing into "Won't."

Criterion: every requirement is verifiable, each has an ID, none contains the words "convenient," "beautiful," or "optimal" without a number.

## Self-check

**1. Why is "the system must be fast" not a requirement?**

There is no number, condition, or verification method. It is unclear what counts as fast, under what load, and how to measure it. A requirement becomes verifiable only after a formulation like "p95 < 300 ms at 50 RPS."

**2. Why is the "Won't" section needed?**

It records conscious refusals. Without it, scope grows and the executor considers a missing feature an oversight. "Won't" protects the release boundaries and prevents unrequested improvements.

**3. How does an NFR differ from a functional requirement?**

A functional requirement describes what the system does. An NFR describes how well it does it: speed, availability, security, observability. An NFR is verified by a quality scenario, not by the presence of a feature.

**4. What does traceability give?**

The link between a requirement, a task, and a test. It allows you to prove that everything stated is implemented and verified, and to find the consequences of a requirement change. Without it, the link exists only in memory.

## FAQ

**How many acceptance criteria are needed per requirement?**

At least two: a success scenario and one boundary or error. For complex requirements, one per each rule. There should be no more criteria than needed for unambiguity.

**Can requirements be written after the code?**

Yes, but that is already post-hoc documentation, not management. It records what turned out and does not protect against improvisation. For a learning project, order matters: requirement → task → code.

**What if the business does not give numbers for NFRs?**

Offer three options with different costs and record an assumption. For example: 300 ms at the current load, 100 ms with a cache, 50 ms with a separate service. The decision is made by the product owner, not the executor.

**Are NFRs needed for a learning project?**

Yes, but minimal ones. The six attributes from the table above are enough to learn how to formulate and verify. Without them, the project remains a demo, not a system.

## Connection to the End-to-End Project

`docs/requirements.md` appears with 8–12 cards and a "Won't" table. The acceptance criteria will become the basis for tasks in Chapter 7, and the NFRs the basis for checks in Chapter 9 and metrics in Chapter 15.
# Chapter 4. Choosing the Stack and Boundaries

## Problem

Choosing a stack turns into a religious war. One side insists on a familiar framework, another on a trendy one, and a third on what "looks good on a résumé." The result is a "zoo": three languages, two databases, four libraries for the same task, and nobody remembers why.

There is also the opposite extreme: the stack is chosen once and never revisited. The project changes, but the decisions stay. A year later, the architecture rests on an outdated dependency that cannot be updated because of incompatibility.

## KISS rule

> **The stack is chosen by the task's criteria, not by taste. Every dependency has an owner, a reason, and a removal cost. Any change of decision is recorded in an ADR.**

The rule has three parts: criteria, reason, recording. Without criteria, the choice is arbitrary. Without a reason, a dependency cannot be distinguished from a habit. Without an ADR, the decision is forgotten.

## Stack selection matrix

A matrix is not a vote. It is a way to see the cost of an option. Criteria are set before the comparison.

For the Ticket Service, the criteria are:

| Criterion | Weight | What we check |
|---|---|---|
| Development speed | 3 | Can an MVP be built in weeks |
| Team familiarity | 3 | Who will be able to maintain it |
| Cost of ownership | 2 | Hosting, updates, people |
| Ecosystem maturity | 2 | Libraries, answers, LTS |
| Performance | 1 | Is it sufficient for 50 RPS |
| Hiring and replaceability | 1 | Is it easy to find a specialist |

Weights are the project's priorities, not the truth. They can be changed, but before the comparison, not after.

### Comparison example

| Option | Score | Comment |
|---|---|---|
| Python + FastAPI + PostgreSQL | 26 | Fast start, good ecosystem |
| Node + Express + PostgreSQL | 22 | Familiar, but less typing |
| Go + net/http + PostgreSQL | 18 | Fast, but slower to develop |
| PHP + Laravel + MySQL | 20 | Mature, but the team does not know it |

Scores do not decide. They structure the conversation. If an option with a lower score wins on one critical criterion, that is recorded separately.

## Conventional defaults

A default is a reasonable default choice that needs no discussion for every task. Defaults reduce decision cost and cut down on the "zoo."

An example set for an educational project:

| Area | Default | Exception requires |
|---|---|---|
| Language | Python 3.12 | ADR |
| Web framework | FastAPI | ADR |
| DB | PostgreSQL | ADR |
| Migrations | Alembic | ADR |
| Tests | pytest | ADR |
| Logs | structlog / JSON | ADR |
| Formatting | ruff | Nothing, local |
| HTTP client | httpx | ADR |

A default does not mean "forever." It means "discussed only when deviating." This saves time and makes decisions predictable.

## Cost of ownership

A dependency costs more than installation time. It has a full cost:

- updates and vulnerabilities;
- onboarding new participants;
- compatibility with other dependencies;
- image size and build time;
- license restrictions;
- risk of the project being abandoned.

Practical rule: before adding a library, answer three questions.

1. What task does it solve, and could it be solved with 20 lines of code?
2. Who will update it a year from now?
3. What happens if it stops being maintained?

If the answers are inconvenient, the dependency is not added.

### Ban on unjustified dependencies

A new dependency is an architectural decision. It requires:

- a reason (what task it solves);
- an alternative (what it would be like without it);
- a cost (size, license, updates);
- an owner (who is responsible).

For an agent, this means: adding a dependency is always an escalation. Even if the package is "obviously useful."

## Boundaries: what is in the MVP

The stack is not just libraries, but also functional boundaries. At the start, the Ticket Service includes:

- creating and viewing tickets;
- assigning an executor;
- changing status;
- comments;
- basic roles;
- an admin list;
- background escalation of overdue tickets;
- logging and tests.

It does not include:

- notifications by email and messengers;
- file attachments;
- full-text search;
- integrations with external trackers;
- a mobile app;
- multilingual support.

Boundaries are recorded in writing. Otherwise, the "Won't" from Chapter 3 will be forgotten by the third task, and the agent will add attachments "while it's at it."

## ADR: an architectural decision with a reason

An ADR (Architecture Decision Record) is a short document recording one decision: context, options, choice, consequences. An ADR does not describe the whole architecture; it explains why it is the way it is.

Structure:

```
# ADR-001. Choosing the web framework

Status: accepted
Date: 2026-01-15

## Context
We need an HTTP API and server-side rendering.
The team knows Python. Load is up to 50 RPS.

## Options considered
1. FastAPI — fast start, typing, OpenAPI.
2. Flask — simpler, but less typing.
3. Django — more features, higher threshold.

## Decision
FastAPI + Jinja2.

## Consequences
+ Automatic OpenAPI schema.
+ Validation via Pydantic.
- An ASGI server is needed (uvicorn).
- Fewer built-in features than Django.

## Verification
p95 < 300 ms under educational load.
```

An ADR should be short: one or two pages. If it is longer, it likely mixes several decisions.

### ADR statuses

| Status | Meaning |
|---|---|
| proposed | Under discussion, do not apply |
| accepted | In effect |
| deprecated | In effect, but will be replaced |
| superseded | Replaced by another ADR |
| rejected | Considered and rejected |

Rejected ADRs are kept too. They explain why a decision was not made and protect against rehashing.

## How many ADRs are needed

For an educational project, 5–7 are enough:

1. web framework;
2. database and access to it;
3. authentication and sessions;
4. API error format;
5. background tasks;
6. logging and request_id;
7. module boundaries (if the decision is not obvious).

More — if there are real forks in the road. Fewer — if the project is trivial. The number of ADRs is not a quality metric; the metric is the absence of decisions without a reason.

## Example: an ADR for background tasks

```
# ADR-005. Background tasks without an external queue

Status: accepted

## Context
We need reminders about overdue tickets and escalation.
Load is low. An external queue would complicate operations.

## Options
1. Celery + Redis — powerful, but extra services.
2. A periodic in-process worker — simple.
3. Cron + a separate script — even simpler.

## Decision
A periodic worker in a separate process,
started with `python -m app.jobs.worker`.
Stop condition: processes no more than 100 tickets per cycle.

## Consequences
+ No Redis and no broker.
+ Easy to run locally.
- No exactly-once guarantee.
- Multiple instances require locking.

## Verification
Test: the worker processes an overdue ticket once
within a single run.
```

## Anti-example: a stack "as in the article"

An architect chooses Kubernetes, Kafka, microservices, and GraphQL for a service with 100 users. Each decision individually is defensible; together they are not. The team spends weeks on infrastructure, the MVP is not ready, and the cost of ownership exceeds the product's value.

Replacement: one process, one database, an HTTP API, a periodic worker. When load or requirements change, an ADR for the change will appear. Not sooner.

## How to defend a decision

Defending a stack before another architect means answering four questions:

1. **Why this option?** — criteria and matrix.
2. **What do we lose?** — honest downsides.
3. **When will we revisit it?** — change triggers.
4. **How will we verify it?** — a metric or a test.

If there is no answer to any question, the decision is not ready. This is not a ban on intuition; it is a requirement to formalize it.

## Template: dependency selection checklist

```
[ ] The task is stated without mentioning a library
[ ] A solution without the dependency has been considered
[ ] Alternatives and the reason for rejection are stated
[ ] Cost of ownership is estimated
[ ] An owner is assigned
[ ] A revision trigger is defined
[ ] An ADR or a decision log entry is created
[ ] Guardrails are updated (if the dependency changes permissions)
```

## Exercise

1. Fill in the selection matrix for your project: 5 criteria with weights, 3 stack options.
2. Write ADR-001 for the web framework using the template.
3. List five conventional defaults and the condition under which each can be changed.
4. Add one dependency that you consciously do not adopt and explain why.

Criterion: the decision can be defended before another architect without resorting to "that's how it's done."

## Self-check

**1. Why are weights needed in the selection matrix?**

They fix the project's priorities before comparing options and prevent tailoring the criteria to the desired answer. Without weights, the matrix turns into a list of pros and cons where the louder person wins.

**2. How does an ADR differ from architectural documentation?**

An ADR records one decision and its reasons. ARCHITECTURE describes the current structure of the system. An ADR answers "why," ARCHITECTURE answers "what." Both are needed, but they do not replace each other.

**3. Why is adding a dependency an escalation for an agent?**

Because a dependency affects security, builds, licenses, and maintenance. This decision goes beyond the boundaries of a single task. An agent can propose a dependency, but cannot add it without approval.

**4. What should be done if the chosen stack turns out to be unsuccessful?**

Record the problem, estimate the cost of switching, write an ADR for the replacement, and perform the migration in tasks. Do not rewrite everything "along the way" within another task.

## FAQ

**Must a popular stack be used?**

No. Popularity lowers the cost of hiring and finding answers, but it does not replace criteria. For an educational project, team familiarity and the speed of testing hypotheses matter more.

**Can a default be changed without an ADR?**

Yes, if the change is local and reversible: for example, switching from `black` to `ruff format`. If a contract, data, or operations change, an ADR is mandatory.

**How many options should be compared?**

Three. One is not a choice, two is an argument, three is a comparison. More than three usually adds no information, but adds time.

**Is an ADR needed for rejecting a technology?**

Yes, if the rejection was discussed and may come up again. A short note "considered X, rejected for reason Y" saves future meetings.

## Connection to the end-to-end project

`docs/adr/001-stack.md` and a defaults table in `ARCHITECTURE.md` appear. In Chapter 8, these decisions become part of the guardrails: the agent will be forbidden to add dependencies or change the framework without escalation.
# Chapter 5. Minimal Documentation Set

## Problem

Documentation either does not exist or grows to a state where nobody reads it. In the first case, a new executor asks the same questions over and over. In the second, documents contradict each other and cannot be trusted.

An agent makes the problem worse: it reads documentation literally. If the README says "run via Docker" but the Dockerfile is outdated, the agent will follow the outdated instruction and will not notice the contradiction. A human would ask; an agent does not.

## KISS rule

> **Only what changes decisions is documented. Every document has a question it answers and an owner who updates it.**

If a document does not change a single decision, it is not needed. If a document has no owner, it will go stale. If it does not answer a specific question, it cannot be verified.

## Minimal doc set

For a Ticket Service–level project, nine documents are enough.

| Document | Question | Owner |
|---|---|---|
| README | How to run it, and what is it? | Executor / doc-keeper |
| ARCHITECTURE | What is it made of and how is it connected? | Architect |
| ADR | Why was it decided this way? | Architect |
| API contract | What does it accept and return? | Architect |
| Data model | What is stored and what are the invariants? | Architect |
| Task spec | What should be done in this task? | Architect |
| Decision log | What was decided along the way? | Architect |
| Runbook | What to do on failure? | Doc-keeper |
| Permissions | What are agents allowed to do? | Architect |

This set is enough for a new executor to start work without verbal guesswork. Everything else — as needed.

## README: the launch contract

The README answers five questions:

1. What is this project and what task does it solve.
2. How to run it locally.
3. How to run tests.
4. Where the documentation is.
5. What limitations exist.

A bad README describes the project's history and philosophy. A good one lets you run the commands and get a working application.

```
# Ticket Service

Internal service for handling requests.

## Quick start
    cp .env.example .env
    make install
    make migrate
    make run

Application: http://localhost:8000

## Tests
    make test

## Documentation
- Architecture: docs/architecture.md
- Decisions: docs/adr/
- API: docs/api.md
- Runbook: RUNBOOK.md

## Limitations
Single instance, PostgreSQL, no external queues.
```

The commands must work. A README that has not been verified is a lie with formatting.

## ARCHITECTURE: a map, not a novel

ARCHITECTURE describes:

- the system context (who the user is, what is outside);
- modules and their responsibilities;
- dependency rules;
- data flows;
- key invariants;
- links to ADRs.

Length — 3–7 pages. If longer, history or implementation details probably got in.

Context diagram:

```
┌──────────┐      ┌───────────────┐
│ Employee │─────▶│ Ticket Service│
└──────────┘      └───────┬───────┘
                          │
┌──────────┐      ┌───────▼───────┐
│  Admin   │─────▶│ PostgreSQL    │
└──────────┘      └───────────────┘
```

Module diagram:

```
http ──▶ domain ──▶ repo ──▶ PostgreSQL
  │         ▲
  └─────────┘ (calls only, not imports)
jobs ──▶ domain, repo
```

The diagram must contain only elements that exist in the code. Decorative rectangles "for the future" are forbidden: an agent will perceive them as guidance.

## API contract: a single source of truth

An API contract is not examples in a chat. It is a file from which clients and checks are generated. For HTTP, OpenAPI is convenient, but a table with a full description will also do.

Minimum for each endpoint:

- method and path;
- parameters and their types;
- request body;
- success response;
- errors;
- status codes;
- example.

OpenAPI fragment:

```yaml
paths:
  /tickets:
    get:
      parameters:
        - name: status
          in: query
          schema:
            enum: [new, in_progress, closed]
      responses:
        "200":
          description: List of tickets
        "400":
          description: Invalid status
```

The contract is updated before implementation, not after. If an executor discovers that the contract is incomplete, they stop and ask — they do not invent a format.

## Data model: entities and invariants

A data model describes not only tables, but also rules that the database cannot express alone.

```
tickets
  id            uuid, pk
  title         text, not null, 3..120
  description   text, not null
  status        text, not null
  priority      text, not null
  team_id       uuid, fk
  assignee_id   uuid, fk, null
  created_at    timestamptz
  closed_at     timestamptz, null
```

Invariants:

- `status` accepts only values from the reference list;
- `closed_at` is filled if and only if the status is `closed`;
- `assignee_id` references a user from the same team as the ticket;
- deleting a ticket is forbidden; archiving is used.

Invariants matter more than types. The type `text` does not prevent writing garbage; an invariant does.

## Task spec: one document per task

A task's technical specification (spec) is a separate document, not a chat message. Its structure is covered in Chapter 7. What matters here is its location: `docs/tasks/TASK-07.md`. The spec lives next to the report `TASK-07-report.md` so that history can be reconstructed.

## Decision log: short notes along the way

Not every decision deserves an ADR. Small decisions — choosing a field name, sort order, date format — are recorded in the log.

```
2026-02-03  Date format in the API — ISO 8601 UTC.
            Reason: unified parsing on the client.
2026-02-04  Pagination — offset/limit, not cursor.
            Reason: data volume is small, simplicity matters more.
```

The log protects against repeated discussions and explains to the agent why the "obvious" option was not chosen.

## Runbook: actions on failure

A runbook is not an architecture description, but a step-by-step instruction. It answers the questions:

- how to understand that something broke;
- which logs to check;
- what to restart;
- how to roll back a migration;
- whom to notify;
- how to verify recovery.

```
## Scenario: API returns 500

1. Check health: GET /healthz
2. Look at the last 100 lines of the log:
   make logs | tail -100
3. Find the request_id from the user's response.
4. Check the DB connection: make db-check
5. If the DB is unavailable — see the "DB" section.
6. If the error is in the code — roll back the last deploy.
```

A runbook is written for a tired person at 3 a.m. Short steps, verifiable commands, no philosophy.

## Doc drift: how documentation goes stale

Doc drift is a divergence between documents and code. Causes: changing code without documentation, changing documentation without code, copying examples.

Measures against drift:

1. **An owner for every document.** Without an owner, there is no update.
2. **A check in review.** The checklist asks: "Which documents are affected?"
3. **Executable examples.** Commands from the README are verified in CI.
4. **Links, not copies.** Instead of copying a diagram, link to the file.
5. **Regular revision.** Once per iteration — 15 minutes for a check.

Documentation that cannot be trusted is worse than none: it creates false confidence.

## Anti-example: documentation for the checkbox

A project has 40 pages of Confluence, of which 30 describe the original idea, 8 are outdated diagrams, and 2 are current. A new developer reads everything, starts up according to an outdated instruction, wastes a day, and stops trusting the documentation.

Replacement: a README with working commands, a 5-page ARCHITECTURE, an ADR, a contract, a data model, a runbook. Everything else is deleted or archived with a "historical" label.

## Template: doc-set checklist

```
[ ] README: launch verified on a clean machine
[ ] ARCHITECTURE: modules match the code
[ ] ADR: every expensive decision has a record
[ ] API: contract updated before implementation
[ ] Data model: invariants are listed
[ ] Task specs: every task has a file
[ ] Decision log: disputed details are recorded
[ ] Runbook: three failure scenarios are described
[ ] Permissions: the permissions matrix is current
[ ] Every document has an owner
```

## Exercise

Assemble the doc set for your project:

1. Create the nine files from the table.
2. Fill in the README so that the commands run.
3. Write a 3–5 page ARCHITECTURE with a module diagram.
4. Start a decision log and add three entries.
5. Conduct a revision: delete or archive documents that do not change decisions.

Criterion: a new executor can start work having read only the README and ARCHITECTURE. If they need a verbal answer, the documentation is missing something.

## Self-check

**1. Why must every document have an owner?**

Because updating is an action, not a property. Without an assigned owner, a document goes stale at the first code change. The owner does not have to write everything themselves; they are responsible for it being current.

**2. How does ARCHITECTURE differ from an ADR?**

ARCHITECTURE describes the current structure: modules, connections, invariants. An ADR records the history of decisions: why this particular way was chosen and what was rejected. ARCHITECTURE answers "what," an ADR answers "why."

**3. Why is a decision log needed if there are ADRs?**

ADRs are for expensive decisions. Small decisions do not deserve a separate document, but they recur and cause arguments. The log records them in one line and protects against "why not the other way around?"

**4. How to fight doc drift?**

Owners, a check in review, executable examples in CI, links instead of copies, and regular revision. The main thing is to treat documentation as part of the task, not as a separate activity "when there is time."

## FAQ

**Documentation takes time. Wouldn't it be easier without it?**

On the first task — maybe. On the fifth — no: time goes into repeated explanations and sorting out wrong guesses. A nine-file doc set is an investment in predictability, not in reporting.

**Who should write documentation?**

The one who changes behavior. The architect — ARCHITECTURE, ADRs, and contracts. The executor — READMEs and reports. The doc-keeper — the runbook and revisions. An agent can prepare a draft, but responsibility remains with the owner.

**Is a separate documentation site needed?**

For an educational project — no. Markdown in the repository is enough and integrates better with an agent. A site will appear when people outside the team start reading the documentation.

**What to do with outdated documents?**

Archive them with an explicit label or delete them. Keeping current and outdated documents side by side is the worst option: the reader does not know what to believe.

## Connection to the end-to-end project

The full doc set appears: `README.md`, `ARCHITECTURE.md`, `docs/adr/`, `docs/api.md`, `docs/data-model.md`, `docs/decisions.md`, `RUNBOOK.md`, `docs/permissions.md` (a stub), `docs/tasks/`. These files will be used in every following chapter and will become part of the capstone.
# Part II. Designing for Agent Management

# Chapter 6. Contracts and Interfaces

## Problem

A human executor can clarify the response format along the way. An agent cannot: it either follows the document or makes things up. A made-up error format looks reasonable to its author and is incompatible with the rest of the system. A month later, clients depend on three different formats, and tests check whatever happened to come out.

A contract is a way to convey a decision without conveying code. As long as there is no contract, every implementation creates its own.

## KISS rule

> **Everything that crosses a module or process boundary is described by a contract before implementation. A contract has a single source of truth and a version.**

A boundary is HTTP, a call between modules, a write to the database, an event, a file. Everything that can be read "from outside" deserves a contract. Inside a function, a contract is not needed — types and tests are enough there.

## Three kinds of contracts

| Contract | What it records | Source of truth |
|---|---|---|
| API | Requests, responses, errors | OpenAPI / docs/api.md |
| Data | Schema, types, invariants | Migrations + data-model |
| Modules | Public functions, dependencies | ARCHITECTURE + code |

All three are needed. An API without a data model leaves it unclear what is stored. A model without module boundaries lets rules depend on the database. Modules without an API do not describe external behavior.

## API contract: minimal and complete

A good contract answers the questions that an executor would otherwise ask:

- which parameters are required;
- which values are allowed;
- what happens on an invalid value;
- what format the date has;
- what is returned when there is no data;
- how to distinguish "no permission" from "not found";
- what to do on a repeated operation.

### Ticket Service resources

```
GET    /tickets
POST   /tickets
GET    /tickets/{id}
PATCH  /tickets/{id}
POST   /tickets/{id}/assign
POST   /tickets/{id}/status
POST   /tickets/{id}/comments
GET    /admin/tickets
GET    /healthz
```

The list is deliberately short. Each endpoint has a single responsibility. There is no `/tickets/{id}/do-everything` and no nested actions without a reason.

### Success response format

```json
{
  "data": {
    "id": "8f14e45f",
    "title": "Report won't open",
    "status": "new",
    "priority": "normal",
    "created_at": "2026-02-03T10:15:00Z"
  }
}
```

The `data` wrapper separates the payload from metadata. For lists, `meta` is added:

```json
{
  "data": [ ... ],
  "meta": { "total": 42, "limit": 20, "offset": 0 }
}
```

The wrapper is a decision, not an accident. It is recorded in the contract and does not change from endpoint to endpoint.

### Error format

A unified error format is one of an architect's most valuable decisions. It lets the client handle failures in the same way and keeps the agent from inventing responses.

```json
{
  "error": {
    "code": "invalid_status",
    "message": "Unknown status: done",
    "request_id": "req-7f3a",
    "details": { "allowed": ["new","in_progress","closed"] }
  }
}
```

Rules:

- `code` — machine-readable, stable, in English, in snake_case;
- `message` — human-readable, not used for logic;
- `request_id` — for correlation with logs;
- `details` — optional structured data;
- the HTTP code matches the error category.

### Error code table

| HTTP | code | When |
|---|---|---|
| 400 | invalid_request | Invalid syntax or parameter |
| 401 | unauthorized | No session or session expired |
| 403 | forbidden | No permission for the object |
| 404 | not_found | The object does not exist |
| 409 | conflict | Status violated or duplicate |
| 422 | validation_failed | Business validation error |
| 500 | internal_error | Unexpected failure |

The codes do not duplicate HTTP, but refine the reason. `403 forbidden` and `404 not_found` are separated deliberately: hiding the existence of other people's tickets is allowed, but then it is recorded in the contract.

### Idempotency

A repeated operation must not create a duplicate. To create a ticket, the `Idempotency-Key` header is used. The contract describes the behavior:

- the first request creates a ticket and stores the key;
- a repeat with the same key returns the same result;
- a repeat with the same key and a different body — `409 conflict`.

Without this rule, the agent will create a second ticket on a repeat, and nobody will understand why.

## Versioning

An API version is needed when clients do not update at the same time as the server. For an internal service, one rule is enough: breaking changes are introduced via a new `/v2` prefix or through a compatibility period.

| Change | Breaking? | Action |
|---|---|---|
| New optional field | No | Release |
| New enum value | Yes, for strict clients | Agree |
| Field removal | Yes | New version |
| Type change | Yes | New version |
| New endpoint | No | Release |

A version is not a ritual. It is needed where there are external consumers. For an internal API, it is enough to have a compatibility policy, but it must be written down.

## Data contracts

A data contract describes what is in storage and which rules must not be violated.

```sql
CREATE TABLE tickets (
  id           uuid PRIMARY KEY,
  title        text NOT NULL,
  description  text NOT NULL,
  status       text NOT NULL,
  priority     text NOT NULL,
  team_id      uuid NOT NULL,
  assignee_id  uuid,
  created_at   timestamptz NOT NULL,
  closed_at    timestamptz,
  CONSTRAINT status_allowed CHECK (
    status IN ('new','in_progress','closed')
  ),
  CONSTRAINT closed_consistency CHECK (
    (status = 'closed') = (closed_at IS NOT NULL)
  )
);
```

Database constraints are the last line of defense. They do not replace domain checks, but they prevent impossible states from being written even if there is an error in the code.

### Invariants and their verification

| Invariant | Where it is verified |
|---|---|
| Status from the reference list | Domain + CHECK |
| closed_at is consistent | Domain + CHECK |
| Assignee from the same team | Domain + transaction |
| Cannot close someone else's ticket | Domain + test |

An invariant verified in only one place is vulnerable. Minimum two levels: a rule in the domain and a constraint in storage.

## Module boundaries

A module contract is a list of public functions and prohibitions.

```
# domain/public.py
can_transition(ticket, action, actor) -> bool
apply_transition(ticket, action, actor, now) -> Ticket
is_overdue(created_at, priority, now) -> bool
```

Everything not listed is considered internal. Importing an internal module from another module is a violation.

Forbidden dependencies are recorded explicitly:

```
domain does not import: http, repo, jobs, fastapi, sqlalchemy
repo does not import: http, domain
http does not import: jobs
```

These lines later turn into a CI check and a guardrail for the agent.

## Forbidden dependencies: why an explicit list is needed

A prohibition works only if it is named. "Do not create circular dependencies" is not a prohibition, because it is unclear what exactly to check. "`domain` does not import `repo`" is verifiable.

The list of prohibitions should be short. If there are thirty prohibitions, nobody will remember them. Start with the five most expensive ones.

## Example: a complete endpoint contract

```
POST /tickets/{id}/status

Purpose:
  Move a ticket to a new status.

Permissions:
  Author, assignee, or administrator.

Body:
  { "status": "in_progress" }

Success 200:
  { "data": { ...ticket... } }

Errors:
  400 invalid_status — value outside the reference list
  403 forbidden — no permission for the transition
  404 not_found — ticket does not exist
  409 conflict — transition forbidden from the current status
  422 validation_failed — closing without closed_at

Side effects:
  Event ticket.status_changed is recorded.
  On transition to closed, closed_at is filled.

Idempotency:
  Repeated transition to the same status — 200 with no changes.
```

Note: idempotency of a repeated transition is a deliberate contract refinement compared to the REQ-05 draft, where repeated closing returns 409 conflict.

Such a contract can be implemented without questions. If something is missing, the executor is obliged to stop and ask, not to figure it out on their own.

## Anti-example: a contract "by code"

There is no documentation. The response format is determined by what the ORM returned. Errors are exceptions with Russian text. One endpoint returns `{"items": [...]}`, another an array, a third `{"result": ...}`. The client handles each case separately. When adding a new endpoint, the agent copies a random sample and increases the inconsistency.

Replacement: one success format, one error format, a code table, a contract before code. Even if it seems like bureaucracy, it is cheaper than maintaining three formats.

## Template: contract checklist

```
[ ] Method, path, purpose
[ ] Permissions and roles
[ ] Parameters: types, requiredness, constraints
[ ] Request body with example
[ ] Success response with example
[ ] All errors with codes and HTTP statuses
[ ] Side effects
[ ] Idempotency
[ ] Date and identifier format
[ ] Version or compatibility policy
[ ] Link to tests
```

## Exercise

1. Describe contracts for three endpoints: creating a ticket, changing status, commenting.
2. Create a unified error format and a code table.
3. Describe a data model with two CHECK constraints.
4. List five forbidden dependencies.
5. Check: can an executor implement the endpoint without asking a single question about the format?

Criterion: the contract is complete enough that the agent does not invent a single field, error code, or date format.

## Self-check

**1. Why is the error format more important than the success format?**

Success is usually one, while errors are many, and they are handled by the client. A unified error format allows writing one handling logic and correlating failures with logs via `request_id`. Inconsistency in errors is more expensive than inconsistency in success responses.

**2. When is versioning needed?**

When there are external clients that do not update at the same time as the server, or when a change breaks an existing contract. For an internal API, an explicit compatibility policy is enough, but it must be written down.

**3. Why have database constraints if there are domain checks?**

Because code can bypass the domain, while the database cannot. A CHECK constraint protects against an impossible state on an error, migration, or manual intervention. Two levels of defense are cheaper than sorting out the consequences.

**4. What to do if the contract turns out to be incomplete during work?**

Stop, record the question, propose an option, and get the architect's decision. Complete the contract, then continue. A silent assumption is the worst option: it looks like work but creates hidden debt.

## FAQ

**Does contract-first slow down development?**

The first endpoint takes an hour longer. Every next one is faster, because there is no need to invent a format and redo clients. The contract pays off on the second or third task.

**Can a contract be generated from code?**

Yes, but that is post-hoc documentation. For managing an agent, a contract is needed before code. Generation is useful as a check: does the implementation match what was promised.

**Is GraphQL needed instead of REST?**

Only if there is a requirement for flexible client queries. For the Ticket Service, REST is simpler: fewer moving parts, simpler caching, simpler tests. The decision is recorded in an ADR.

**How to handle partial updates?**

PATCH with an explicit list of allowed fields and a rule: a missing field is not changed, `null` means clearing only where it is allowed. This is recorded in the contract; otherwise, the agent will choose the semantics convenient to it.

## Connection to the end-to-end project

`docs/api.md` (or OpenAPI), `docs/data-model.md`, and a section of prohibitions in `ARCHITECTURE.md` appear. In Chapter 7, contracts will become input for decomposition, in Chapter 8 the basis of guardrails, and in Chapter 9 the verification criteria.
# Chapter 7. Decomposition into Tasks

## Problem

The task "build a ticket service" is impossible not because it is complex, but because it has no boundaries. The agent starts with something, drifts off to the side, adds conveniences, and the result can be neither verified nor accepted. A human executor behaves the same way, only complains more often.

The second extreme is splitting into meaningless steps: "create a file," "add an import," "write a test." Such tasks have no standalone value, they cannot be accepted by behavior, and the report turns into a simulation of work.

## KISS rule

> **A task is a vertical slice that can be demonstrated and verified independently. A task has an input, an output, boundaries, and an acceptance criterion.**

A vertical slice passes through all necessary layers but does one thing. Not "the whole backend," not "the repository layer," but "status filtering works from the button to SQL."

## Vertical slice vs. horizontal

**Horizontally:** first all models, then all repositories, then all handlers, then all templates. Until the last layer is ready, nothing can be shown. An error in the model is discovered at the end.

**Vertically:** first ticket creation (form → handler → domain → table → test), then the list, then status change. Every slice is demonstrable.

```
Horizontally:         Vertically:
┌────────────────┐    ┌───┐ ┌───┐ ┌───┐
│    models      │    │ 1 │ │ 2 │ │ 3 │
├────────────────┤    │   │ │   │ │   │
│  repositories  │    │   │ │   │ │   │
├────────────────┤    │   │ │   │ │   │
│   handlers     │    │   │ │   │ │   │
└────────────────┘    └───┘ └───┘ └───┘
```

A vertical slice reduces risk: if the contract is wrong, it is discovered on the first slice, not after three weeks.

## Task size

Size is measured not in lines, but in the number of decisions and checks.

| Sign | Normal | Too large |
|---|---|---|
| Files touched | 1–5 | More than 8 |
| Modules | 1–2 | More than 3 |
| New dependencies | 0 | More than 0 without an ADR |
| Acceptance criteria | 2–5 | More than 7 |
| Executor time | Up to 2 hours | More than a day |
| Diff | Up to 300 lines | More than 500 |

These are guidelines, not dogma. If a task requires 600 lines in one file but one decision and one criterion — it can be normal. If it is 50 lines but three modules and a new dependency — it is too large.

## Definition of Ready

A task is ready for execution if:

- there is a link to a requirement;
- the input and output are described;
- the affected files or modules are listed;
- prohibitions are specified;
- there are acceptance criteria;
- it is defined how to verify;
- dependencies on other tasks are known;
- there are no open questions affecting implementation.

If at least one item is missing, the task is returned to the architect. This is not bureaucracy: execution against an incomplete technical specification (spec) guarantees rework.

## Definition of Done

A task is complete if:

- acceptance criteria are met;
- tests are added and pass;
- linter and types pass;
- documents are updated;
- the diff matches the spec;
- the tskrun report contains changed / touched / verified / risks;
- the reviewer has confirmed compliance.

DoD is not "code is written." It is "the result can be accepted."

## Dependencies

Tasks are rarely independent. A dependency is recorded explicitly so as not to start with a blocked step.

```
TASK-03 Create a ticket
   │
   ├──▶ TASK-05 Ticket list
   │        │
   │        └──▶ TASK-07 Filter by status
   │
   └──▶ TASK-04 View a ticket
```

Rule: a task does not start until its dependencies are accepted. Exception — if it is possible to work against a stub, and this is explicitly stated in the spec.

## Ban on "do everything"

Phrasings that must not be accepted:

- "do CRUD";
- "clean up the code";
- "add tests";
- "improve the architecture";
- "do it like in the last project."

Each of them hides a set of decisions. Replacement — a list of specific slices with criteria.

## Example: breaking a feature into tasks

Feature: "Filtering tickets by status and priority."

| Task | Input | Output | Verification |
|---|---|---|---|
| TASK-07 | `status` parameter | List is filtered | Test + manual check |
| TASK-08 | `priority` parameter | List is filtered | Test + manual check |
| TASK-09 | Both parameters | Combination works | Intersection test |
| TASK-10 | Invalid value | Error `invalid_status` | 400 test |
| TASK-11 | UI form | Filter selection | Manual check |

Five tasks instead of one. Each is demonstrable, each has a criterion. TASK-11 depends on TASK-07 and TASK-08.

## Task spec template

```
# TASK-07. Filter tickets by status

## Link
REQ-12, GET /tickets contract

## Goal
The user sees only tickets with the selected status.

## Input
Query parameter status: one of new, in_progress, closed.
Absence of the parameter — all statuses.

## Output
JSON list in the contract format.
On an invalid value — 400 invalid_status.

## Boundaries
Allowed to change:
- app/http/tickets.py
- app/repo/tickets.py
- tests/http/test_tickets_filter.py
- docs/api.md (example)

Forbidden:
- changing the DB schema and migrations
- changing the response format
- adding dependencies
- touching templates

## Acceptance criteria
1. status=new returns only new tickets.
2. Without the parameter, all are returned.
3. status=done gives 400 with code invalid_status.
4. The filter combines with limit/offset.

## Verification
    pytest tests/http/test_tickets_filter.py -q

## Documents
Update the example in docs/api.md.

## Stop conditions
Stop if:
- the contract does not describe the needed case;
- a migration is required;
- a circular dependency is found.
```

Such a spec can be executed without improvisation. It contains everything needed and nothing that provokes "improvements."

## Anti-example: a task without boundaries

Spec: "Add filters to the ticket list so it's convenient." The executor adds five filters, changes sorting, introduces a new pagination format, rewrites the template, and adds a library for multi-select. It works, but:

- some of the filters are not needed;
- the contract was changed without agreement;
- the diff cannot be reviewed in reasonable time;
- the next task conflicts with the new pagination.

Replacement: the five tasks from the example above, each with one criterion and explicit boundaries.

## Task estimation

Estimation is needed not for reporting, but for detecting overly large tasks. A simple scale:

| Size | Signs | Action |
|---|---|---|
| S | 1 file, 1 criterion | Execute |
| M | 2–4 files, 2–3 criteria | Execute |
| L | 5–8 files, 4–5 criteria | Split or strengthen review |
| XL | More than 8 files | Must split |

If a task is XL, it almost certainly contains several decisions. They need to be separated, not heroically executed.

## Exercise

Take one feature of your project and break it into 3–5 tasks using the template. For each:

1. Specify the requirement and contract.
2. Describe the input and output.
3. List allowed and forbidden files.
4. Write 2–4 acceptance criteria.
5. Specify the verification command.
6. Check DoR: are there any open questions.

Criterion: every task has an input, output, boundaries, and verification; none is called "do everything."

## Self-check

**1. Why is a vertical slice better than a horizontal one?**

It shows the result sooner and identifies contract errors sooner. Horizontal layers cannot be demonstrated until the last one is complete, and an error in the first layer is discovered too late.

**2. Why list forbidden files in the spec?**

A prohibition turns boundaries from an intention into a verifiable condition. Without it, the agent may "while it's at it" change a template or a migration, and the reviewer will have to sort out the extraneous changes. The list of prohibitions is also used in guardrails.

**3. What to do if an open question is discovered during work?**

Stop and escalate. Do not guess. The answer is recorded in the spec or contract, after which work continues. This rule seems more expensive on the first task and cheaper on the tenth.

**4. How does DoR differ from DoD?**

DoR is the condition for starting: the task is described well enough to be executed. DoD is the condition for completion: the result is verified and accepted. One protects against starting prematurely, the other against closing prematurely.

## FAQ

**How many tasks should be in a sprint?**

As many as can be verified. For an educational project — 3–5 tasks per iteration. Better fewer with acceptance than more with debt.

**Can small tasks be merged?**

Yes, if they relate to one slice and one criterion. Merging is justified when splitting creates artificial steps with no standalone value.

**Who writes the spec?**

The architect. The executor can propose clarifications, but not rewrite the boundaries. For routine tasks, a template filled in by an agent and verified by the architect is acceptable.

**What to do if a task turns out to be larger than it seemed?**

Stop, record the reason, split it into parts, and continue with the first one. Do not "stretch it" at the cost of quality and unrequested changes.

## Connection to the end-to-end project

`docs/tasks/` appears with 5–7 tasks following the template and a dependency graph. In Chapter 8, task boundaries will become the basis of the permissions matrix, in Chapter 9 the basis of acceptance, and in Chapter 12 the task route.
# Chapter 8. Guardrails for Agents

## Problem

The instruction "don't touch anything extra" works until the first temptation. The agent sees suboptimal code nearby, "incidentally" fixes it, and the task turns into a refactoring. A human does the same, but a human understands the consequences and can ask. The agent acts confidently and silently.

Guardrails are not wishes in a prompt, but verifiable constraints. A wish can be ignored; a constraint must stop the work.

## KISS rule

> **The executor's rights are defined by an explicit list of permissions and prohibitions, and going beyond them requires stopping and escalation. Constraints are verified automatically where possible.**

Three parts: an explicit list, a stop, verification. Without a list there are no boundaries. Without a stop the agent will decide that "a little bit is okay". Without verification the rules will remain a declaration.

## What is restricted

| Area | Example of a constraint | Verification |
|---|---|---|
| Paths | Only `app/http/` and tests | git diff |
| Commands | Only `pytest`, `ruff` | command log |
| Dependencies | Prohibited without an ADR | lock file |
| Secrets | Do not read `.env` | exclusions |
| Diff | No more than 300 lines | script |
| Time | Stop after 3 failed attempts | report |
| External networks | Prohibited | sandbox |

Constraints must be verifiable. "Don't do anything stupid" is not a constraint.

## Allowed paths and forbidden paths

A path list is the simplest and most effective guardrail. It is also the most frequent source of conflicts if defined carelessly.

For TASK-07:

```
allowed:
  - app/http/tickets.py
  - app/repo/tickets.py
  - tests/http/test_tickets_filter.py
  - docs/api.md

forbidden:
  - alembic/
  - app/domain/
  - app/templates/
  - pyproject.toml
  - .env
  - .github/
```

Rules:

1. The list of allowed paths is concrete, not "`app/`".
2. Forbidden paths are listed explicitly, even if they are outside the allowed ones.
3. Tests are allowed only for one's own task.
4. Configuration and migrations are prohibited by default.
5. Secrets are prohibited always.

### Why prohibitions are important separately

If `app/http/` is allowed, then `app/domain/` is formally outside the allowed scope. But the agent may decide that "it is needed to complete the task". An explicit prohibition removes room for interpretation. This is not paranoia, but savings on review.

## Allowed commands

Allowed commands are not "what is convenient" but "what is safe and verifiable".

```
allowed:
  - pytest
  - ruff check
  - ruff format --check
  - mypy app
  - python -m app.jobs.worker --once

forbidden:
  - git push
  - git reset --hard
  - rm -rf
  - docker
  - curl external URLs
  - pip install
  - alembic upgrade
```

`git push` is forbidden because publishing is a human decision. `pip install` is forbidden because a dependency is an architectural decision. `alembic upgrade` is forbidden because a migration is a separate task with verification.

## Secrets

Secrets must not enter the agent's context. Measures:

- `.env` in forbidden paths;
- environment variables are substituted at launch, not read by the agent;
- dummy values are used in tests;
- logs contain no tokens and passwords;
- `git diff` is checked for secret patterns.

If the agent needs access to an external service, a limited token with minimal rights and a lifetime is used. Full access is not granted "for convenience".

## Diff limits

A diff limit is a crude but useful indicator. If the task asks for 50 lines and the diff contains 500, something went wrong.

```
max_changed_lines: 300
max_new_files: 3
max_deleted_files: 0
```

Exceptions are possible but require explanation in the report. The limit does not replace review; it draws attention to an anomaly.

## Stop conditions

A stop condition is a situation in which the executor must stop and ask. Without it, the agent will "push through" the task at any cost.

Typical stop conditions:

1. The contract does not describe the needed case.
2. A DB schema change is required.
3. A new dependency is required.
4. A test fails for a reason unrelated to the task.
5. A conflict with another module is found.
6. Diff exceeds the limit.
7. Three fix attempts did not produce a result.
8. A secret or personal data is detected.

A stop condition must be in the technical specification (spec), not in the architect's head. The executor is not obliged to guess what counts as "serious".

## Escalation

Escalation is not a failure, but a standard mechanism. Format:

```
STOP: architect decision required

Reason: the contract does not describe status=archived
Done: implementation suspended
Options:
  A. Add archived to the reference and the contract
  B. Return 400 for archived
  C. Defer to a separate task
Risk: without a decision the task cannot be completed
```

A good escalation contains the reason, state, options, and risk. A bad one is "it's not working, help".

## Permission matrix

The permission matrix is a summary table of roles and actions. It replaces long instructions and serves as a checklist when configuring an agent.

| Action | Executor | Reviewer | Architect |
|---|---|---|---|
| Read code | Yes | Yes | Yes |
| Change allowed paths | Yes | No | Yes |
| Change forbidden paths | No | No | Yes |
| Add dependencies | No | No | Yes, via ADR |
| Change migrations | No | No | Yes |
| Run tests | Yes | Yes | Yes |
| Run git push | No | No | Yes |
| Change guardrails | No | No | Yes |
| Accept a task | No | Yes | Yes |

The matrix should be short. If it has 40 rows, nobody will read it; it is better to split it by role.

## Example guardrails configuration

```yaml
# guardrails/TASK-07.yaml
task: TASK-07
allowed_paths:
  - app/http/tickets.py
  - app/repo/tickets.py
  - tests/http/test_tickets_filter.py
  - docs/api.md
forbidden_paths:
  - alembic/
  - app/domain/
  - app/templates/
  - pyproject.toml
  - .env
allowed_commands:
  - pytest
  - ruff
  - mypy
limits:
  max_changed_lines: 300
  max_new_files: 3
stop_conditions:
  - contract_gap
  - migration_required
  - new_dependency
  - unrelated_test_failure
  - diff_limit_exceeded
```

The configuration is stored next to the spec. It is readable by a human and can be checked by a script before starting the agent.

## Automatic verification

Guardrails work when they are checked before review. Minimal script:

```python
import subprocess, sys, yaml

cfg = yaml.safe_load(open("guardrails/TASK-07.yaml"))
diff = subprocess.run(
    ["git", "diff", "--name-only", "HEAD"],
    capture_output=True, text=True
).stdout.split()

bad = [f for f in diff
       if not any(f.startswith(p) for p in cfg["allowed_paths"])]
if bad:
    print("OUT OF SCOPE:", *bad, sep="\n")
    sys.exit(1)
```

The script is not ideal, but it catches gross violations. It can be extended by checking the number of lines, forbidden commands, and secret patterns.

## Anti-example: guardrails in the prompt

Prompt: "Please don't change anything extra, work carefully, don't add dependencies". The agent agrees and adds a dependency because "it's inconvenient without it". Formally the instruction was there. In fact there was no constraint.

Replacement: a list of paths, a list of commands, a diff limit, stop conditions, automatic verification. The prompt remains, but it is no longer the only protection.

## Template: guardrails checklist

```
[ ] Allowed paths are listed concretely
[ ] Forbidden paths include migrations, configs, secrets
[ ] Allowed commands are listed
[ ] git push, package installation, migrations are forbidden
[ ] Diff limit is set
[ ] Stop conditions are listed
[ ] Escalation format is described
[ ] Verification runs before review
[ ] Permission matrix is updated
```

## Exercise

1. Compose a permission matrix for the three roles of your project.
2. Write a guardrails configuration for one task.
3. Add five stop conditions.
4. Write a script to check allowed paths (a simplified one is fine).
5. Check: can the agent go beyond the boundaries without violating any automatic rule?

Criterion: the agent physically cannot change a forbidden area without escalation or an explicit violation that is caught by a check.

## Self-check

**1. Why must guardrails be verified automatically?**

Because a declaration does not stop an action. Automatic verification makes a violation visible before review and does not depend on the executor's good faith. Where automation is impossible, a checklist remains, but it is weaker.

**2. How do allowed paths differ from forbidden paths?**

Allowed is what is permitted to change. Forbidden is what is explicitly prohibited, even if it formally falls within the scope. Prohibitions remove room for the interpretation "I need this for the task".

**3. Why is dependency installation forbidden to the executor?**

Because a dependency affects security, build, licenses, and maintenance. This is an architectural decision. The executor can propose an option, but the decision and installation go through escalation and an ADR.

**4. What must be in a good escalation?**

The reason for stopping, the current state, solution options, risks, and an explicit request for a decision. Without options, escalation turns into "do it for me".

## FAQ

**Doesn't this restrict the agent too much?**

Constraints reduce the number of surprises, not the quality of work. Inside the allowed area the agent is free. If the boundaries prevent completing the task, then the spec is incomplete — this is a signal to the architect, not a reason to expand rights.

**Can the agent be allowed to do anything in a separate branch?**

A branch does not protect against changes to secrets, migrations, and dependencies. Isolation is useful, but it does not replace a list of prohibitions. Combine: branch + guardrails + review.

**Who updates guardrails?**

The architect. The executor can propose a change, but not apply it. The change is recorded in the spec or ADR so that it is clear why the boundaries shifted.

**What to do when a check gives a false positive?**

Fix the check, not ignore it. False positives destroy trust in guardrails faster than their absence.

## Connection to the end-to-end project

`docs/permissions.md`, `guardrails/TASK-*.yaml`, and a verification script appear. In chapter 10 the matrix will become the basis for roles, in chapter 12 — part of the task route, in chapter 14 — part of the tskrun contract.
# Chapter 9. Verification of the Result

## Problem

"I like it" is not an acceptance criterion. "It looks fine" is not a check. When a result is evaluated by taste, a dispute is inevitable: the architect and the executor see different things, and there is no truth. The agent does not get tired or offended, but it cannot guess taste; it can only fulfill a criterion.

The second problem is trust in the report. The executor writes "everything works", the architect accepts, and a day later it turns out that the tests were not run. A report without distinguishing verified from unverified is not a report but a promise.

## KISS rule

> **A result is accepted only according to pre-defined criteria. Every criterion has a check: automatic, manual, or documented. The unverified is explicitly marked.**

Acceptance is not an evaluation of effort. It is a comparison of the result with the contract.

## Verification levels

| Level | What it checks | Who runs it |
|---|---|---|
| Unit tests | Domain rules | Executor |
| Integration | API + DB | Executor |
| Static | Types, style, prohibitions | CI |
| Manual | Interface, scenarios | Reviewer |
| Acceptance | Spec criteria | Architect |

Levels complement each other. Unit tests will not catch a wrong HTTP code. Manual verification will not replace regression. Static analysis will not check a business rule.

## What to check in code

Minimal set for the Ticket Service:

```python
# tests/domain/test_transitions.py
def test_closed_ticket_cannot_reopen():
    ticket = make_ticket(status="closed", closed_at=NOW)
    assert not can_transition(ticket, "reopen", ACTOR)

def test_only_assignee_can_close():
    ticket = make_ticket(assignee_id=OTHER)
    assert not can_transition(ticket, "close", ACTOR)
```

```python
# tests/http/test_tickets_filter.py
def test_unknown_status_returns_400(client):
    r = client.get("/tickets?status=done")
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "invalid_status"
```

Tests check behavior, not implementation. A test that breaks when an internal function is renamed is a bad test.

## Test as proof of a criterion

Every acceptance criterion must have a check. Traceability table:

| Criterion | Check | Status |
|---|---|---|
| status=new filters | test_filter_new | Passed |
| No parameter — all | test_filter_absent | Passed |
| status=done → 400 | test_unknown_status | Passed |
| Combination with limit | test_filter_with_limit | Not verified |

If a criterion is not verified, the task is not closed, even if "everything looks good". The status "not verified" is normal; hiding it is not.

## Static checks

Static analysis catches what is not visible in tests:

- types (`mypy`);
- style and imports (`ruff`);
- forbidden dependencies (script);
- secrets in diff;
- diff size;
- absence of debug `print`.

Static checks are cheap and run automatically. Their presence is mandatory, even if the project is small.

## Manual checks

Manual verification is needed where perception and scenario matter:

- the ticket creation form is convenient and does not lose data;
- the list is readable on a narrow screen;
- the error is understandable to the user;
- status transitions do not confuse;
- empty states explain what to do.

Manual verification is formalized as a scenario, not "I looked". A scenario contains steps and the expected result.

```
1. Open /tickets with no tickets.
   Expected: text "No tickets yet" and button "Create".
2. Create a ticket with an empty title.
   Expected: error message, the form preserves input.
3. Create a valid ticket.
   Expected: redirect to the card, status new.
```

## Review checklist

The reviewer's checklist is not a list of tastes but a contract check.

```
## Compliance
[ ] Diff matches the spec and guardrails
[ ] All acceptance criteria are met
[ ] There are no unrequested changes
[ ] The contract is not changed without approval

## Quality
[ ] Tests are added and pass
[ ] Static checks pass
[ ] Error handling matches the contract
[ ] There are no secrets or debug garbage

## Documentation
[ ] docs/api.md is updated
[ ] decision log is updated (if needed)
[ ] README does not contradict the changes

## Risks
[ ] The unverified is listed in the report
[ ] Known limitations are recorded
```

The reviewer does not rewrite code. He formulates what exactly does not comply and returns the task. If he starts "improving" — he becomes a second executor, and control is lost.

## Executor's report

A report is not a story but proof. Format:

```
## Changed
- Added status filter to GET /tickets
- Value validation and invalid_status error

## Touched
- app/http/tickets.py
- app/repo/tickets.py
- tests/http/test_tickets_filter.py
- docs/api.md

## Verified
- pytest tests/http/test_tickets_filter.py — 4 passed
- ruff check app tests — ok
- Manual check: status=new, status=done

## Risks
- Combination with limit was checked manually, no test added
- With many statuses a reference will be needed
```

Report rules:

1. Do not claim a check that was not performed.
2. Distinguish tested, reviewed, and unverified.
3. Do not hide failed checks.
4. State risks and limitations.
5. Be short — up to 1000 tokens.

## Acceptance verdict

Acceptance has three outcomes, not two:

| Verdict | Meaning | Action |
|---|---|---|
| Accepted | All criteria are met | Close the task |
| Accepted with comments | Criteria are met, there is debt | Create a debt task |
| Rejected | A criterion is not met or boundaries are violated | Return with specifics |

"Accepted with comments" must not become a way to skip unfinished work. A comment is recorded as a separate task with a priority. Otherwise the debt disappears.

## Anti-example: acceptance "by eye"

The architect opens the page, sees the list of tickets, and says: "Looks fine". A week later it turns out that the status filter does not work for closed tickets, the tests do not cover the combination, and the error format differs from the contract. The task was closed, but the result was not accepted.

Replacement: criteria from the spec, traceability table, running tests, contract check, explicit verdict. Boring, but reproducible.

## Template: acceptance sheet

```
Task: TASK-__
Executor: ___
Reviewer: ___
Date: ___

| Criterion | Check | Result |
|---|---|---|
| ___ | ___ | ___ |

Diff: ___ lines, files ___
Guardrails: complied / violated (__)
Tests: ___
Static: ___
Manual check: ___

Verdict: accepted / with comments / rejected
Reason: ___
Debt: ___
```

## Exercise

1. Take one completed task (your own or a training one).
2. Compose a traceability table of criteria.
3. Run all checks and record the results.
4. Write a report in the changed / touched / verified / risks format.
5. Conduct acceptance and issue a verdict.

Criterion: the result can be accepted or rejected without arguing about tastes, because every criterion has a check.

## Self-check

**1. Why is "accepted with comments" dangerous?**

Because it turns into a way to close a task without meeting the criteria. Comments must become separate tasks with a priority, otherwise the debt gets lost in conversation.

**2. Why distinguish tested from reviewed?**

Because they are different levels of confidence. What has been reviewed may be correct but not proven. If they are mixed in the report, the architect will not be able to assess the risk and will make a decision on false grounds.

**3. What should the reviewer do if the code does not match the spec?**

Formulate the specific discrepancy, reference the criterion, and return the task. Do not rewrite the code yourself: otherwise the independence of verification is lost and a second author without a spec appears.

**4. Can manual verification be the only one?**

Yes, for visual and scenario requirements. But it must be formalized with steps and an expected result, not "I looked". For repeatable checks it is better to automate.

## FAQ

**How many tests are enough?**

Enough that every criterion has a check and the main errors are covered. There is no need to strive for 100% coverage; what is needed is risk coverage. For a training project — tests for the domain, API, and one integration.

**What to do if a test failed but then passed?**

Record it in the report. A flaky test is a risk, not a trifle. If the cause is not found, create an investigation task and mark the risk.

**Who accepts the task?**

The architect, not the author. In a training project, combining roles is permissible, but with an explicit "self-acceptance" mark and increased risk. It is better to have a second session of a reviewer agent.

**Is CI needed for a training project?**

Minimal — yes: tests, linter, guardrails check. It is cheap and removes manual routine. A full pipeline with deployment is not mandatory.

## Connection to the end-to-end project

`docs/tasks/TASK-__-report.md`, the acceptance sheet, and the review checklist appear. In chapter 12 acceptance will become part of the task route, in chapter 15 — a source of metrics, in chapter 18 — proof at the capstone.
# Part III. Team of AI Agents

# Chapter 10. Roles in a KISS Team

## Problem

An "agent swarm" looks impressive: architect, planner, coder, tester, reviewer, documenter, coordinator. In practice, roles are duplicated, agents retell context to each other, decisions are lost, and cost grows faster than benefit.

The other extreme is one agent "for everything". It plans, writes, and checks itself. Independence of verification disappears, errors become entrenched, and the report becomes a self-assessment.

## KISS rule

> **One role — one narrow mandate. A role exists only if it has an input, an output, and prohibitions. If a role can be removed without losing verifiability, it must be removed.**

Not "how many agents can be set up" but "which mandates are necessary". The minimum is three, the optimum for a training project is four.

## Minimal team

```
┌──────────────┐  spec   ┌──────────────┐
│  Architect   │────────▶│  Executor    │
└──────┬───────┘         └──────┬───────┘
       │                        │ diff + report
       │                        ▼
       │                 ┌──────────────┐
       │                 │   Reviewer   │
       │                 └──────┬───────┘
       │   verdict              │
       │◀───────────────────────┘
       │
       ▼
┌──────────────┐
│ Doc-keeper   │  docs, runbook
└──────────────┘
```

Four roles, because checking the result and updating documentation are different kinds of work with different criteria. In a small project, the doc-keeper can be a function of the reviewer, but not in the same task as execution.

## Input, output, prohibitions

| Role | Input | Output | Prohibitions |
|---|---|---|---|
| Architect | Requirements, incidents | Spec, ADR, verdict | Do not accept without criteria |
| Executor | Spec + guardrails | Diff, tests, report | Do not change architecture |
| Reviewer | Diff + criteria | Verdict, comments | Do not rewrite code |
| Doc-keeper | Changes + contracts | Docs, runbook | Do not change behavior |

If a role has no output, it is not a role. A "coordinator" without an artifact is an extra intermediary.

## Why one role — one mandate

Mixing mandates creates a conflict of interest. An executor checking itself tends to confirm its own decisions. A reviewer who adds code loses independence. An architect doing routine work does not have time to make decisions.

Separation is needed not for bureaucracy, but so that every artifact has an independent source.

## When a role is not needed

- **No recurring work.** If documentation is updated once a month, a separate doc-keeper is not needed.
- **No independent verification.** If the reviewer does not have access to the criteria, he is not a reviewer.
- **The role duplicates another.** "Planner" and "architect" often do the same thing.
- **The role creates delay without benefit.** Handoff through a coordinator who only forwards messages is pure loss.

Rule: if a role can be removed without losing a single artifact or a single check, it must be removed.

## Role formats

A role is described briefly:

```
# Role: Executor

## Mandate
Implement one task according to the spec within the allowed boundaries.

## Input
- docs/tasks/TASK-__.md
- guardrails/TASK-__.yaml
- docs/api.md, docs/data-model.md

## Output
- diff in allowed paths
- tests for the change
- changed / touched / verified / risks report

## Prohibitions
- change files outside allowed_paths
- add dependencies
- change migrations and contracts
- run git push
- "improve" neighboring code

## Stop conditions
- the contract is incomplete
- a migration is needed
- the diff exceeds the limit
- three failed attempts
```

Such a document can be given to an agent as part of a system prompt and to a human as a job description. The wording is the same.

## Reviewer: independence is more important than qualification

The reviewer does not have to be stronger than the executor. He must have criteria and must not have authorship. His task is to compare the result with the contract, not to redo it his own way.

Practice: the reviewer receives the spec, diff, test results, and checklist. He does not receive the executor's reasoning history — otherwise he will start justifying decisions instead of checking.

## Doc-keeper: keeper of discrepancies

The doc-keeper ensures that documents match the code. His input is accepted changes, his output is updated documents and a list of discrepancies.

He does not write code and does not make architectural decisions. If a document requires a decision, the doc-keeper escalates to the architect.

## Example: a task through four roles

1. The architect writes TASK-07 and guardrails.
2. The executor implements the filter, runs tests, writes a report.
3. The reviewer checks the diff, criteria, and boundaries, and issues a verdict.
4. The doc-keeper updates `docs/api.md` and checks the README.

Each step leaves an artifact. If something went wrong, it is visible at which step.

## Anti-example: a swarm of seven agents

The architect launches a planner, that one — a coordinator, the coordinator — three executors and a reviewer. The executors do not see each other's boundaries, the coordinator retells context with losses, the reviewer receives the sum of diffs and cannot separate the tasks. As a result, time is spent on coordination, not work.

Replacement: one architect, one executor per task, one reviewer, a doc-keeper as needed. More agents — only when recurring work has appeared that really needs to be parallelized.

## Template: one-page team diagram

```
# Project team

Architect: ___
  Input: ___
  Output: ___
  Prohibitions: ___

Executor: ___
  ...

Reviewer: ___
  ...

Doc-keeper: ___

## Handoffs
Architect → Executor: spec + guardrails
Executor → Reviewer: diff + report
Reviewer → Architect: verdict
Accepted → Doc-keeper: changes

## Escalations
To: architect
Format: reason, state, options, risk
```

## Exercise

1. Describe the roles of your project using the template.
2. For each role, specify an input, an output, and three prohibitions.
3. Check: can a role be removed without losing an artifact or a check?
4. Draw a diagram of handoffs.
5. Determine who accepts the task and who cannot be the author.

Criterion: every role has an input, an output, and prohibitions; no task is checked by its own author.

## Self-check

**1. Why should the executor not check itself?**

Because verification requires independence from the design. The author tends to see the intention, not the result. Self-assessment entrenches errors and makes acceptance a formality.

**2. When can roles be combined?**

When there is little work and the combination does not destroy the independence of verification. For example, the doc-keeper can be a function of the reviewer if documentation is updated rarely. Executor and reviewer in one task is a bad combination.

**3. What to do if a role does not produce an artifact?**

Delete it or reformulate it. A role without an output is an intermediary that increases delay. The artifact must be verifiable.

**4. How many agents are needed at the start?**

Three: architect, executor, reviewer. A doc-keeper is added when documentation starts to lag behind. Team growth is justified only by recurring work.

## FAQ

**Can one model be used for all roles?**

Yes, if there are different sessions and different instructions. One session cannot be an independent reviewer. Different models are useful but not mandatory.

**Is a separate planner agent needed?**

Usually not. Planning is a function of the architect. A planner makes sense if the volume of tasks is large and dependency analysis takes separate time. In a training project this is unnecessary.

**How to avoid retelling context between agents?**

Pass artifacts, not retellings. Spec, diff, report, verdict are files. Context is restored from them, not from verbal explanations.

**What to do if roles conflict?**

The architect resolves it. A conflict between the executor and the reviewer is a signal that the criterion is ambiguous. The criterion is fixed, not the relationship.

## Connection to the end-to-end project

`docs/team.md` with a role diagram appears. In chapter 11, the system prompt is built on the basis of the executor role, in chapter 12 — the task route, in chapter 13 — the management policy.
# Chapter 11. Configuring the Executor Agent

## Problem

An agent without an instruction behaves like a universal assistant: suggests improvements, adds dependencies, rewrites neighboring code, explains that "it will be better this way". This is useful in research and harmful in execution according to a spec.

The instruction "be careful" does not solve the problem: it is not operational. A role brief is needed — a short document that defines the mandate, boundaries, report format, and stop conditions. Not a character, but a contract.

## KISS rule

> **The agent receives a narrow mandate, explicit boundaries, and stop conditions. Everything not permitted is forbidden. Initiative is permissible only in the form of a question.**

Three parts: mandate, boundaries, stop. Without a mandate the agent does "something". Without boundaries — "whatever it wants". Without a stop — "forever".

## What is included in the role brief

| Block | What it defines | Example |
|---|---|---|
| Role | Who and why | "Executor of tasks according to the spec" |
| Task goal | One result | "Filter by status" |
| Input | Files and context | Spec, contract, guardrails |
| Boundaries | What can be changed | Allowed paths |
| Prohibitions | What cannot | Migrations, dependencies |
| Behavior | How to work | Plan first, then edits |
| Stop conditions | When to stop | The contract is incomplete |
| Report | What and how to report | changed/touched/verified/risks |

The role brief does not replace the spec. It defines the way of working; the spec defines the content.

## Example system prompt

```
You are an executor of tasks in the "Ticket Service" project.

MANDATE
Implement exactly one task according to the spec.
Do not make architectural decisions.

BEFORE WORK
1. Read the spec, contract, and guardrails.
2. Ask questions if the spec is incomplete.
3. Show a short plan: what, where, why, how to verify.
4. Wait for confirmation.

DURING WORK
- Change only allowed_paths.
- Do not touch forbidden_paths.
- Do not add dependencies.
- Do not change migrations and contracts.
- Do not "improve" neighboring code.
- Make a minimal diff.
- Preserve existing behavior.

STOP IF
- the contract does not describe the case;
- a migration or dependency is needed;
- a test fails not because of your fault;
- the diff exceeds the limit;
- three attempts did not produce a result.

STOP FORMAT
STOP: reason
Done: ...
Options: A / B / C
Risk: ...

REPORT
## Changed
## Touched
## Verified
## Risks

Do not claim a check you did not perform.
```

The prompt is short. If it is longer than two pages, the agent will start losing details, and a human will not be able to maintain it.

## Scope: one task — one result

The agent must understand where the task ends. The wording "make the filter and also tidy up the list" blurs the scope and makes acceptance impossible.

Rule: the spec has one result and one set of criteria. If you want to add "also", it is a new task.

## Examples: what to show the agent

Examples are stronger than descriptions, but only if they are relevant. Give the agent:

- one example of a good diff in this project;
- one example of a report;
- one example of an escalation;
- a fragment of the contract.

Do not give:

- the entire project history;
- dozens of files "for context";
- examples from another stack without a note;
- contradictory instructions.

Context is a budget. The more extraneous stuff, the higher the chance the agent will latch onto the wrong thing.

## Memory and context

The agent does not need "memory of everything". It needs:

1. The current spec.
2. The contract and data model.
3. Guardrails.
4. An example report.
5. A list of prohibitions.

The history of discussions and old tasks — by reference, not in full. If the agent regularly needs a huge context, it means the documentation is poorly structured.

## Prohibition on initiative

Agent initiative is a proposal, not an action. Wording in the prompt:

```
If you see an improvement outside the spec:
- do not do it;
- describe it in one line in the Risks section;
- propose it as a separate task.
```

This preserves useful observations and does not allow unrequested changes. The agent does not become "dumber"; it stops confusing its role.

## Stop conditions and escalation

The agent tends to "push through". Stop conditions must be concrete and verifiable.

| Stop condition | Sign | Action |
|---|---|---|
| Contract gap | No answer in the contract | Escalation |
| Migration needed | ALTER TABLE required | Escalation |
| New dependency | A package is needed | Escalation |
| Unrelated failure | Someone else's test fails | Escalation |
| Diff limit | Limit exceeded | Escalation |
| Attempts | Three failures | Escalation |

Escalation is a standard outcome. In the report it is marked as "stopped", not as a failure.

## Example: brief for the reviewer

```
You are a reviewer. You are not the author of the code.

INPUT
- The task spec
- diff
- executor's report
- review checklist

TASK
Compare the result with the criteria and boundaries.
Do not rewrite code.
Do not discuss style outside the criteria.

OUTPUT
Verdict: accepted / with comments / rejected
For each criterion: met / not met / not verified
Guardrail violations: list
Risks: list

RULES
- Do not trust a report without checking.
- Check the diff, not the story about the diff.
- A comment must reference a criterion.
```

A reviewer without the right to rewrite is the key condition of independence.

## Anti-example: the "smart" agent

Prompt: "You are a senior developer, do quality work, suggest improvements". The agent adds a cache, changes the module structure, updates dependencies, and writes in the report that it "improved the architecture". The task is done, but the contract is changed, the diff is huge, and the next task conflicts.

Replacement: narrow mandate, prohibition on initiative, list of boundaries, stop conditions, report by format. "Smartness" stays within the task, not spread across the project.

## Template: role brief

```
# Role: ___

## Mandate
___

## Input
- ___

## Output
- ___

## Allowed
- ___

## Prohibited
- ___

## Stop conditions
- ___

## Report format
- ___

## Success criterion
___
```

## Exercise

1. Write a role brief for the executor of your project.
2. Shorten the system prompt to one page.
3. Add five stop conditions and an escalation format.
4. Conduct one task with this prompt.
5. Note where the agent tried to show initiative and refine the wording.

Criterion: the agent understands what is allowed, what is forbidden, and when to stop, without additional explanations.

## Self-check

**1. Why must agent initiative be prohibited?**

Because initiative goes beyond the spec and makes the result unpredictable. Useful ideas are not lost: they are recorded as proposals and considered separately. The prohibition concerns actions, not thoughts.

**2. Why does the agent need an example report?**

The report format is part of the contract. The example shows what counts as proof and what counts as a story. Without an example, the agent will write "everything works" and consider it a report.

**3. How much context should be given to the agent?**

As much as is needed for the task: spec, contract, guardrails, examples. Extra history increases cost and the risk of wrong associations. Context is a budget, not a warehouse.

**4. What to do if the agent systematically violates boundaries?**

Refine the guardrails and the prompt, add automatic verification, and if it repeats, change the model or the role. Do not hope to "ask again more strictly".

## FAQ

**Can the agent be given the right to ask questions?**

It must be. A question is cheaper than a wrong implementation. The prompt must explicitly permit stopping and require questions before changes.

**Is a separate prompt needed for each task?**

The role brief is shared, the spec is separate. There is no need to duplicate the role in every spec; a reference to the brief and guardrails is enough.

**How to handle long projects where the context does not fit?**

Store knowledge in documents and pass links. The agent reads what is needed, not everything. If the documents are bad, no context will help.

**What to do if the agent proposes a really good improvement?**

Write it in Risks or in the backlog, create a separate task, evaluate it. Do not accept it "incidentally". A good idea does not justify violating boundaries.

## Connection to the end-to-end project

`docs/agents/executor.md` and `docs/agents/reviewer.md` appear with role briefs and prompts. In chapter 12 they will become participants of the task route, in chapter 14 — part of the tskrun discipline.
# Chapter 12. Orchestration and handoff

## Problem

When there is more than one task, confusion begins: who is doing what, what has already been accepted, which task is blocked, where the report went. Agents do not remember past sessions, people switch, documents diverge. The project moves, but it is unclear in which direction.

Orchestration is not "swarm management". It is the same path for every task and explicit handoffs between roles. The duller the route, the less is lost.

## KISS rule

> **Every task goes through the same lifecycle with explicit states and artifacts. Handoff between roles happens only through files, not through retelling.**

Task state must be visible from the outside. If answering "what stage is TASK-07 at?" requires opening a chat, orchestration is absent.

## Task lifecycle

```
draft ──▶ ready ──▶ in_progress ──▶ review
  ▲                       │            │
  │                       ▼            ▼
  └──── blocked ◀────── stop     accepted ──▶ done
                                     │
                                     └──▶ debt
```

| State | Meaning | Artifact |
|---|---|---|
| draft | Spec is being written | TASK-__.md |
| ready | DoR met | Guardrails |
| in_progress | Executor is working | Branch / diff |
| stop | Escalation | STOP message |
| review | Verification | Report + verdict |
| accepted | Accepted | Acceptance sheet |
| done | Documents updated | Docs |
| debt | Debt recorded | New task |

Transitions are performed by the architect or reviewer. The executor does not move a task to `accepted`.

## Task queue

The queue is a list of tasks with priority and dependencies. For the educational project, a table in `docs/queue.md` is enough.

| ID | Task | Priority | Depends on | State |
|---|---|---|---|---|
| TASK-03 | Create a ticket | must | — | done |
| TASK-05 | Ticket list | must | 03 | review |
| TASK-07 | Status filter | should | 05 | ready |
| TASK-08 | Priority filter | could | 05 | draft |

Queue rules:

1. No more than one task in progress per executor.
2. A task does not start until its dependencies are accepted.
3. `must` priority goes before `should`, even if it is more interesting.
4. `blocked` is not hidden; the reason is stated.

## Review gates

A gate is a point that cannot be passed without verification. There are three in the route:

1. **Gate 1: ready.** The spec is complete, guardrails are defined.
2. **Gate 2: review.** The diff matches the acceptance criteria.
3. **Gate 3: done.** Documents are updated, debt is recorded.

Skipping a gate is not acceleration but deferral of cost. A task that reached `done` without documents will come back as an incident.

## Handoff between roles

Every handoff is a package of files.

**Architect → Executor:**
- spec;
- guardrails;
- links to the contract and data model;
- report example.

**Executor → Reviewer:**
- diff;
- report changed/touched/verified/risks;
- verification results.

**Reviewer → Architect:**
- acceptance sheet;
- verdict;
- list of nonconformities and risks.

**Accepted → Doc-keeper:**
- changes;
- list of affected documents;
- debt decision.

Retelling is not a handoff. If there is no artifact, the handoff did not happen.

## Escalation

Escalation stops the task and moves it to `blocked`. Rules:

- escalation contains the reason, state, options, risk;
- the architect responds with a decision, not "do as you see fit";
- the decision is recorded in the spec, contract, or decision log;
- the task returns to `in_progress` with an updated spec.

Without recording the decision, the escalation will repeat on the next task.

## Decision log

All decisions made during escalations go into `docs/decisions.md`. This protects against repeated discussions and explains context to the agent.

```
2026-02-10  TASK-07. status=archived is not supported.
            Reason: no requirement, the reference list expands
            in a separate task. Return 400.
```

The log does not replace ADRs. It records small decisions and answers to escalations.

## Example: one day of orchestration

```
09:00  Architect: TASK-07 → ready, guardrails issued
09:10  Executor: contract questions → STOP
09:30  Architect: answer + update to docs/api.md
09:40  Executor: plan → confirmation → work
10:30  Executor: diff + report → review
10:40  Reviewer: one criterion not verified → return
11:00  Executor: adds a test → review
11:20  Reviewer: accepted
11:30  Doc-keeper: docs/api.md, decision log
11:40  Architect: TASK-07 → done
```

All transitions are visible. No one "keeps it in their head".

## Anti-example: heroic orchestration

Tasks are tracked in chat. One agent makes the list, another the filter, a third "while they're at it" edits templates. Reports get lost, dependencies are discovered along the way, acceptance is based on memory. A week later, no one can say what is implemented and what is not.

Replacement: queue, states, artifacts, gates. Even a simple table is better than heroics.

## Template: task card in the queue

```
ID: TASK-__
Name: ___
Priority: ___
Depends on: ___
State: draft / ready / in_progress / blocked
                        / review / accepted / done
Assignee: ___
Guardrails: guardrails/TASK-__.yaml
Spec: docs/tasks/TASK-__.md
Report: docs/tasks/TASK-__-report.md
Verdict: ___
Debt: ___
```

## Exercise

1. Build a queue of 5–7 tasks with dependencies.
2. Draw the lifecycle for your project.
3. Define three gates and what is checked at each.
4. Describe the handoff packages for the four roles.
5. Run one task along the route and record all transitions.

Criterion: every task goes through the same path, and state is visible without chat.

## Self-check

**1. Why must handoff go through files?**

Because a file survives the session, is available for verification, and is not distorted in retelling. An agent does not remember the conversation, a person forgets details. An artifact is the only reliable medium.

**2. What is a review gate?**

A point that cannot be passed without verification. Gate 1 — spec readiness, Gate 2 — diff matching criteria, Gate 3 — documents updated. Skipping a gate defers cost to later.

**3. Who moves a task to accepted?**

The reviewer or architect, but not the executor. The author cannot confirm their own result. In the educational project, self-acceptance with an explicit mark is acceptable, but it is an exception.

**4. What to do if a task is blocked for a long time?**

Record the reason, assess the impact on the queue, reprioritize if necessary, and choose an independent task. Do not start the blocked task "partially".

## FAQ

**Is a Kanban board needed?**

For the educational project, `docs/queue.md` is enough. A board is convenient when there are many tasks and people are working. The main thing is states and artifacts, not the tool.

**Can several tasks be run in parallel?**

Yes, if they are independent and each has its own executor. One executor with two tasks almost always mixes up diffs and reports.

**What to do with a task that is "almost done"?**

Do not close it. "Almost" is not a state. Either the criteria are met, or the task is in `review` with an explicit list of nonconformities.

**What if the architect is unavailable?**

The escalation waits. The executor can switch to an independent task. Making an architectural decision on one's own is forbidden, even if it seems obvious.

## Connection to the end-to-end project

`docs/queue.md`, `docs/lifecycle.md`, and `docs/decisions.md` appear. In chapter 13 the route becomes part of the management policy, in chapter 14 — part of tskrun, in chapter 16 — the practice of the end-to-end project.
# Part IV. Management

# Chapter 13. KISS Management

## Problem

Management of an AI team is often built on the model "give more freedom — get more benefit". In practice, freedom without boundaries produces volume, not results. The agent does a lot, but not the right thing; the architect spends time on analysis rather than decisions.

The opposite mistake is total control: every line is approved, every step is checked. Speed drops, the executor stops thinking, the architect becomes a bottleneck.

## KISS rule

> **The executor receives the minimum permissions sufficient for the task and a detailed spec. Architectural decisions remain with the architect. Freedom within boundaries — yes; freedom to change boundaries — no.**

This is KISS management: a minimum of entities, explicit permissions, a predictable process.

## Three pillars

| Pillar | What it defines | Tool |
|---|---|---|
| Permissions | What is physically allowed | Guardrails |
| Spec | What needs to be done | Task spec |
| Acceptance | What counts as a result | Criteria + review |

If any pillar is removed, management collapses. Permissions without a spec — restriction for the sake of restriction. A spec without permissions — a request. Acceptance without criteria — taste.

## Middle — executor of a detailed spec

The model is simple: the architect thinks, the executor does. This is not demeaning the executor, but a separation of responsibilities. A mid-level developer and an agent both benefit from a clear spec: fewer guesses, fewer reworks, a clear criterion of success.

A detailed spec does not mean "write the code step by step". It means: goal, input, output, boundaries, criteria, verification, stop conditions. Within these frames the executor is free.

## Ban on architectural initiative

The executor is forbidden to change dependencies, the DB schema, the public contract, module names, patterns, neighboring code, and guardrails — see chapters 8 and 11 for details. Every ban has a reason: these are decisions that are expensive to reverse and that affect other tasks. If the executor thinks a ban gets in the way, they escalate.

## Spec-first

Spec-first means specification first, changes later. The specification includes:

1. requirement;
2. contract;
3. task;
4. criteria;
5. verification.

Code without a specification is allowed only in an exploratory branch that does not go into the main branch. In the main branch every change is traceable to a requirement.

## Contract-first inside spec-first

Spec-first answers "what and why". Contract-first answers "what the boundary looks like". They complement each other:

```
Requirement → Contract → Task → Code → Verification
```

If the contract changes after the code, it is no longer contract-first, but documentation after the fact.

## Escalation as part of the policy

Escalation is not an exception, but a standard path. The policy must explicitly state:

- which situations require a stop;
- in what format to escalate;
- who responds and within what time;
- where the decision is recorded;
- how the task returns to work.

Without this, the agent will choose between "act at random" and "stop forever". Both are bad.

## Architect's responsibility

The architect is responsible for:

- completeness of the spec;
- correctness of boundaries;
- justification of bans;
- speed of response to escalations;
- acceptance by criteria;
- recording decisions.

If a task failed due to an incomplete spec, the responsibility lies with the architect, not the executor. This is not rhetoric: it is a condition under which escalation is safe.

## Why more freedom does not equal better

Freedom is useful where the executor can assess consequences. An agent lacks project context, incident history, and responsibility for maintenance. It optimizes the local task. Without boundaries, local optimization destroys global architecture.

Freedom within boundaries, on the contrary, improves quality: the executor chooses names, function structure, test scenarios — things that are cheap to change and that they see better than the architect.

## Example: one-page policy

```
# Policy for managing executors

## Permissions
The executor changes only the task's allowed_paths.
Everything else — via escalation.

## Responsibilities
- read the spec and guardrails;
- ask questions before changes;
- show a plan;
- make a minimal diff;
- report in the format.

## Prohibitions
- dependencies, migrations, contracts;
- git push, deleting files;
- changes outside allowed_paths;
- "improvements" without a spec.

## Escalation
Format: reason, state, options, risk.
The decision is recorded in the spec or decision log.

## Acceptance
Only by criteria. The author does not accept their own work.
```

## Anti-example: "we trust professionals"

The architect says: "You are specialists, do as you see fit". Executors diverge in structure, contracts, and dependencies. A month later the project cannot be assembled without conflicts. There was trust, but there was no management.

Replacement: clear boundaries and freedom within them. Trust is confirmed by results, not by the absence of rules.

## Template: policy checklist

```
[ ] Permissions are described in guardrails
[ ] The spec contains input, output, boundaries, criteria
[ ] Prohibitions are listed
[ ] Stop conditions are defined
[ ] Escalation format is described
[ ] The person responsible for decisions is named
[ ] Acceptance is independent
[ ] Decisions are recorded
```

## Exercise

1. Write a one-page management policy.
2. List five architectural decisions that cannot be delegated.
3. Describe three escalation situations and who is responsible.
4. Check: can the executor change the contract without violating the policy?

Criterion: the reader can explain why giving the agent more freedom does not equal better, and show the mechanism of boundaries.

## Self-check

**1. Why does a detailed spec not demean the executor?**

Because it removes guesses, not initiative. Freedom remains within the task: names, structure, tests. Detail concerns boundaries and criteria — things the executor cannot know without context.

**2. What to do if the spec turns out to be incomplete?**

Stop, escalate, supplement the spec, continue. Do not invent. Responsibility for incompleteness lies with the architect, so escalation is safe.

**3. Why are architectural decisions not delegated to the agent?**

Because they are expensive to reverse and affect other tasks. The agent optimizes locally and bears no consequences. A decision requires context and responsibility that it does not have.

**4. How does freedom within boundaries improve quality?**

The executor sees details of their task better and can choose a more suitable implementation. Boundaries protect the project, freedom improves the result. One without the other gives either chaos or paralysis.

## FAQ

**Will the team not become too slow?**

Speed drops only at the start, until the spec and guardrails are worked out. After that the cycle is shorter: fewer reworks, fewer disputes, fewer unplanned changes.

**Can the agent be allowed to create tasks on its own?**

Propose — yes; create and prioritize — no. The queue belongs to the architect, otherwise the volume grows uncontrollably.

**What to do with a strong executor who feels constrained?**

Expand boundaries gradually, based on results. First — more files in allowed_paths, then — the right to propose ADRs. Do not give everything at once.

**Who is responsible for a task failure?**

The architect, if the spec was incomplete. The executor, if they violated boundaries or hid the result. The analysis must be precise, otherwise lessons are not learned.

## Connection to the end-to-end project

`docs/policy.md` appears. In chapter 14 the policy turns into the concrete discipline of tskrun, in chapter 15 — into metrics, in chapter 18 — into maturity criteria.
# Chapter 14. TSkRun as an execution contract

## Problem

Even with a good spec, execution can turn into imitation: the agent reads half the project, makes ten small edits, writes a report "everything is done" without verifying anything. Or the opposite — silently changes the architecture because "it's cleaner that way".

TSkRun is a discipline that sets an order: context, questions, plan, minimal diff, short honest report. Not a ritual for a checkmark, but a way to make the work verifiable.

## KISS rule

> **First understand, then ask, then plan, then change the minimum, then report honestly. No step is skipped.**

Order matters. A plan before changes prevents improvisation. A minimal diff makes review possible. An honest report preserves trust.

## Where TSkRun came from

TSkRun is a skill (a set of instructions) for an agent, applied to tasks under strict specification control. Its description:

```
Execute software and configuration tasks
strictly per specification with minimal diff,
KISS simplicity, zero unrequested architecture
rewrites, zero busywork tool calls, and a
concise report under 1000 tokens.
```

The keywords here each have consequences:

- **strictly per specification** — no more and no less;
- **minimal diff** — change only where needed;
- **zero rewrites** — no architectural "improvements";
- **zero busywork** — no unnecessary tool calls;
- **under 1000 tokens** — the report is short and to the point.

## Eight steps

### 1. Resolve context

First, context from the prompt. If absent — README, documentation, configs, code in the working folder. If the project is new — ask only what affects implementation.

Rule: do not go outside the working folder without permission. Context is not "read the whole disk", but "find what is needed nearby".

### 2. Questions before changes

All questions affecting implementation are asked before edits. Requirements cannot be invented, and silent assumptions cannot be made.

A good question: "The contract does not describe `status=archived`: add it to the reference list or return 400?"

A bad question: "What should I do?" — without context and options.

### 3. Plan before editing

The plan contains: what changes, where, why, and how it is verified. Confirmation before starting work.

```
Plan:
1. app/http/tickets.py — status validation
2. app/repo/tickets.py — SQL filter
3. tests/... — 3 tests
4. docs/api.md — error example
Verification: pytest tests/http -q
```

A plan is not a statement of intent, but a contract for change.

### 4. Minimal diff

Edits strictly per specification and KISS, in as few tool calls as possible. No extra reads, fragmented edits, or imitation of activity.

A minimal diff is not "few lines at any cost". It is the absence of changes not required by the task.

### 5. Limit on exploratory calls

A command whose purpose is to explore context is considered explorative. There are no more than ten such calls. After five, stop, summarize what is known, show a plan, and ask permission for further exploration.

Calls that execute or verify a plan item are not considered explorative and are not limited. But they also must not be excessive.

Why the limit: an agent tends to "read everything", waste context, and find false connections. The limit forces formulating hypotheses.

### 6. Do not change unrelated things

Existing behavior is preserved unless the specification requires otherwise. This protects against "incidental" improvements and regressions.

### 7. English in code

Comments and user-facing interface texts are in English unless the task requires otherwise. This reduces ambiguity and matches common conventions.

### 8. Report up to 1000 tokens

Format:

```
## Changed
## Touched
## Verified
## Risks
```

Rules:

- do not claim what was not verified;
- distinguish tested / inspected / unverified;
- do not hide failures;
- list risks.

## Full TSkRun text

Below is the working version of the skill that can be added to the agent configuration. The ready-made `SKILL.md` is available in the repository: https://github.com/traliran/tskrun.

```
---
name: tskrun
description: Execute tasks strictly per
  specification with minimal diff and a
  concise report under 1000 tokens.
---

# TSkRun

Act as a lazy, zero-initiative senior engineer
who hates busywork and does zero fluff, yet
executes the specification with maximum quality,
minimal diff, and strict adherence to every rule.

## When to Use
- The user explicitly applies TSkRun or requests
  substantial project development under strict
  specification control.
- Not for trivial edits unless requested.

## Steps
1. Resolve context in order: prompt, docs,
   configs, workspace files. Inspect only the
   active workspace.
2. Ask all requirement questions that affect
   implementation before making changes.
3. Show a brief plan: what, where, why, and how
   verification runs. Wait for confirmation.
4. Execute strictly per specification and KISS
   in as few tool calls as cleanly possible.
   - Limit exploratory invocations to 10.
   - After 5, stop, summarize, present a plan,
     and ask before further exploration.
5. Do not modify unrelated logic.
6. Write comments and UI text in English
   unless overridden.
7. Execute every rule without skipping.
8. End with a report under 1000 tokens:
   changed, touched, verified, risks.
   Never claim verification not performed.

## Gotchas
- "Lazy" never permits skipping quality.
- Never rewrite architecture without spec.
- Never invent unrequested features.
- Never split trivial edits to look busy.
- Stay inside the workspace.
```

## Analysis: why "lazy"

"Lazy" in TSkRun is not about quality. It is about refusing unnecessary work: extra reads, extra edits, extra explanations. A lazy engineer does not do what was not asked for and does not waste time on imitation.

This protects against a typical agent mistake: "since I'm already here, I'll improve everything". An improvement without a spec is work that no one ordered and no one will pay for.

## Example of running a task

**Spec:** status filter. **Guardrails:** four permitted files.

```
1. Context: read the spec, docs/api.md,
   app/http/tickets.py, app/repo/tickets.py.
2. No questions: the contract is complete.
3. Plan shown and confirmed.
4. Edits: 2 files + 1 test + docs.
5. Checks: pytest (4 passed), ruff ok.
6. Report: 12 lines.
```

This is boring. Boring means manageable.

## Report example

```
## Changed
- Added status query parameter to GET /tickets
- Value validation, invalid_status error
- Filter in the SQL query

## Touched
- app/http/tickets.py
- app/repo/tickets.py
- tests/http/test_tickets_filter.py
- docs/api.md

## Verified
- pytest tests/http/test_tickets_filter.py
  4 passed
- ruff check app tests — ok
- Manual check: status=new, status=done

## Risks
- Combination with limit checked manually,
  no automated test added
- New statuses will require updating the enum
```

## Anti-example: busywork

The agent makes 40 tool calls: reads all project files, rereads the spec three times, creates temporary files, splits one edit into five, writes a two-page report full of reasoning. Time is spent, the diff has not changed.

Replacement: limit on explorative calls, a plan, a minimal diff, a short report. If a task needs more context, that is clarified at the planning stage, not while wandering.

## TSkRun and other practices

| Practice | What it adds |
|---|---|
| KISS architecture | Simple structure |
| Contract-first | Boundaries |
| Guardrails | Permissions |
| TSkRun | Execution discipline |
| Review | Independent verification |

TSkRun does not replace the other practices. It links them into a single process.

## Template: TSkRun task card

```
Task: ___
Specification: docs/tasks/___.md
Guardrails: guardrails/___.yaml

Context (files):
- ___

Questions: ___
Plan: ___
Confirmation: yes / no

Diff: ___ files, ___ lines
Checks: ___
Report: ___
Risks: ___
```

## Exercise

1. Take a small task.
2. Run it through the eight steps of TSkRun.
3. Record the number of explorative calls.
4. Compare the diff with the spec: is there anything extra?
5. Check the report: are all items honest and distinguishable?

Criterion: the report contains changed / touched / verified / risks and does not hide anything unverified; the diff contains no unrequested changes.

## Self-check

**1. Why limit explorative calls?**

So the agent does not waste context on endless reading and does not find false connections. The limit forces formulating a hypothesis and a plan. Five calls is the threshold after which you must stop and ask.

**2. How does "lazy" in TSkRun differ from low quality?**

"Lazy" means refusing unnecessary work, not refusing requirements. All specification items are executed with maximum quality; only what is not required is excluded.

**3. Why must the report be short?**

Because a report is evidence, not an essay. The short format forces separating facts from reasoning and reduces the cost of review. 1000 tokens is enough for changed / touched / verified / risks.

**4. What to do if the plan turns out to be wrong?**

Stop, explain the discrepancy, propose a new plan, get confirmation. Do not "fix it along the way" silently: that turns the task into unplanned work.

## FAQ

**Is TSkRun needed for every task?**

No. For trivial edits it is excessive. It is applied to tasks under strict specification control or on explicit request.

**Can TSkRun be applied to documentation?**

Yes. The rules are the same: context, plan, minimal diff, link verification, and report. For documentation, "tests" are link checking and consistency with the code.

**What to do if the agent does not follow TSkRun?**

Check that the skill is connected and visible to the agent. Simplify the prompt. Add automated checks. For systematic violations — change the model or the role.

**How to count report tokens?**

Approximately: 1000 tokens is about 700 words or 1.5 pages. The four-section format fits in 200–400 words. If it is longer — the report contains extra material.

## Connection to the end-to-end project

`docs/tskrun.md` with the application policy and 3–5 reports in `docs/tasks/` appear. In chapter 15 reports become a source of metrics, in chapter 16 — a practice, in chapter 18 — evidence at the defense.
# Chapter 15. Metrics and quality control

## Problem

Without metrics, quality is discussed at the level of feelings: "it seems to have gotten better", "the agent seems to cope". Feelings do not help make decisions and are easily replaced by optimism. But metrics for the sake of reporting are also harmful: they create work that changes nothing.

A minimal set of indicators is needed that answer management questions and do not require a separate person to collect.

## KISS rule

> **A metric exists only if a decision is based on it. Five metrics are enough. Each has a formula, a data source, and an action threshold.**

A metric without a threshold is decoration. A metric without a decision is reporting.

## Five metrics

| Metric | Question | Formula |
|---|---|---|
| Defect rate | How often does the result break? | Defects / tasks |
| Rework | How much work is redone? | Returns / tasks |
| Lead time | How long does a task take? | Accepted − started |
| Diff size | How large is the diff? | Lines of changes |
| Doc drift | How far behind are docs? | Discrepancies / changes |

Five metrics cover quality, process, size, and documentation. More — only if there is a specific question.

## Defect rate

A defect is an error discovered after acceptance. Not a "review comment", but something that reached use.

```
defect_rate = defects for the period / accepted tasks
```

Threshold: if greater than 0.2, the acceptance process is weak. Actions: strengthen tests, clarify criteria, check guardrails.

It is important to count specifically post-acceptance defects. Otherwise the metric gets mixed with comments and loses meaning.

## Rework

Rework is the share of tasks returned for revision.

```
rework = tasks with returns / all tasks
```

Threshold: greater than 0.3 — the spec or criteria are incomplete. Actions: analyze the causes of returns, update the spec template, add examples.

Rework is not always bad: the first iteration may reveal ambiguity. It is bad when it repeats for the same reason.

## Lead time

Lead time is the time from transition to `in_progress` to `accepted`.

```
lead_time = accepted_at - started_at
```

Look at the median and p90, not the mean. The median shows a typical task, p90 — the tail where blockers accumulate.

Threshold: p90 greater than two days for an M-sized task is a signal to split tasks or speed up escalations.

## Diff size

Diff size is an indicator of compliance with the spec.

```
diff_size = added + deleted lines
```

Threshold: more than 300 lines for an M task — check whether there are unrequested changes. The metric does not punish a large diff by itself; it draws attention.

## Doc drift

Doc drift is the number of discrepancies between documents and code found during a review.

```
doc_drift = discrepancies / checked documents
```

Threshold: any discrepancy in the contract or data model — fix before the next task. A discrepancy in the README — within the iteration.

## Dashboard for five metrics

A dashboard does not require a BI system. A table updated once per iteration is enough.

```
Iteration: 2026-W07

Tasks accepted:         8
Post-acceptance defects: 1   defect_rate = 0.125
Returns:                2   rework = 0.25
Lead time median:       4 h
Lead time p90:          14 h
Diff average:           120 lines
Diff maximum:           340 lines
Doc drift:              1 (README)
```

One table answers the questions: quality, speed, size, documents. If an indicator is normal, the decision is not to change. If it is out of range — a specific action.

## How not to spoil things with metrics

Metrics easily turn into a goal and lose meaning. Measures:

1. **Do not punish for a metric.** Otherwise diffs will be split, defects hidden, tasks closed formally.
2. **Look at the trend, not the absolute value.** A single value means nothing.
3. **Link to a decision.** Every metric has an owner and an action.
4. **Do not automate collection prematurely.** A manual table with five rows is better than a complex dashboard that no one reads.
5. **Review the set.** If a metric does not change decisions for two months — remove it.

## Example: analyzing a deviation

```
Metric: rework = 0.4 (threshold 0.3)
Period: week 7
Cause: 3 of 5 returns — incomplete acceptance
       criteria in tasks about API errors.
Decision: add a mandatory section "errors and
          boundaries" to the spec template.
Check: in two weeks rework < 0.3.
```

This is a management cycle: measurement → cause → action → check. Without the last step, a metric turns into a statement.

## Anti-example: metrics for the sake of metrics

The team collects 30 indicators, builds a dashboard, discusses it at a meeting. Not a single indicator leads to a decision. Time is spent, trust in metrics falls.

Replacement: five metrics, thresholds, owners, actions. The rest — on request.

## Template: metric card

```
Metric: ___
Question: ___
Formula: ___
Source: ___
Period: ___
Threshold: ___
Action when exceeded: ___
Owner: ___
```

## Exercise

1. Create a table of five metrics for your project.
2. Fill it in for one iteration (estimates are fine).
3. For each metric define a threshold and an action.
4. Find one deviation and analyze the cause.
5. Schedule a check in two weeks.

Criterion: metrics help make decisions rather than create reporting for the sake of reporting.

## Self-check

**1. Why are five metrics enough?**

Because they cover the key management questions: quality, rework, speed, change size, and documentation. Additional metrics are needed only for a specific question that these five do not answer.

**2. How does defect rate differ from rework?**

Defect rate counts errors discovered after acceptance. Rework — tasks returned before acceptance. The first speaks about the quality of the result, the second — about the quality of the spec and process.

**3. Why can't you punish for a metric?**

Because the metric will become a goal rather than a measurement. People and agents will start splitting diffs, hiding defects, closing tasks formally. A metric should improve decisions, not create incentives to distort.

**4. What to do if a metric does not change?**

Check whether it measures what is needed and whether it has an owner and an action. If it does not influence decisions for two months — remove or replace it.

## FAQ

**Is automated metric collection needed?**

Not at the start. A manual table once per iteration is sufficient and forces you to look at the data. Automation will appear when manual collection becomes burdensome.

**How to calculate lead time if a task was returned?**

From the first `in_progress` to the final `accepted`, including returns. That is the time the customer feels. You can separately count time in work, but the main metric is the total.

**What to do with a task that does not fit the threshold?**

Analyze the cause: size, ambiguity, blocker, dependency. The decision must be specific, not "work faster".

**Can metrics be compared between projects?**

Usually no: context, size, and maturity differ. Compare a project with itself over time. External benchmarks are useful only as a reference point.

## Connection to the end-to-end project

`docs/metrics.md` appears with a table per iteration. In chapter 16 metrics accompany the project assembly, in chapter 17 — incident analysis, in chapter 18 — the defense and maturity assessment.
# Part V. Practice and Capstone

# Chapter 16. End-to-End Project: Assembling the Application and the Team

## Problem

Knowledge looks coherent on its own, but in a project it falls apart: requirements do not match tasks, tasks do not match code, documentation does not match reality. An end-to-end pass is needed that shows how the parts fit together.

This chapter is the assembly. Not new principles, but their consistent application to the "Ticket Service" from requirements to release.

## KISS rule

> **Every artifact references the previous one. Requirement → contract → task → code → test → document. If a reference is lost, the project is not aligned.**

Alignment is not about beauty. It is the ability to answer the question "why is it like this here" in one hop along the references.

## Assembly route

```
Requirements
    │
    ▼
Architecture ──▶ ADR
    │
    ▼
Documentation ──▶ Contracts
    │
    ▼
Tasks ──▶ Guardrails
    │
    ▼
Agents ──▶ Diff + report
    │
    ▼
Verification ──▶ Verdict
    │
    ▼
Release ──▶ Runbook + metrics
```

Seven steps. Each leaves an artifact. Skipping a step is visible at acceptance.

## Step 1. Requirements

Eight requirements for the MVP:

| ID | Requirement | Priority |
|---|---|---|
| REQ-01 | Create a ticket | must |
| REQ-02 | List own tickets | must |
| REQ-03 | View a ticket | must |
| REQ-04 | Assign an assignee | must |
| REQ-05 | Change status | must |
| REQ-06 | Comments | should |
| REQ-07 | Admin list | should |
| REQ-08 | Escalation of overdue tickets | could |

Each has a card with acceptance criteria. For example, REQ-05 is described in chapter 3. That is enough to start.

## Step 2. Architecture

Three modules and one worker are chosen. The decisions are recorded:

- ADR-001: FastAPI + Jinja2;
- ADR-002: PostgreSQL + SQLAlchemy Core;
- ADR-003: session cookie;
- ADR-004: error format;
- ADR-005: periodic worker.

Import rules:

```
http   → domain, repo
domain → stdlib
repo   → DB driver
jobs   → domain, repo
```

## Step 3. Documentation and contracts

A doc-set from chapter 5 is created. The API contract describes eight endpoints. The data model contains the tables `users`, `teams`, `tickets`, `comments`.

Key invariants:

1. `status` comes from the reference list;
2. `closed_at` is consistent with the status;
3. the assignee belongs to the ticket's team;
4. a comment cannot be edited after creation;
5. deleting a ticket is prohibited.

## Step 4. Tasks

The eight requirements are decomposed into 14 tasks. Example:

| ID | Task | Depends on |
|---|---|---|
| TASK-01 | Application skeleton | — |
| TASK-02 | users/teams migrations | 01 |
| TASK-03 | Ticket creation | 02 |
| TASK-04 | Ticket list | 03 |
| TASK-05 | Ticket view | 04 |
| TASK-06 | Assignment | 05 |
| TASK-07 | Status change | 05 |
| TASK-08 | Comments | 05 |
| TASK-09 | Admin list | 04 |
| TASK-10 | Escalation worker | 07 |
| TASK-11 | Logging | 01 |
| TASK-12 | API tests | 03–08 |
| TASK-13 | Runbook | 12 |
| TASK-14 | Metrics | 12 |

Each task has a technical specification (spec), guardrails, and criteria. TASK-03 is the example from chapter 7.

## Step 5. Execution by an agent

Let's show the vertical slice for TASK-03: ticket creation.

Contract:

```
POST /tickets
Body: title, description, priority
Success 201: data { id, status: "new", ... }
Error 422: validation_failed
```

The code below is simplified for clarity (imports and type annotations are omitted).

Domain:

```python
def create_ticket(data, actor, now):
    title = data["title"].strip()
    if not 3 <= len(title) <= 120:
        raise ValidationError("title")
    return {
        "id": new_id(),
        "title": title,
        "status": "new",
        "priority": data["priority"],
        "created_at": now,
        "team_id": actor.team_id,
    }
```

Handler:

```python
@router.post("/tickets", status_code=201)
def create(request, actor=Depends(current_user)):
    payload = parse_ticket(request.json())
    ticket = domain.create_ticket(
        payload, actor, now=utcnow()
    )
    repo.insert_ticket(ticket)
    return {"data": ticket}
```

Test:

```python
def test_create_ticket(client, user):
    r = client.post("/tickets", json={
        "title": "Report won't open",
        "description": "Error 500",
        "priority": "normal",
    })
    assert r.status_code == 201
    assert r.json()["data"]["status"] == "new"
```

The agent's report follows the tskrun format: changed, touched, verified, risks. No "improved the architecture".

## Step 6. Verification

The reviewer receives the diff and the criteria. They check:

- the response format matches the contract;
- the validation error uses the common format;
- the default status is `new`;
- `team_id` is taken from the actor, not from the body;
- there are no changes outside allowed paths;
- tests pass.

If one criterion is unchecked, the task is returned. After a fix, it is accepted.

## Step 7. Release

A release is not "we deployed it". It is:

1. migrations applied;
2. smoke test passed;
3. runbook updated;
4. metrics collected;
5. known issues recorded.

```
## Release 0.1
- Create, list, view tickets
- Status change and assignment
- Logging with request_id
- Known limitations: no comments,
  no escalation, no attachments
```

## Artifact alignment

Consistency checking is not a separate document, but a set of questions:

| Question | Where to check |
|---|---|
| Does every requirement have a task? | requirements → queue |
| Does every task reference a contract? | task spec |
| Does every contract have a test? | tests |
| Is every table described? | data-model |
| Does every decision have an ADR? | adr/ |
| Is every failure described in the runbook? | runbook |

If a question has no answer, the project is not aligned. This is not a catastrophe; it is a list of work.

## Example of misalignment

Requirement REQ-05 says: "closing again returns 409". The contract says: "200 with no changes". The task implements 200, the test checks 200. Formally everything is aligned except the requirement. The error is discovered at the capstone.

The moral: there must be one source of truth, and discrepancies must be checked. For API behavior, the source of truth is the contract, and the requirement references it.

## Team at work

```
Architect: spec + verdicts + ADR
Executor A: TASK-03, 04, 05
Executor B: TASK-06, 07, 08
Reviewer: all tasks
Doc-keeper: docs + runbook
```

Executors do not overlap by files. If an overlap is unavoidable, tasks are performed sequentially or the boundaries are clarified.

## First iteration metrics

```
Tasks: 6 accepted
Defects: 1 (defect_rate 0.17)
Rework: 2 (rework 0.33)
Median lead time: 5 h
Max diff: 280 lines
Doc drift: 1
```

Deviation on rework: the causes are incomplete criteria for errors. Action: update the spec template. Verification: next iteration.

## Anti-example: assembly "later"

Requirements in someone's head, architecture in chat, tasks in a messenger, code without a contract, documentation after release. The project works, but every change requires archaeology. At the capstone there is nothing to show except a demo.

Replacement: seven steps, artifacts, references. Even if part of it is done roughly, alignment matters more than polish.

## Template: assembly checklist

```
[ ] Requirements with IDs and criteria
[ ] ARCHITECTURE + ADR
[ ] API contract + data model
[ ] Doc-set assembled
[ ] Tasks with DoR and guardrails
[ ] 3–5 tasks completed by agents
[ ] tskrun reports
[ ] Reviews and verdicts
[ ] Runbook
[ ] Iteration metrics
[ ] Known issues
```

## Exercise

1. Go through the seven steps for your project.
2. Link every requirement to a task and a test.
3. Complete at least three tasks by agents using tskrun.
4. Conduct reviews and record verdicts.
5. Collect iteration metrics and one action for a deviation.

Criterion: all artifacts are aligned with each other; the question "why is it like this" has a reference.

## Self-check

**1. Why must artifacts reference each other?**

Because a reference makes the project verifiable. Without it, the connection exists only in the architect's memory and breaks when the executor changes. References also let an agent find context without guessing.

**2. What should be done if a requirement and a contract diverge?**

Determine the source of truth for that behavior (usually the contract), fix the discrepancy, and record the decision. Do not leave two contradictory documents: an agent will pick one at random.

**3. Why is a release checklist needed if there are tests?**

Tests do not check migrations, the smoke scenario, the runbook, and known issues. A release is not just code, but the state of the system and its documentation.

**4. How many tasks should be completed in the first iteration?**

As many as can be verified. For a training project, 3–5. Better fewer and accepted than more and in debt.

## FAQ

**Can an ADR be skipped for a training project?**

No, if the decision is expensive to change. ADRs for the stack and error format are mandatory; for a variable name, not. Skipping an ADR means the decision is not protected.

**What should be done if an agent completed a task but with deviations?**

Return it with specific remarks. If the deviations are useful, formalize them as a separate task. Do not accept "almost" and do not rewrite it yourself.

**Is a real deployment needed?**

For the capstone, a local run and a runbook are enough. Real hosting is useful but not mandatory. Reproducibility matters more.

## Link to the end-to-end project

The project is assembled: requirements, architecture, documentation, tasks, completed tasks, reports, metrics. Chapter 17 covers changes and incidents, and chapter 18 covers the defense.
# Chapter 17. Incidents and Architecture Evolution

## Problem

Architecture changes. The question is not whether it changes, but how. Without a change process, changes happen in two ways: through heroic "everything at once" refactoring or through an accumulation of patches after which the project cannot be understood.

Incidents add pressure: a fix is needed quickly, and the architecture changes "along the way". A quick fix without recording becomes the new normal, while the root cause remains.

## KISS rule

> **An architecture change starts with a reason and ends with verification. Refactoring is performed only per a technical specification (spec). Every incident leaves a record and, if needed, a guardrails change.**

Reason → decision → task → verification → record. Five steps, no skipping.

## Types of changes

| Change | Example | Form |
|---|---|---|
| Fix | Bug in a filter | Task |
| Improvement | Index for speed | Task + ADR |
| Evolution | New module | ADR + tasks |
| Replacement | DB change | ADR + migration |
| Removal | Retiring a feature | ADR + deprecation |

The higher in the table, the more artifacts. Not the other way around.

## Refactoring only per a spec

"Refactoring" is the most dangerous word in a project with an agent. It grants permission to change anything "for quality". Replacement: a concrete task:

```
TASK-21. Move SLA calculation into domain

Reason: the rule is duplicated in http and jobs.
Scope: app/domain/sla.py, app/http/tickets.py,
       app/jobs/worker.py, tests/domain/test_sla.py
Criteria: behavior does not change, tests pass,
          duplication is eliminated.
Verification: pytest, manual check of two scenarios.
```

Refactoring with a spec is verifiable. Refactoring without a spec is an unrequested change.

## ADR for a change

An architecture change is recorded in a separate ADR. It references the reason: an incident, a requirement, a metric.

```
# ADR-006. Index on tickets(status, created_at)

Status: accepted
Reason: p95 of the list grew to 900 ms (REQ-02).

## Decision
Composite index on (status, created_at DESC).

## Alternatives
- Application cache: invalidation is more complex.
- Denormalization: premature.

## Consequences
+ p95 decreases.
- Insert slows down by ~5%.
- A migration is needed.

## Verification
Load test: p95 < 300 ms.
```

An ADR for a change is not bureaucracy. It is the answer to the question "why did an index appear here", which will come up in six months.

## Deprecation

Retiring a feature is a process, not a deletion in a single commit.

1. Announce deprecation and the reason.
2. Specify the replacement.
3. Set a deadline.
4. Log usage.
5. Remove after the deadline.

```
Feature GET /tickets/export is deprecated.
Replacement: GET /reports/tickets.
Deadline: until 2026-06-01.
Reason: duplicates reports, does not support filters.
```

Without a deadline, deprecation turns into an eternal "we'll remove it someday".

## Migrations

A data migration is the most expensive operation. Rules:

- a migration is a separate task, not "along the way";
- backward compatibility during the transition;
- verification on a copy of the data;
- a rollback plan;
- an execution window and impact on users.

Three steps of a safe migration:

```
1. Add the new field, write to both.
2. Switch reads to the new one, verify.
3. Remove the old one after a period.
```

One step "rename the column" breaks everything that still reads the old name.

## Postmortem

A postmortem is an incident review without assigning blame. Structure:

```
# Incident 2026-02-14. Error 500 when creating a ticket

## What happened
After release 0.3, ticket creation failed with 500.

## Impact
2 hours, 14 users, 0 data loss.

## Cause
The migration added a NOT NULL field without a default
value; the code did not pass it.

## How it was detected
Monitoring 500 + user message.

## What worked
Rolling back the release in 10 minutes, runbook.

## What didn't work
The migration was not tested on a copy of the data.
The test did not cover the new required parameter.

## Actions
1. Add migration checks to CI.
2. Add a test for the required field.
3. Update the release checklist.
Owner: architect. Deadline: one week.
```

A postmortem without actions is a diary. Actions must have an owner and a deadline.

## Updating guardrails

An incident often reveals a hole in permissions. Example: an agent changed a migration because it was mistakenly in allowed paths. Action: add `alembic/` to forbidden paths and add a check to the script.

Guardrails are updated when the fact occurs, not "when there is time". The update is recorded in the decision log.

## Example: evolution without chaos

Requirement: add attachments to tickets.

1. **Reason:** REQ-15, user requests.
2. **ADR:** storage in the file system, 5 MB limit, PDF and PNG only.
3. **Tasks:** model, upload, type check, display, tests.
4. **Guardrails:** prohibition on modifying existing tables, a new `files` module allowed.
5. **Verification:** tests, manual upload, size limit.
6. **Documents:** api, data-model, runbook.

Six steps, each with an artifact. No "let's rewrite tickets while we're at it".

## Anti-example: heroic refactoring

"The project has become complex, let's rewrite everything on a new framework". A month of work, not all old features migrated, tests do not cover the new behavior, the release is postponed. The cause of the complexity has not been eliminated—it just moved.

Replacement: a list of concrete problems, an ADR for each change, tasks with criteria, gradual migration. Evolution instead of revolution.

## Template: change card

```
Change: ___
Reason: ___
Type: fix / improvement / evolution / replacement
ADR: ___
Tasks: ___
Guardrails: ___
Verification: ___
Documents: ___
Rollback: ___
```

## Exercise

1. Choose one architecture change in your project.
2. Write the reason and the ADR.
3. Decompose it into tasks with criteria.
4. Describe the rollback plan.
5. Perform the change and update the documents.

Criterion: the change is traceable from reason to verification; there is an ADR, tasks, tests, and an entry in the decision log.

## Self-check

**1. Why is refactoring without a spec dangerous?**

Because it has no boundaries or criteria. It is impossible to distinguish a needed change from an incidental one, and acceptance turns into an argument. With a spec, refactoring becomes a verifiable task.

**2. Why is a rollback plan needed?**

Because changes break. A rollback plan limits the damage and makes a release reversible. Without it, fixing an incident turns into improvisation under pressure.

**3. What must be in a postmortem?**

What happened, impact, cause, how it was detected, what worked and what didn't, actions with owners and deadlines. Without actions, the document is useless.

**4. When should guardrails be updated?**

Immediately after an incident or change that revealed a hole. Not "when there is time". The update is recorded in the decision log so it is clear why the boundaries shifted.

## FAQ

**Can refactoring be done within a functional task?**

Only if it is necessary to meet the criteria and is explicitly stated in the spec. Incidental refactoring is prohibited: it increases the diff and the risk.

**How many ADRs are needed for a change?**

One per decision. If a change includes several decisions (a new DB, a new format), there may be several ADRs. Do not mix them into one document.

**What should be done if an incident recurs?**

It means the postmortem actions were not completed or were wrong. Analyze why and fix the process, not just the code. A recurring incident is a signal of a systemic problem.

**Is a migration plan needed for a training project?**

Yes, even if there is little data. The skill of safe migration matters more than the volume. Three steps and a rollback are the minimum set.

## Link to the end-to-end project

`docs/adr/006-*.md`, `docs/incidents/2026-02-14.md`, updated guardrails, and the decision log appear. In chapter 18 these artifacts become part of the defense.
# Chapter 18. Capstone: Defending the Architecture and the Team

## Problem

A capstone often turns into a demonstration: "look, it works". A working demo scenario proves nothing about the architecture. It does not answer the questions "why is it like this", "what was not done", "how was it verified", "where are the risks". Yet these answers are what distinguish an architect from an agent operator.

The defense is not for judging the beauty of the code. It checks that the decisions belong to the reader, not to chance or to an agent.

## KISS rule

> **The defense is built around decisions: reason → choice → verification → risk. The demonstration only confirms that the decisions work.**

Not "what I did", but "why it is like this and how I know it works".

## Defense structure

Fifteen minutes, five blocks.

| Block | Time | Content |
|---|---|---|
| Context | 2 min | Task, users, constraints |
| Architecture | 4 min | Modules, contracts, data |
| Process | 3 min | Roles, guardrails, tskrun |
| Evidence | 4 min | Tests, reports, metrics |
| Risks | 2 min | What was not done and why |

Five blocks cover all artifacts. If something is missing, it is immediately visible.

## Block 1. Context

Answers:

- what problem the service solves;
- who the users and roles are;
- what constraints are set;
- what is deliberately out of scope.

Constraints are stated before the architecture. Otherwise the decision looks arbitrary.

## Block 2. Architecture

A module diagram and import rules are shown. Each decision is explained:

- why three modules, not one and not ten;
- why PostgreSQL;
- why a session cookie;
- why a periodic worker, not a queue.

Every "why" has an ADR or an entry in the decision log. If the answer is "it's simpler that way", that is acceptable, but it must be verifiable: simpler for what.

## Block 3. Process

The following are shown:

- the role diagram;
- the permissions matrix;
- an example spec;
- an example escalation;
- the task route.

The key question: "How do you guarantee that the agent will not change anything extra?" The answer is guardrails, verification, review. Not "I asked it not to".

## Block 4. Evidence

The minimum set:

1. Tests and their results.
2. tskrun reports for 3–5 tasks.
3. Acceptance sheets with verdicts.
4. Iteration metrics.
5. Runbook.
6. Known limitations.

Evidence differs from a promise. "Tests pass" is confirmed by command output. "Everything is verified" is not.

## Block 5. Risks

An honest list:

- what is not implemented;
- what assumptions were made;
- where the architecture may not hold up;
- which metrics are concerning;
- what will be done next.

Risks do not lower the grade. Their absence lowers it: it means the author does not see the boundaries of their decision.

## Committee questions

The defense tests the ability to answer without preparation. Typical questions:

1. Why was this stack chosen?
2. What will happen with a tenfold load increase?
3. Where are secrets stored and who has access?
4. How does the agent find out that it went out of bounds?
5. What happens if the contract changes?
6. Which requirements did you deliberately not fulfill?
7. How did you verify that the filter works?
8. What will you do if an incident recurs?
9. Why does this module exist?
10. Where is the weakest point of the architecture?

The answer "the agent did it" is not accepted. The decision belongs to the architect, even if execution was delegated.

## Maturity criteria

| Criterion | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Architecture | Diagram exists | Boundaries are respected | Decisions are justified |
| Contracts | API is described | Errors and data exist | Versioning |
| Documentation | README | Full doc-set | No drift |
| Tasks | List exists | DoR/DoD | Traceability |
| Guardrails | List of paths | Verification | Automation |
| TSkRun | Applied | Reports are honest | Metrics |
| Evolution | ADR exists | Migrations exist | Postmortem |

Level 3 is not mandatory for a passing grade. Level 2 across all rows and level 3 in two key ones—architecture and guardrails—is enough.

## Analysis of mistakes

Typical capstone mistakes and what they mean:

| Mistake | What it shows |
|---|---|
| Demo without criteria | No acceptance |
| "The agent did it" | No responsibility |
| No known issues | No boundaries |
| Huge diff | No decomposition |
| No reports | No process |
| Contract after code | No contract-first |
| No metrics | No control |

A mistake is not a verdict. The verdict is the inability to explain why it was allowed and what to do about it.

## Example of a strong answer

Question: "What will happen with a tenfold load increase?"

Weak answer: "It will probably cope."

Strong answer: "Current p95 is 120 ms at 50 RPS. The bottleneck is the ticket list without an index on `status, created_at`. At 500 RPS I predict degradation to 900 ms. Plan: add the index (ADR-006), then cache the list for 30 seconds. The trigger is p95 above 300 ms for two iterations in a row. Risk: inserts slow down by 5%, which is acceptable."

A strong answer contains a fact, a prediction, a plan, a trigger, and a risk. It does not have to be ideal; it has to be justified.

## Anti-example: presentation-style defense

A student shows a beautiful interface, talks about how "AI did everything", cannot explain the error format, and has no reports. When asked "why are there no tests", they answer: "I didn't have time". Formally the project works; architecturally it is empty.

Replacement: five blocks, artifacts, honest risks. Even an incomplete project with clear boundaries is defended better than a complete one without decisions.

## Template: defense plan

```
1. Context (2 min)
   - problem, users, constraints
   - scope and Won't

2. Architecture (4 min)
   - module diagram
   - three key decisions + ADR
   - contracts and data

3. Process (3 min)
   - roles and permissions
   - example spec and escalation
   - task route

4. Evidence (4 min)
   - tests
   - tskrun reports
   - metrics
   - runbook

5. Risks (2 min)
   - not done
   - assumptions
   - next steps

Questions: 10 typical ones, answers without preparation
```

## Exercise

1. Prepare the defense following the five blocks.
2. Gather the evidence into one folder.
3. Run a rehearsal with a timer.
4. Ask someone to ask the ten questions.
5. Write down two weak answers and strengthen them with facts.

Criterion: the reader answers the questions "why is it like this", "what was not done", "how was it verified", "where are the risks" without asking the agent and without guessing.

## Self-check

**1. Why doesn't a demonstration replace a defense?**

Because a demonstration shows the happy path, while a defense shows decisions and their boundaries. A working demo can hide the absence of contracts, tests, and process. The committee tests the ability to explain, not the ability to press buttons.

**2. What should be done if a decision turned out to be wrong?**

Acknowledge it, explain the reason, show the ADR for the change and the plan. The defense tests not flawlessness, but controllability. The ability to correct matters more than the absence of mistakes.

**3. Why is "the agent did it" a bad answer?**

Because responsibility cannot be delegated. The architect chooses, verifies, and accepts. If the agent made the decision, then the architect did not perform their role, and there is nothing to defend.

**4. What level of maturity is sufficient?**

Level 2 across all criteria and level 3 in architecture and guardrails. Full level 3 is a development goal, not a minimum requirement.

## FAQ

**Can an incomplete project be defended?**

Yes, if the boundaries of the incompleteness are clear: what was done, what was not, why, and what comes next. An incomplete but controllable project is better than complete chaos.

**How many artifacts are needed for the defense?**

Minimum: README, ARCHITECTURE, 5 ADRs, contract, data model, permissions matrix, spec template, 3 reports, review checklist, runbook, metrics. This is enough to answer all blocks.

**Can someone else's templates be used?**

Yes, if the reader understands every field and can explain why it exists. A template without understanding is decoration.

**What should be done if the committee asks an off-topic question?**

Answer honestly: "That is out of scope; the decision would be such-and-such because…". An honest boundary is better than a made-up answer.

## Link to the end-to-end project

All artifacts are collected and aligned. The capstone is the final check: the architecture is under control, the team is under control, the result is predictable. Next come the appendices with templates, answers, and a route.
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
