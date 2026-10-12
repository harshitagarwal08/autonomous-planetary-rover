# Documentation Guide

## Contents

1. [Purpose](#1-purpose)
2. [Documentation Structure](#2-documentation-structure)
3. [Document Responsibilities](#3-document-responsibilities)
4. [Information Boundaries](#4-information-boundaries)
5. [When to Update Documentation](#5-when-to-update-documentation)
6. [Document Relationships](#6-document-relationships)
7. [Writing Principles](#7-writing-principles)
8. [Evolution](#8-evolution)

---

# 1. Purpose

This document defines the purpose and boundaries of the project's documentation.

The documentation system is intended to make engineering information discoverable, understandable, and maintainable.

Each document should have a defined responsibility so that information is not unnecessarily duplicated across documents.

---

# 2. Documentation Structure

The project documentation is organized as:

```text
docs/
├── README.md
├── requirements.md
├── architecture.md
├── design.md
├── development-model.md
├── events.md
├── documentation-guide.md
├── ai-assisted-development.md
└── adr/
```

`docs/README.md` acts as the documentation index.

Individual documents contain their own contents sections and links to related documents.

---

# 3. Document Responsibilities

| Document                     | Primary question                                                 |
| ---------------------------- | ---------------------------------------------------------------- |
| `README.md`                  | What is the project and how do I get started?                    |
| `requirements.md`            | What must the system do?                                         |
| `architecture.md`            | How is the system organized?                                     |
| `design.md`                  | What concrete structures and contracts realize the architecture? |
| `development-model.md`       | How is the project developed and evolved?                        |
| `events.md`                  | What meaningful system occurrences are represented?              |
| `ai-assisted-development.md` | How is AI assistance used and disclosed?                         |
| `documentation-guide.md`     | Where does each type of information belong?                      |
| `adr/`                       | Why was a significant architectural/design decision made?        |
| `CHANGELOG.md`               | What changed between project versions?                           |

---

# 4. Information Boundaries

Information should normally be placed in the document corresponding to its abstraction level.

For example:

### Requirements

$$
\text{What must happen?}
$$

### Architecture

$$
\text{How are responsibilities organized?}
$$

### Design

$$
\text{What structures and contracts realize them?}
$$

### Implementation

$$
\text{How is the design expressed in code?}
$$

### ADR

$$
\text{Why was a significant choice made?}
$$

These layers should remain related without becoming interchangeable.

---

# 5. When to Update Documentation

Documentation should be updated when development changes the information represented by the documentation.

Examples:

| Change                           | Update                  |
| -------------------------------- | ----------------------- |
| New required behavior            | Requirements            |
| Responsibility changes           | Architecture            |
| Data/interface changes           | Design                  |
| New meaningful event             | Events                  |
| Development process changes      | Development Model       |
| Significant architectural choice | ADR                     |
| User-facing usage changes        | README                  |
| New project version              | Changelog               |
| AI-assistance policy changes     | AI-Assisted Development |

Documentation does not need to record every temporary thought or implementation experiment.

---

# 6. Document Relationships

Documents should link to related documents where doing so helps the reader move between abstraction levels.

For example:

```text
Requirements
     │
     ▼
Architecture
     │
     ▼
Design
     │
     ▼
Implementation
```

A requirement may therefore be traced to an architectural component and then to a design structure.

The documentation index provides navigation between documents.

Individual documents provide navigation within themselves.

---

# 7. Writing Principles

Project documentation should:

* define important terms,
* state assumptions explicitly,
* distinguish concepts that have different responsibilities,
* avoid unnecessary duplication,
* remain consistent with the current system,
* use precise terminology,
* link related information where appropriate,
* evolve with the project.

Documentation should be detailed enough to preserve useful engineering information but not expanded merely for the appearance of completeness.

---

# 8. Evolution

The documentation structure may change as the project grows.

A new document should be introduced when an existing document can no longer represent a distinct body of information clearly.

Existing documents should not be split merely because they become longer if their information still belongs to the same conceptual domain.

The documentation system should therefore evolve with the project rather than being completely predetermined at its beginning.
