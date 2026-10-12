# Requirements

## Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [System Context](#3-system-context)
4. [Definitions](#4-definitions)
5. [Functional Requirements](#5-functional-requirements)
6. [Non-Functional Requirements](#6-non-functional-requirements)
7. [Constraints](#7-constraints)
8. [Assumptions](#8-assumptions)
9. [Out of Scope](#9-out-of-scope)
10. [Acceptance Criteria](#10-acceptance-criteria)
11. [Evolution of Requirements](#11-evolution-of-requirements)
12. [Development Model](#12-development-model)
13. [Related Documents](#13-related-documents)

## 1. Purpose

This document defines the requirements for the Autonomous Planetary Rover project.

The project is an evolving software and systems-engineering project intended to study and implement autonomous rover capabilities progressively, beginning with a simulated environment and advancing toward increasingly realistic models of perception, localization, planning, control, and physical operation.

The requirements define the current system stage without unnecessarily constraining future stages.

---

## 2. Scope

### 2.1 Project Scope

The project will develop an autonomous rover system through successive stages of increasing capability and realism.

The initial stage will be a software simulation in which a rover operates in a discrete two-dimensional environment, receives limited observations of that environment, maintains an internal representation of what it knows, plans movement toward a destination, executes actions, and replans when new information invalidates its current plan.

Future stages may introduce more realistic:

- sensor models
- terrain models
- vehicle dynamics
- localization
- mapping
- perception
- communication
- resource constraints
- hardware
- robotics middleware
- deployment infrastructure

The addition of such capabilities must not require the initial conceptual model to be discarded unless a later stage demonstrates that the model is inadequate.

### 2.2 System Boundary

The system includes:

- environment representation
- rover state
- simulated sensing
- observations
- internal world model
- planning
- action selection
- motion execution
- collision handling
- replanning
- simulation control
- event recording and handling
- testing and observability mechanisms

The initial system does not include:

- physical rover hardware
- real planetary terrain
- real cameras
- real motors
- GPS
- SLAM
- machine-learning-based perception
- communication with an external rover
- physical energy management

These may become part of later development stages.

---

## 3. System Context

The rover operates within an environment that contains traversable and non-traversable regions.

The environment has a state that represents the actual state of the simulated world.

The rover does not directly possess complete knowledge of this state.

Instead, the rover receives observations through its sensing system and maintains an internal world model based on those observations.

The distinction between the actual environment and the rover's internal knowledge is fundamental to the project.

Let:

$$
E_t
$$

denote the true environment state at time \(t\), and let:

$$
M_t
$$

denote the rover's internal world model at time \(t\).

In general:

$$
M_t \neq E_t.
$$

The rover must therefore make decisions using incomplete information.

---

## 4. Definitions

### 4.1 Environment

The environment is the external state in which the rover operates.

For the initial stage, the environment is represented as a finite two-dimensional grid.

### 4.2 Rover

The rover is the autonomous agent operating within the environment.

Its state includes, at minimum, its position and operational state.

### 4.3 Observation

An observation is information obtained by the rover's sensing system about the environment or its own state.

### 4.4 World Model

The world model is the rover's internal representation of information currently available to it.

The world model may contain unknown, known-free, and known-occupied regions.

### 4.5 Action

An action is an operation selected by the rover for execution.

The initial action space consists of discrete movement actions.

### 4.6 Plan

A plan is an ordered sequence of actions intended to achieve a specified objective.

### 4.7 Event

An event is a recorded occurrence within the system that represents a meaningful state transition, observation, action, condition, or system occurrence.

Events are distinct from actions and observations.

### 4.8 Simulation

The simulation is the execution environment in which the rover, environment, sensing, planning, and other system components interact without requiring physical hardware.

---

## 5. Functional Requirements

### 5.1 Environment

**FR-ENV-001**
The system shall represent a finite two-dimensional environment.

**FR-ENV-002**
The environment shall distinguish traversable and non-traversable cells.

**FR-ENV-003**
The environment shall support placement of a rover at a valid initial position.

**FR-ENV-004**
The environment shall support placement of a destination at a valid position.

**FR-ENV-005**
The environment shall provide the authoritative state against which rover actions are evaluated.

---

### 5.2 Rover

**FR-ROV-001**
The system shall maintain the rover's current state.

**FR-ROV-002**
The rover shall maintain a current position within the environment.

**FR-ROV-003**
The rover shall accept actions from its control system.

**FR-ROV-004**
The rover shall not successfully execute an action that violates the movement constraints of the environment.

---

### 5.3 Perception and Observation

**FR-SEN-001**
The system shall provide the rover with observations of its environment.

**FR-SEN-002**
The initial sensing model shall provide observations only within a defined sensing range.

**FR-SEN-003**
The sensing system shall not provide complete environmental knowledge unless explicitly configured to do so for testing.

**FR-SEN-004**
Observations shall be represented independently from the internal world model.

---

### 5.4 World Model

**FR-MAP-001**
The rover shall maintain an internal world model.

**FR-MAP-002**
The world model shall represent information that is unknown to the rover separately from information known to be traversable or occupied.

**FR-MAP-003**
The world model shall be updated when new observations are received.

**FR-MAP-004**
The rover shall make planning decisions using its internal world model rather than directly accessing undiscovered environmental state.

---

### 5.5 Planning

**FR-PLN-001**
The system shall generate a movement plan from the rover's current position toward the destination when sufficient information exists to construct such a plan.

**FR-PLN-002**
A generated plan shall not intentionally contain movement through cells known to be occupied.

**FR-PLN-003**
The planning system shall operate on the rover's internal world model.

**FR-PLN-004**
The planning system shall report when no valid plan can currently be generated.

---

### 5.6 Action Selection and Execution

**FR-CTL-001**
The control system shall select an executable action from the current plan.

**FR-CTL-002**
The system shall execute movement actions sequentially.

**FR-CTL-003**
The system shall update rover state after successful movement.

**FR-CTL-004**
The system shall detect unsuccessful or invalid movement attempts.

---

### 5.7 Replanning

**FR-RPL-001**
The system shall determine when newly obtained information invalidates the current plan.

**FR-RPL-002**
The rover shall be capable of discarding an invalid plan.

**FR-RPL-003**
The rover shall generate a replacement plan when sufficient information exists to do so.

**FR-RPL-004**
The rover shall not continue following a plan that is known to be invalid.

---

### 5.8 Events and Observability

**FR-EVT-001**
The system shall represent meaningful system occurrences as events.

**FR-EVT-002**
The system shall support recording events generated during simulation.

**FR-EVT-003**
The initial event model shall support, at minimum:

- simulation start
- observation received
- world model updated
- plan created
- action selected
- action executed
- collision or invalid movement detected
- replanning required
- destination reached
- simulation termination

**FR-EVT-004**
Recorded events shall contain sufficient information to reconstruct the relevant sequence of system activity.

---

### 5.9 Simulation

**FR-SIM-001**
The system shall provide a repeatable simulation of the rover and environment.

**FR-SIM-002**
A simulation shall have a defined starting state.

**FR-SIM-003**
The simulation shall advance through discrete state transitions.

**FR-SIM-004**
The simulation shall terminate when a defined termination condition is reached.

**FR-SIM-005**
The simulation shall provide sufficient information to inspect the rover's behavior after execution.

---

## 6. Non-Functional Requirements

### 6.1 Correctness

**NFR-COR-001**
The implementation shall preserve the distinction between the true environment state and the rover's internal world model.

**NFR-COR-002**
The system shall not rely on information unavailable to the rover when making autonomous decisions.

### 6.2 Reproducibility

**NFR-REP-001**
A simulation shall be reproducible when supplied with the same configuration and random seed, where randomness is used.

### 6.3 Observability

**NFR-OBS-001**
Important state transitions and system events shall be inspectable during or after simulation.

### 6.4 Maintainability

**NFR-MNT-001**
Major system responsibilities shall be represented by separable software components.

**NFR-MNT-002**
Changes to one major subsystem should not require unnecessary changes to unrelated subsystems.

**NFR-MNT-003**
Project documentation shall evolve alongside implementation.

### 6.5 Testability

**NFR-TST-001**
Major system components shall be testable independently where practical.

**NFR-TST-002**
Requirements shall be associated with observable behavior that can be verified through automated or manual tests.

---

## 7. Constraints

**C-001**
The initial implementation shall operate without requiring physical rover hardware.

**C-002**
The initial environment shall use a discrete two-dimensional representation.

**C-003**
The implementation shall use version control throughout development.

**C-004**
Development shall support incremental changes without requiring the complete system to be redesigned for each stage.

**C-005**
Implementation technology may change between development stages when justified by system requirements or engineering considerations.

---

## 8. Assumptions

**A-001**
The initial rover has perfect knowledge of its own position.

**A-002**
The initial environment is static during a simulation unless a later requirement explicitly introduces environmental change.

**A-003**
The initial movement model is discrete.

**A-004**
The initial simulation does not model continuous vehicle dynamics.

**A-005**
The initial sensing system can be represented deterministically.

---

## 9. Out of Scope for the Initial Stage

The following are explicitly outside the initial implementation:

- real-world planetary terrain
- physical rover construction
- continuous vehicle dynamics
- wheel slip
- imperfect localization
- GPS
- SLAM
- computer vision
- machine-learning perception
- wireless communication
- power management
- thermal management
- radiation effects
- real-time operating systems
- physical actuator control

Their exclusion from the initial stage does not imply that they are permanently excluded from the project.

---

## 10. Acceptance Criteria

The initial stage shall be considered complete when the system can:

1. construct a defined simulated environment;
2. place a rover and destination in valid positions;
3. provide the rover with limited environmental observations;
4. maintain an internal representation containing both known and unknown regions;
5. generate a valid movement plan using only information available to the rover;
6. execute the plan through discrete actions;
7. detect when newly discovered information invalidates the plan;
8. replan when required;
9. reach the destination when a valid route exists;
10. terminate appropriately when the task reaches a defined terminal condition;
11. record meaningful events throughout execution;
12. reproduce a simulation when supplied with the same deterministic configuration;
13. provide automated tests for the principal components and behaviors.

---

## 11. Evolution of Requirements

These requirements describe the current development stage rather than a permanently frozen product specification.

Requirements may be added, removed, refined, or replaced when new development stages reveal limitations in the current model.

Such changes shall be documented through the project's version history and relevant documentation.

A change to the requirements does not invalidate earlier work when that work remains meaningful within the project's development history.

The project therefore treats requirements as **versioned engineering artifacts** rather than immutable statements.

---

## 12. Development Model

The project follows an incremental and iterative development model.

Each development increment may contain:

1. requirements definition or refinement;
2. system modeling;
3. architectural design;
4. implementation;
5. verification;
6. documentation;
7. review;
8. Git commit;
9. milestone evaluation;
10. versioning when a meaningful project state is reached.

The development process is therefore:

$$
\text{Define}
\rightarrow
\text{Model}
\rightarrow
\text{Design}
\rightarrow
\text{Implement}
\rightarrow
\text{Verify}
\rightarrow
\text{Document}
\rightarrow
\text{Review}
\rightarrow
\text{Commit}
$$

A milestone may produce a new project version.

Versions represent meaningful stages of the project's evolution rather than fixed product releases.

The development model intentionally permits substantial changes in implementation and architecture while preserving the project's broader identity and historical continuity.

## 13. Related Documents

- [Architecture](architecture.md)
- [Events](events.md)
- [Development Model](development-model.md)
- [Documentation Guide](documentation-guide.md)
