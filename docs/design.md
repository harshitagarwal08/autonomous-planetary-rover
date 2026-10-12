# Design

## Contents

1. [Purpose](#1-purpose)
2. [Design Scope](#2-design-scope)
3. [Design Principles](#3-design-principles)
4. [Domain Objects](#4-domain-objects)
5. [Data Contracts](#5-data-contracts)
6. [Component Contracts](#6-component-contracts)
7. [State and Invariants](#7-state-and-invariants)
8. [Data Flow](#8-data-flow)
9. [Execution Model](#9-execution-model)
10. [Design Boundaries](#10-design-boundaries)
11. [Evolution](#11-evolution)
12. [Related Documents](#12-related-documents)

---

# 1. Purpose

This document defines the software design derived from the system requirements and architecture.

It specifies the concrete domain objects, data structures, contracts, invariants, and component interfaces required to implement the current rover system.

The design is an intermediate layer between the architectural model and implementation.

It answers:

> **What concrete structures and interfaces realize the architecture?**

It does not specify implementation details that are not yet required.

---

# 2. Design Scope

The current design covers the initial simulated rover system consisting of:

- a finite two-dimensional grid environment,
- a rover operating on the grid,
- limited sensing,
- an internal world model,
- path planning,
- discrete action execution,
- replanning,
- simulation orchestration,
- event generation and observability.

The design does not yet cover:

- physical hardware,
- continuous dynamics,
- real sensors,
- real actuators,
- localization uncertainty,
- SLAM,
- machine-learning perception,
- communications,
- power systems,
- real planetary terrain.

The design is expected to evolve as the system develops.

---

# 3. Design Principles

## 3.1 Separate domain concepts

Conceptually distinct entities should have distinct representations.

For example:

$$
Action \neq Plan
$$

and:

$$
Observation \neq WorldModel
$$

and:

$$
EnvironmentState \neq WorldModel.
$$

---

## 3.2 Preserve information boundaries

A component should receive the information required by its responsibility rather than accessing another component's internal state directly.

In particular:

$$
Environment
\rightarrow
Sensor
\rightarrow
Observation
\rightarrow
WorldModel
$$

forms the sensing and knowledge boundary.

The World Model must not directly inspect the complete Environment.

---

## 3.3 Separate validity from executability

An action may be a valid member of the action set while being impossible to execute in the current environment.

Therefore:

$$
\text{valid action}
\neq
\text{successful execution}.
$$

---

## 3.4 Separate planning from execution

Planning produces a strategy:

$$
P=(a_1,\ldots,a_n).
$$

Execution performs individual actions:

$$
a_i.
$$

The Planning component does not execute actions, and the Rover does not generate plans.

---

## 3.5 Keep the current design minimal

The design should represent requirements that currently exist rather than introducing structures for hypothetical future capabilities.

Future capabilities may extend existing contracts or introduce new ones when requirements justify them.

---

# 4. Domain Objects

## 4.1 Position

A position represents a location in the grid coordinate system.

$$
Position=\mathbb Z\times\mathbb Z
$$

where:

$$
p=(x,y),\qquad x,y\in\mathbb Z.
$$

### Fields

| Field | Domain        | Meaning               |
| ----- | ------------- | --------------------- |
| `x`   | \(\mathbb Z\) | horizontal coordinate |
| `y`   | \(\mathbb Z\) | vertical coordinate   |

### Invariant

$$
x,y\in\mathbb Z.
$$

Whether a position belongs to the current environment is determined by the Environment, not by `Position`.

---

## 4.2 Action

An Action represents one executable rover operation.

The initial action set is:

$$
A=
\{
up,
down,
left,
right,
stay
\}.
$$

Each action has a displacement:

$$
\delta:A\rightarrow\mathbb Z^2
$$

defined by:

$$
\begin{aligned}
\delta(up)&=(0,1),\\
\delta(down)&=(0,-1),\\
\delta(left)&=(-1,0),\\
\delta(right)&=(1,0),\\
\delta(stay)&=(0,0).
\end{aligned}
$$

An Action is valid iff:

$$
a\in A.
$$

Action validity does not imply successful execution.

---

## 4.3 Cell State

The initial environment represents cells using states such as:

$$
K=
\{
unknown,
free,
obstacle,
goal
\}.
$$

The exact interpretation depends on whether the state represents environmental reality or rover knowledge.

The World Model uses `unknown` to represent information that the rover has not established.

An unknown cell in the World Model does not imply that the actual Environment contains an unknown cell.

---

## 4.4 Observation

An Observation represents information produced by the Sensor.

At simulation step \(t\):

$$
O_t=
observe(E_t,R_t,C_t).
$$

An observation may contain:

- the sensing position,
- observed cells,
- the state reported for each observed cell.

Conceptually, observed cell information can be represented as:

$$
O_t^{cells}:W\rightharpoonup K.
$$

An Observation represents sensor output, not the complete environment.

---

## 4.5 World Model

The World Model represents the rover's internal knowledge.

Conceptually:

$$
M_t:W\rightarrow K.
$$

Unobserved locations may have:

$$
M_t(p)=unknown.
$$

The World Model is updated using observations:

$$
M_{t+1}
=
update(M_t,O_t).
$$

For an observation containing:

$$
O_t(p_i)=k_i,
$$

the update establishes:

$$
M_{t+1}(p_i)=k_i.
$$

Cells not contained in the observation remain unchanged:

$$
p\notin dom(O_t)
\Rightarrow
M_{t+1}(p)=M_t(p).
$$

The World Model is the authoritative representation of the rover's accumulated environmental knowledge.

---

## 4.6 Plan

A Plan is a finite ordered sequence of Actions.

$$
P\in A^*
$$

or:

$$
P=(a_1,\ldots,a_n),
\qquad a_i\in A.
$$

A Plan is not an Action.

An empty plan:

$$
P=()
$$

may be valid when no action is required, such as when the rover has already reached its goal.

Failure to find a plan must not be represented ambiguously as a successful empty plan.

---

## 4.7 Execution Result

An Execution Result represents the outcome of attempting an Action.

Conceptually:

```text
ExecutionResult
├── action
├── status
└── resulting_position
```

The initial status space may include:

$$
\{
success,
blocked
\}.
$$

The exact representation may evolve as execution requirements become more detailed.

An Action remains distinct from its result:

$$
Action\neq ExecutionResult.
$$

---

## 4.8 Rover State

The initial Rover State is:

$$
R_t=(p_t,g)
$$

where:

- \(p_t\) is the current rover position,
- \(g\) is the destination.

Conceptually:

```text
RoverState
├── position : Position
└── goal     : Position
```

The environment imposes:

$$
p_t\in W\setminus O
$$

for a valid rover state.

---

## 4.9 Environment State

The initial environment can be represented by:

$$
E=(W,O,G)
$$

where:

- \(W\subset\mathbb Z^2\) is the set of valid cells,
- \(O\subseteq W\) is the obstacle set,
- \(G\in W\) is the goal.

Therefore:

$$
O\subseteq W
$$

and:

$$
G\in W.
$$

The rover position must satisfy:

$$
p_t\in W\setminus O.
$$

---

# 5. Data Contracts

## 5.1 Position Contract

$$
Position=\mathbb Z^2.
$$

A Position:

- contains exactly two integer coordinates,
- supports coordinate equality,
- does not determine whether it is valid in a particular Environment.

---

## 5.2 Action Contract

$$
a\in A.
$$

Every Action has a defined displacement:

$$
\delta(a).
$$

Action representation must prevent arbitrary unsupported action values from entering the domain.

---

## 5.3 Observation Contract

An Observation:

- originates from the Sensor,
- contains only information available through sensing,
- identifies the information observed at the sensing step,
- does not provide unrestricted access to Environment state.

---

## 5.4 World Model Contract

For:

$$
M'=update(M,O),
$$

the update must satisfy:

$$
p\notin dom(O)
\Rightarrow
M'(p)=M(p).
$$

Observed information replaces or establishes the corresponding knowledge state according to the World Model's update rules.

---

## 5.5 Plan Contract

$$
P=(a_1,\ldots,a_n)
$$

where:

$$
\forall i,\quad a_i\in A.
$$

The Plan specifies intended actions, not guaranteed execution.

---

## 5.6 Execution Contract

Given:

$$
a\in A
$$

and the current Rover and Environment states, execution produces:

$$
(R',X)
$$

where \(X\) describes the execution outcome.

Successful movement must preserve the Environment's validity constraints.

---

# 6. Component Contracts

## 6.1 Environment

The Environment owns the actual simulated world.

It is responsible for:

- representing the environment,
- determining valid positions,
- representing obstacles,
- enforcing movement constraints,
- applying movement effects.

Conceptually:

$$
Environment:
(E,R,a)\rightarrow(E,R',X).
$$

It does not perform route planning.

---

## 6.2 Sensor

The Sensor transforms accessible environmental information into an Observation.

$$
Sensor:
(E,R,C)\rightarrow O.
$$

It does not update the World Model.

---

## 6.3 World Model

The World Model transforms existing knowledge using an Observation.

$$
WorldModel:
(M,O)\rightarrow M'.
$$

It does not directly inspect the Environment.

---

## 6.4 Planning

Planning generates a Plan using the rover's available knowledge.

$$
Planning:
(M,R,g)\rightarrow P.
$$

It must not directly inspect hidden Environment state.

It must not execute Actions.

---

## 6.5 Controller

The Controller selects the next Action from the current Plan and rover state.

$$
Controller:
(P,R)\rightarrow a.
$$

It does not generate the route.

---

## 6.6 Rover

The Rover represents and executes the rover's state transition.

Conceptually:

$$
R,a\rightarrow(R',X).
$$

The Rover does not decide which route should be taken.

---

## 6.7 Simulation

The Simulation coordinates component interaction and simulation progression.

It is responsible for:

- advancing simulation steps,
- invoking components in the appropriate order,
- determining termination,
- coordinating events and observability,
- maintaining deterministic execution where required.

It should not absorb the domain responsibilities of the other components.

---

# 7. State and Invariants

The principal system states are:

$$
E_t,\quad R_t,\quad C_t,\quad M_t,\quad P_t,\quad \Sigma_t.
$$

The overall simulation state can therefore be represented conceptually as:

$$
S_t=
(E_t,R_t,C_t,M_t,P_t,\Sigma_t).
$$

Important invariants include:

### Environment

$$
O\subseteq W
$$

$$
G\in W
$$

### Rover

$$
p_t\in W\setminus O
$$

### Action

$$
a_t\in A
$$

### Plan

$$
P_t\in A^*
$$

### World Model

Unobserved information is not implicitly converted into known environmental state.

### Architectural knowledge boundary

$$
Environment
\not\rightarrow
WorldModel
$$

directly.

The World Model receives environmental information through:

$$
Environment
\rightarrow
Sensor
\rightarrow
Observation
\rightarrow
WorldModel.
$$

---

# 8. Data Flow

The principal data flow is:

$$
E_t,R_t,C_t
\rightarrow
O_t
$$

$$
M_t,O_t
\rightarrow
M_{t+1}
$$

$$
M_{t+1},R_t,g
\rightarrow
P_t
$$

$$
P_t,R_t
\rightarrow
a_t
$$

$$
E_t,R_t,a_t
\rightarrow
R_{t+1},X_t.
$$

The complete conceptual loop is:

$$
\boxed{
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
}
$$

followed by another iteration when the simulation continues.

---

# 9. Execution Model

At each simulation step:

### 1. Observe

$$
O_t=observe(E_t,R_t,C_t).
$$

### 2. Update

$$
M_{t+1}=update(M_t,O_t).
$$

### 3. Plan

When planning is required:

$$
P_t=plan(M_{t+1},R_t,g).
$$

### 4. Select

$$
a_t=select(P_t,R_t).
$$

### 5. Execute

$$
(R_{t+1},X_t)
=
execute(E_t,R_t,a_t).
$$

### 6. Evaluate

The simulation determines whether:

- the action succeeded,
- the plan remains valid,
- replanning is required,
- the goal has been reached,
- the simulation should terminate.

This produces the next simulation state.

## Movement Execution Contract

### Responsibilities

The Environment determines whether a candidate movement is valid under the actual world's rules.

The Rover owns its current position and applies the result of an attempted movement.

The Simulation coordinates execution and handles the resulting system-level behavior.

### Operation

Conceptually:

\[
execute(E,R,a)\rightarrow(R',X)
\]

where \(E\) is the Environment, \(R\) is the initial Rover state, \(a\) is a valid Action, \(R'\) is the resulting Rover state, and \(X\) is the Execution Result.

### Transition Rules

For a movement action \(a\), calculate:

\[
p_c=p_t+\delta(a).
\]

If \(p_c\in W\setminus O\), the movement succeeds and:

\[
p\_{t+1}=p_c.
\]

Otherwise, the movement is blocked and:

\[
p\_{t+1}=p_t.
\]

The `stay` action succeeds without changing the position.

Unsupported action values are invalid inputs and are distinct from blocked movements.

### Invariants

Every resulting rover position must satisfy:

\[
p\_{t+1}\in W\setminus O.
\]

A blocked movement must preserve the rover's position.

A successful movement must follow the displacement defined by its Action.

The Environment does not perform route planning, and the Simulation does not duplicate the Environment's movement rules.

---

# 10. Design Boundaries

The following boundaries are part of the design.

## 10.1 Environment / World Model

The Environment represents actual state.

The World Model represents rover knowledge.

They must not be treated as interchangeable.

---

## 10.2 Sensor / World Model

The Sensor produces observations.

The World Model interprets and stores those observations as knowledge.

The Sensor does not own accumulated world knowledge.

---

## 10.3 Planning / Controller

Planning determines a sequence of intended actions.

The Controller selects an executable next action.

---

## 10.4 Controller / Rover

The Controller requests an Action.

The Rover executes it and produces an Execution Result.

The Controller does not directly modify rover state.

---

## 10.5 Simulation / Domain Components

Simulation coordinates the system.

It should not become a substitute for the Environment, Planner, Rover, or World Model.

---

# 11. Evolution

This design is an evolving engineering artifact.

New requirements may:

- add fields,
- add operations,
- introduce new domain objects,
- refine existing contracts,
- replace existing representations,
- split components,
- merge components,
- introduce new interfaces.

Changes should be made when required by the evolving system rather than anticipating every future rover capability.

The current design therefore establishes a stable initial boundary while leaving implementation details open where the requirements do not yet constrain them.

---

# 12. Related Documents

- [Requirements](requirements.md)
- [Architecture](architecture.md)
- [Development Model](development-model.md)
- [Events](events.md)
- [Documentation Guide](documentation-guide.md)
- [Changelog](../CHANGELOG.md)
