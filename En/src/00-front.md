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
