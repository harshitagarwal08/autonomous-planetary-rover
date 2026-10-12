# System Architecture

## Contents

1. [Purpose](#1-purpose)
2. [Architectural Scope](#2-architectural-scope)
3. [Architectural Principles](#3-architectural-principles)
4. [System Context](#4-system-context)
5. [Architectural Components](#5-architectural-components)
6. [Component Responsibilities](#6-component-responsibilities)
7. [Interfaces and Data Flow](#7-interfaces-and-data-flow)
8. [State Ownership](#8-state-ownership)
9. [Architectural Invariants](#9-architectural-invariants)
10. [Dependency Structure](#10-dependency-structure)
11. [Runtime Sequence](#11-runtime-sequence)
12. [Event Integration](#12-event-integration)
13. [Requirement Traceability](#13-requirement-traceability)
14. [Architectural Boundaries](#14-architectural-boundaries)
15. [Evolution](#15-evolution)
16. [Related Documents](#16-related-documents)

---

## 1. Purpose

This document defines the architecture of the Autonomous Planetary Rover system.

It describes how system responsibilities are divided into components, how those components interact, what state they own, and how information and control flow through the system.

This document describes the current architectural model and is expected to evolve as project requirements and system capabilities develop.

---

## 2. Architectural Scope

The initial architecture describes the software system for a finite 2D grid-based rover simulation.

The initial system includes:

- a simulated environment;
- a rover;
- simulated sensing;
- an internal world model;
- movement planning;
- action selection and execution;
- replanning;
- simulation orchestration;
- events and observability.

The architecture does not currently define physical hardware, continuous dynamics, real sensors, real actuators, localization uncertainty, SLAM, machine-learning perception, or communications systems.

Those may be introduced in later stages if the requirements evolve.

---

## 3. Architectural Principles

### 3.1 Separation of responsibilities

Each component has a defined responsibility and should not unnecessarily absorb the responsibilities of other components.

### 3.2 Separation of actual state and internal knowledge

The actual environment and the rover's internal representation are separate states.

Let:

$$
E_t = \text{actual environment state}
$$

and:

$$
M_t = \text{rover's internal world model}
$$

In general:

$$
M_t \neq E_t
$$

The architecture must preserve this distinction.

### 3.3 Information enters through defined boundaries

Environmental information reaches the rover through the sensing process:

$$
Environment
\rightarrow
Sensor
\rightarrow
Observation
\rightarrow
World\ Model
$$

The rover's planning process therefore operates on available knowledge rather than unrestricted access to the actual environment.

### 3.4 Planning and execution are separate responsibilities

The Planning subsystem determines a plan.

The Controller determines the next executable action from the plan.

The Rover executes the action.

Therefore:

$$
Planning \neq Control \neq Execution
$$

### 3.5 Simulation is an orchestration context

The Simulation component coordinates execution of the system but does not replace the responsibilities of the components it coordinates.

### 3.6 Architecture precedes implementation

Architectural components and interfaces are defined independently of specific programming-language constructs.

Classes, functions, modules, and package structures are implementation decisions derived from the architecture.

---

## 4. System Context

The initial system operates in a simulated environment.

The rover does not directly possess complete knowledge of the environment. It receives observations, maintains an internal world model, plans using that model, and executes actions.

The resulting system loop is:

```text
Environment
     │
     │ observable information
     ▼
  Sensor
     │
     │ Observation
     ▼
World Model
     │
     │ available knowledge
     ▼
  Planner
     │
     │ Plan
     ▼
Controller
     │
     │ Action
     ▼
  Rover
     │
     │ movement
     ▼
Environment
```

The loop continues as the rover obtains new observations and updates its internal model.

---

## 5. Architectural Components

The initial architecture consists of the following components:

1. Environment
2. Rover
3. Sensor
4. World Model
5. Planning
6. Controller
7. Simulation
8. Events / Observability

The Planning component currently includes both planning and replanning responsibilities.

The architecture does not require every component to correspond directly to a single source-code module or class.

---

## 6. Component Responsibilities

### 6.1 Environment

Represents the actual simulated environment.

Responsibilities include:

- maintaining the simulated grid;
- maintaining environmental state;
- determining environmental consequences of rover actions;
- enforcing environmental movement constraints.

The Environment represents the system's simulated reality.

---

### 6.2 Rover

Represents the rover within the simulated environment.

Responsibilities include:

- maintaining rover state;
- maintaining its actual position;
- receiving executable actions;
- executing movement;
- producing execution results.

---

### 6.3 Sensor

Represents the rover's sensing mechanism.

Responsibilities include:

- obtaining information from the environment;
- applying the current sensing rules;
- producing observations.

The Sensor does not maintain the rover's complete world model and does not perform path planning.

---

### 6.4 World Model

Represents the rover's internal knowledge of the environment.

Responsibilities include:

- maintaining known environmental information;
- representing unknown and known regions;
- incorporating new observations;
- providing relevant environmental knowledge to the Planning subsystem.

The World Model does not directly inspect the complete Environment state.

---

### 6.5 Planning

Generates movement plans using the rover's available knowledge.

Responsibilities include:

- generating a plan toward the current destination;
- determining whether the current plan remains usable;
- generating a replacement plan when replanning is required.

The Planning subsystem operates on the World Model rather than directly on the actual Environment.

---

### 6.6 Controller

Converts the current plan into executable rover actions.

Responsibilities include:

- selecting the next action from a plan;
- providing that action to the Rover;
- responding to execution results as required by the system architecture.

The Controller does not determine the complete route.

---

### 6.7 Simulation

Coordinates execution of the simulated system.

Responsibilities include:

- initializing the simulation;
- coordinating simulation steps;
- controlling simulation execution;
- maintaining simulation execution state;
- determining simulation termination;
- supporting deterministic execution.

The Simulation component provides orchestration rather than domain logic for sensing, planning, or rover movement.

---

### 6.8 Events / Observability

Represents meaningful occurrences that can be recorded or observed during execution.

Potential events include:

- `SimulationStarted`
- `ObservationReceived`
- `MapUpdated`
- `PlanCreated`
- `ActionSelected`
- `ActionExecuted`
- `CollisionDetected`
- `ReplanningRequired`
- `GoalReached`
- `SimulationTerminated`

Events describe occurrences in the system. They are not themselves a replacement for the system's execution flow.

---

## 7. Interfaces and Data Flow

The primary information contracts are:

| Contract         | Producer                    | Consumer                   | Meaning                                         |
| ---------------- | --------------------------- | -------------------------- | ----------------------------------------------- |
| Observation      | Sensor                      | World Model                | Information obtained through sensing            |
| World Model      | World Model                 | Planning                   | Rover's current environmental knowledge         |
| Plan             | Planning                    | Controller                 | Ordered strategy for achieving the current goal |
| Action           | Controller                  | Rover                      | Single operation the rover should attempt       |
| Execution Result | Rover / execution subsystem | Control / simulation logic | Result of attempting an action                  |

### 7.1 Observation

An Observation represents information made available to the rover through sensing.

Conceptually:

$$
O_t = observe(E_t,R_t,C_t)
$$

where:

- \(E_t\) is the environment state;
- \(R_t\) is rover state;
- \(C_t\) is sensor state.

---

### 7.2 World Model

The World Model is updated using observations:

$$
M_{t+1}=update(M_t,O_t)
$$

It represents accumulated rover knowledge rather than the complete environment.

---

### 7.3 Plan

A Plan represents an ordered strategy for achieving the current goal.

For the initial discrete-action system:

$$
P_t=(a_1,a_2,\ldots,a_n)
$$

where each \(a_i\) is an available rover action.

---

### 7.4 Action

An Action represents one operation the rover can attempt.

The initial action space is:

$$
A=
\{
up,\ down,\ left,\ right,\ stay
\}
$$

Therefore:

$$
a_t\in A
$$

A Plan may contain multiple Actions.

$$
Plan \neq Action
$$

---

### 7.5 Execution Result

Execution produces a result that describes what occurred when an action was attempted.

An execution may succeed or fail and may produce information relevant to subsequent system behavior.

For example, an unsuccessful movement may result in collision detection and require replanning.

---

## 8. State Ownership

The architecture separates state according to responsibility.

| State        | Meaning                      | Owner       |
| ------------ | ---------------------------- | ----------- |
| $$E_t$$      | Actual environment state     | Environment |
| $$R_t$$      | Rover state                  | Rover       |
| $$C_t$$     | Sensor state/configuration   | Sensor      |
| $$M_t$$      | Rover's internal world model | World Model |
| $$P_t$$      | Current/generated plan       | Planning    |
| $$Sigma_t$$ | Simulation execution state   | Simulation  |

A component is responsible for maintaining the validity of the state it owns.

Other components access required information through defined interfaces rather than directly modifying another component's internal state.

---

## 9. Architectural Invariants

The following properties must hold for the current architecture.

### 9.1 Environment and world model remain distinct

$$
M_t \neq E_t
$$

in general.

The World Model may be incomplete because the rover has only partial information.

### 9.2 Planning uses available knowledge

The Planning subsystem operates using the World Model and relevant rover state.

It does not directly obtain unrestricted access to the Environment.

### 9.3 Sensing is the information boundary

Environmental information enters the rover's knowledge through observations:

$$
E_t
\rightarrow
Sensor
\rightarrow
O_t
\rightarrow
M_{t+1}
$$

### 9.4 Planning does not directly execute movement

The Planning subsystem produces a Plan.

The Controller selects an Action.

The Rover executes the Action.

### 9.5 Rover position remains valid

For the current finite grid model:

$$
p_t\in W
$$

where \(W\) is the set of valid environment cells.

### 9.6 Components do not arbitrarily modify other components' state

State modification occurs through the defined responsibility and interface boundaries.

---

## 10. Dependency Structure

The primary dependency relationships are:

```text
Sensor
   │
   ▼
Environment information

World Model
   │
   ▼
Observation

Planning
   │
   ▼
World Model + relevant rover state

Controller
   │
   ▼
Plan

Rover
   │
   ▼
Action

Simulation
   │
   ▼
System components for orchestration
```

The following dependency constraints apply:

- Planning must not bypass the World Model to obtain unrestricted Environment state.
- World Model must not directly inspect the complete Environment as a substitute for sensing.
- Controller must not become a second Planning subsystem.
- Rover must not contain route-planning responsibility.
- Core system components should not depend on Simulation merely to perform their domain responsibilities.
- Components should communicate through defined information boundaries rather than arbitrary access to internal state.

---

## 11. Runtime Sequence

The basic execution cycle is:

$$
Observe
\rightarrow
Update
\rightarrow
Plan
\rightarrow
Select
\rightarrow
Execute
\rightarrow
Evaluate
$$

Conceptually:

```text
1. Observe environment
          ↓
2. Update world model
          ↓
3. Determine whether a plan is required
          ↓
4. Generate or retain plan
          ↓
5. Select next action
          ↓
6. Execute action
          ↓
7. Evaluate execution result
          ↓
8. Continue, replan, or terminate
```

The formal model is:

$$
O_t = observe(E_t,R_t,C_t)
$$

$$
M_{t+1}=update(M_t,O_t)
$$

When planning is required:

$$
P_t=plan(M_{t+1},R_t,g)
$$

The Controller selects:

$$
a_t=select(P_t,R_t)
$$

Execution produces a result:

$$
X_t=execute(E_t,R_t,a_t)
$$

The system evaluates \(X_t\) and determines whether to continue, replan, or terminate.

The cycle then proceeds to the next simulation step.

For the initial simulation:

$$
t\in\mathbb{N}
$$

represents a discrete simulation step rather than continuous physical time.

---

## 12. Event Integration

Events provide observability into the runtime process.

They may occur during the execution sequence:

```text
SimulationStarted
        ↓
ObservationReceived
        ↓
MapUpdated
        ↓
PlanCreated
        ↓
ActionSelected
        ↓
ActionExecuted
        ↓
     ┌──┴─────────────┐
     ↓                ↓
GoalReached     CollisionDetected
     ↓                ↓
Terminate       ReplanningRequired
```

Events describe meaningful occurrences.

They do not replace the component responsibilities or runtime execution flow.

Components may emit events through an event interface without requiring direct knowledge of the concrete event-handling implementation.

---

## 13. Requirement Traceability

The architecture is derived from the current requirements as follows:

| Requirement area | Architectural responsibility                          | Component               |
| ---------------- | ----------------------------------------------------- | ----------------------- |
| `FR-ENV-*`       | Environment representation and environmental behavior | Environment             |
| `FR-ROV-*`       | Rover state and movement                              | Rover                   |
| `FR-SEN-*`       | Environmental sensing                                 | Sensor                  |
| `FR-MAP-*`       | Internal environmental representation                 | World Model             |
| `FR-PLN-*`       | Plan generation                                       | Planning                |
| `FR-RPL-*`       | Plan validity and replanning                          | Planning                |
| `FR-CTL-*`       | Action selection and control                          | Controller              |
| `FR-EVT-*`       | Event generation and observability                    | Events / Observability  |
| `FR-SIM-*`       | Simulation execution and orchestration                | Simulation              |
| `NFR-COR-*`      | Separation of state and responsibilities              | Architecture as a whole |
| `NFR-REP-*`      | Deterministic simulation execution                    | Simulation              |
| `NFR-OBS-*`      | Events and observable execution                       | Events / Observability  |
| `NFR-MNT-*`      | Modular component boundaries                          | Architecture as a whole |
| `NFR-TST-*`      | Defined interfaces and separated responsibilities     | Architecture as a whole |

Architecture should be reviewed against the requirements whenever requirements change.

---

## 14. Architectural Boundaries

The current architecture intentionally does not define:

- Python classes;
- Python modules or package structure;
- specific planning algorithms;
- concrete event implementation;
- serialization formats;
- logging framework;
- dependency-injection mechanism;
- concurrency model;
- hardware interfaces;
- physical rover control;
- localization algorithms;
- SLAM;
- machine-learning perception.

These belong to later design or implementation decisions unless a future requirement causes them to become architectural concerns.

---

## 15. Evolution

This architecture represents the current stage of the project.

The architecture may change when:

- requirements change;
- new system capabilities are introduced;
- an existing responsibility becomes too large;
- a component boundary becomes inappropriate;
- new hardware or simulation requirements are introduced;
- verification reveals an architectural problem.

Architectural changes should be reflected in this document and recorded through Git history.

Major architectural decisions may also be recorded as Architecture Decision Records in `docs/adr/`.

The architecture should evolve with the project rather than attempting to define the complete final rover system at the beginning.

---

## 16. Related Documents

- [Documentation Index](README.md)
- [Requirements](requirements.md)
- [Events](events.md)
- [Development Model](development-model.md)
- [Documentation Guide](documentation-guide.md)
- [Architecture Decision Records](adr/)
