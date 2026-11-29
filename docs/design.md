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

The environment and the rover's World Model represent different information about a cell.

In the Environment, a cell is either traversable or non-traversable.

For the rover's World Model, a cell can have one of three knowledge states:

- `true`: known to be traversable;
- `false`: known to be non-traversable;
- `unknown`: its traversability is not currently known.

The destination is not a cell state. It is a position supplied as an external mission input.

Therefore, destination status and traversability are separate properties.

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

The World Model represents the rover's accumulated knowledge about the environment.

Let:

$$
M_t:W\rightarrow\{\text{true},\text{false},\text{unknown}\}
$$

where:

- $W$ is the set of valid environment positions;
- `true` means known traversable;
- `false` means known non-traversable;
- `unknown` means traversability is not known.

The implementation uses a sparse mapping. A position absent from the mapping is treated as unknown.

The World Model is updated using observations received through the sensing process.

It does not directly inspect the complete Environment state.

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

An execution result represents the outcome of attempting a movement action.

The current implementation represents this result using:

$$
X=(p,m)
$$

where:

- $p$ is the resulting rover position;
- $m$ indicates whether the rover changed position.

The implementation uses the `MovementResult` data structure.

An unsuccessful movement attempt does not change the rover's position.

## 4.8 Rover State

The rover maintains its operational state.

For the current implementation, its state includes:

- current position;
- internal World Model;
- last movement result;
- visited positions.

The rover does not own the destination.

The destination is supplied externally when goal-directed autonomy or simulation execution is initiated.

The current position must always be a valid traversable position in the Environment.

## 4.9 Environment State

The Environment represents the actual simulated world.

For the initial implementation:

$$
E=(W,B)
$$

where:

- $W$ is the finite set of positions in the grid;
- $B$ is the set of non-traversable positions.

The set of traversable positions is:

$$
T=W\setminus B
$$

The Environment is authoritative when determining whether a position is within bounds or traversable.

The Environment does not own the destination.

## 4.10 Destination

The destination is a position supplied as an external mission input.

Let:

$$
g\in W
$$

where $g$ denotes the destination position.

For the current implementation, a valid destination must satisfy:

$$
g\in T
$$

The destination is supplied to the goal-directed autonomy or simulation execution process.

It is not owned by the Rover or Environment.

The Environment may validate whether the supplied destination is within bounds and traversable.

## 4.11 Simulation Result

The simulation result represents the outcome of a completed simulation.

The current implementation uses:

$$
S=(s,n)
$$

where:

- $s$ is the simulation termination status;
- $n$ is the number of autonomy cycles executed.

The termination status is one of:

- `DESTINATION_REACHED`
- `EXPLORATION_EXHAUSTED`
- `MAX_CYCLES_REACHED`

The implementation represents this result using `SimulationResult` and `SimulationStatus`.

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

## 5.7 Simulation Contract

The simulation runner accepts:

$$
(R,g,N)
$$

where:

- $R$ is a Rover instance;
- $g$ is the destination position;
- $N$ is the maximum permitted number of autonomy cycles.

The simulation runner validates:

1. the supplied Rover is valid;
2. the destination is a Position;
3. the maximum cycle count is a positive integer;
4. the destination is within the Environment bounds;
5. the destination is traversable.

The simulation repeatedly executes autonomy cycles until a termination condition is reached.

The termination conditions are:

**Destination reached**

$$
p_t=g
$$

**Exploration exhausted**

No action is selected while the destination has not been reached.

**Maximum cycles reached**

$$
n=N
$$

The termination precedence is:

1. destination reached;
2. exploration exhausted;
3. maximum cycles reached.

The cycle count represents the number of autonomy cycles actually executed.

If the rover begins at the destination, the simulation terminates with zero executed cycles.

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

The Planning component generates a route using the rover's internal World Model.

The current implementation uses Breadth-First Search (BFS).

The planner considers only positions known to be traversable.

The planning result is represented by `PlanResult`.

Its `actions` field has the following meaning:

- a tuple of Actions represents a currently known route;
- `None` means no route can currently be generated from the available knowledge;
- an empty tuple means the starting position is already the destination.

A missing route does not establish that the destination is physically unreachable. It establishes only that no route is currently known through the World Model.

The planner does not access the authoritative Environment state.

## 6.5 Goal Decision

The Goal Decision component determines the next action toward the supplied destination.

The current implementation performs two operations:

1. attempts to obtain a route through the Planner;
2. if no route is currently available, attempts to select an exploration action.

If a known route exists, the first action in that route is selected.

Otherwise, the exploration mechanism attempts to move the rover toward a reachable frontier.

The current implementation does not maintain a persistent plan between autonomy cycles.

The Goal Decision component returns the next action or `None` when no action can currently be selected.

## 6.6 Rover

The Rover represents and executes the rover's state transition.

Conceptually:

$$
R,a\rightarrow(R',X).
$$

The Rover does not decide which route should be taken.

---

## 6.7 Simulation

The Simulation component coordinates repeated execution of autonomy cycles.

Its responsibilities include:

- validating simulation inputs;
- checking simulation termination conditions;
- invoking the autonomy cycle;
- counting executed cycles;
- returning the simulation result.

The simulation runner does not independently perform sensing, knowledge updates, planning, action selection, or movement.

Those responsibilities remain within the existing system components.

The current implementation does not include event recording.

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
