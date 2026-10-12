# Project Documentation

This directory contains the engineering documentation for the Autonomous Planetary Rover project.

The documentation is organized by the type of information it represents rather than by development stage alone.

---

## Contents

1. [Requirements](#requirements)
2. [Architecture](#architecture)
3. [Design](#design)
4. [Development Model](#development-model)
5. [Events](#events)
6. [AI-Assisted Development](#ai-assisted-development)
7. [Documentation Guide](#documentation-guide)
8. [Architecture Decision Records](#architecture-decision-records)

---

## Requirements

**File:** [`requirements.md`](requirements.md)

Defines **what the system must do**.

Contains:

- system scope,
- functional requirements,
- non-functional requirements,
- constraints,
- assumptions,
- acceptance criteria,
- requirements evolution.

---

## Architecture

**File:** [`architecture.md`](architecture.md)

Defines **how the system is organized at the architectural level**.

Contains:

- architectural principles,
- system context,
- major components,
- component responsibilities,
- interfaces and data flow,
- state ownership,
- dependency structure,
- runtime sequence,
- architectural boundaries.

---

## Design

**File:** [`design.md`](design.md)

Defines **the concrete structures and contracts that realize the architecture**.

Contains:

- domain objects,
- data contracts,
- component contracts,
- state and invariants,
- data flow,
- execution model,
- design boundaries.

---

## Development Model

**File:** [`development-model.md`](development-model.md)

Defines **how the project is developed and evolved**.

Contains:

- development cycle,
- milestones,
- project versions,
- Git commits,
- verification,
- documentation during development.

---

## Events

**File:** [`events.md`](events.md)

Defines **meaningful occurrences within the system**.

Contains:

- event model,
- initial event types,
- event information,
- event ownership,
- observability,
- event evolution.

---

## AI-Assisted Development

**File:** [`ai-assisted-development.md`](ai-assisted-development.md)

Documents **the use of AI assistance in project development**.

It establishes:

- explicit AI-assistance disclosure from `v0.1`,
- permitted uses of AI assistance,
- human responsibility,
- verification expectations,
- development-history disclosure.

---

## Documentation Guide

**File:** [`documentation-guide.md`](documentation-guide.md)

Defines **where different types of engineering information belong**.

It establishes the boundaries between:

```text
Requirements
    ↓
Architecture
    ↓
Design
    ↓
Implementation
```

and explains the roles of README, changelog, ADRs, and the other documentation.

---

## Architecture Decision Records

**Directory:** [`adr/`](adr/)

Contains records of significant architectural or design decisions.

An ADR answers:

> **Why was this particular decision made?**

ADRs are created when a decision has sufficient architectural or long-term significance to justify recording its rationale.

The directory may remain empty until such a decision occurs.

---

# Documentation Relationships

The main engineering documentation forms the following relationship:

```text
Requirements
     │
     │ what?
     ▼
Architecture
     │
     │ how organized?
     ▼
Design
     │
     │ what concrete structures?
     ▼
Implementation
```

Other documents support this structure:

```text
Development Model
    → how development proceeds

Events
    → what meaningful occurrences are represented

AI-Assisted Development
    → how AI assistance is used and disclosed

Documentation Guide
    → where information belongs

ADR
    → why significant decisions were made
```

---

# Project-Level Documentation

Some documentation is intentionally kept outside `docs/`.

### [`../README.md`](../README.md)

Project entry point and orientation.

### [`../CHANGELOG.md`](../CHANGELOG.md)

Records meaningful changes associated with project versions.

---

# Updating Documentation

Documentation should evolve with the project.

A document should be updated when the information it represents changes.

A new document should be introduced only when a distinct body of information requires its own conceptual boundary.

The documentation structure is therefore maintained as part of the project rather than treated as a fixed structure that must anticipate the entire future system.
