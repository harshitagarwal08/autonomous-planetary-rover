# Development Model

## Contents

1. [Purpose](#1-purpose)
2. [Development Model](#2-development-model)
3. [Development Cycle](#3-development-cycle)
4. [Milestones](#4-milestones)
5. [Versions](#5-versions)
6. [Git Commits](#6-git-commits)
7. [Documentation During Development](#7-documentation-during-development)
8. [Verification](#8-verification)
9. [Evolution](#9-evolution)
10. [Related Documents](#10-related-documents)

---

# 1. Purpose

This document defines how development of the Autonomous Planetary Rover project is organized.

The project is an evolving engineering and learning project. Its requirements, architecture, design, implementation, and documentation may change as understanding and capabilities develop.

The development model therefore supports incremental and iterative development rather than requiring the complete system to be specified in advance.

---

# 2. Development Model

The project follows an incremental and iterative development model.

Development proceeds through repeated cycles of:

$$
Define
\rightarrow
Model
\rightarrow
Design
\rightarrow
Implement
\rightarrow
Verify
\rightarrow
Document
\rightarrow
Review
\rightarrow
Commit
$$

A cycle does not necessarily correspond to a project version.

A meaningful collection of completed changes may form a milestone and result in a new project version.

---

# 3. Development Cycle

## 3.1 Define

Identify what needs to be established or changed.

This may involve:

- requirements,
- constraints,
- scope,
- problems discovered during development,
- new capabilities.

---

## 3.2 Model

Establish the relevant conceptual model before implementation.

This may include:

- domain concepts,
- system states,
- relationships,
- assumptions,
- interfaces,
- behavior.

The amount of modeling should correspond to the complexity of the change.

---

## 3.3 Design

Translate the model and requirements into concrete software design.

This includes:

- data structures,
- contracts,
- interfaces,
- component boundaries,
- algorithms where appropriate,
- module responsibilities.

---

## 3.4 Implement

Implement the current design in source code.

Implementation should remain consistent with the established requirements and design.

Where implementation reveals that the design is inadequate, the design should be reconsidered rather than silently diverging from it.

---

## 3.5 Verify

Determine whether the implementation satisfies its intended behavior.

Verification may include:

- automated tests,
- manual tests,
- simulation runs,
- invariant checks,
- deterministic replay,
- inspection,
- performance measurements where relevant.

---

## 3.6 Document

Update documentation when development changes the information represented by the documentation.

Documentation should describe the current meaningful state of the project rather than every temporary intermediate state.

---

## 3.7 Review

Review the resulting change for:

- correctness,
- consistency,
- maintainability,
- requirement compliance,
- design consistency,
- documentation consistency.

---

## 3.8 Commit

Record the completed development change in Git.

A commit represents a development change.

It does not automatically represent a project version.

---

# 4. Milestones

A milestone represents a meaningful development state.

A milestone may correspond to:

- completion of a significant capability,
- completion of a coherent subsystem,
- achievement of defined acceptance criteria,
- completion of an important learning stage,
- another meaningful project state.

Milestones should be defined according to the actual evolution of the project rather than a predetermined number of stages.

---

# 5. Versions

A project version identifies a meaningful state of the project.

For example:

$$
v0.1
$$

may represent the initial project foundation.

A version may contain multiple Git commits.

Therefore:

$$
\boxed{\text{Version} \neq \text{Commit}}
$$

A version should be created when the accumulated changes constitute a meaningful project state.

---

# 6. Git Commits

Git commits record individual development changes.

A commit should represent a coherent change that can be understood independently.

Examples include:

- adding a component,
- implementing a defined behavior,
- correcting a defect,
- adding tests,
- updating a design,
- restructuring code.

Commits are part of development history.

They do not need to be treated as milestones or releases.

---

# 7. Documentation During Development

Documentation evolves with the system.

When a meaningful change affects:

- requirements,
- architecture,
- design,
- events,
- development practices,
- project usage,

the corresponding documentation should be updated.

Documentation should not be expanded merely to record temporary implementation details that have no lasting engineering significance.

---

# 8. Verification

Verification is performed throughout development rather than only at the end of the project.

The verification method depends on the property being checked.

Examples:

| Property                 | Possible verification      |
| ------------------------ | -------------------------- |
| Data validity            | invariant tests            |
| Component behavior       | unit tests                 |
| Component interaction    | integration tests          |
| Rover behavior           | simulation tests           |
| Determinism              | repeated simulation/replay |
| Requirement satisfaction | acceptance tests           |

Verification results may lead to changes in requirements, design, or implementation.

---

# 9. Evolution

The development model itself may evolve if the project becomes sufficiently complex to require different practices.

The model should remain proportional to the project.

The goal is controlled engineering development, not process for its own sake.

---

# 10. Related Documents

- [Requirements](requirements.md)
- [Architecture](architecture.md)
- [Design](design.md)
- [Events](events.md)
- [Documentation Guide](documentation-guide.md)
- [AI-Assisted Development](ai-assisted-development.md)
- [Changelog](../CHANGELOG.md)
