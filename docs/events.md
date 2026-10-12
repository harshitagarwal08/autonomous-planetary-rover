# Events

## Contents

1. [Purpose](#1-purpose)
2. [Event Model](#2-event-model)
3. [Events and Actions](#3-events-and-actions)
4. [Initial Event Types](#4-initial-event-types)
5. [Event Information](#5-event-information)
6. [Event Flow](#6-event-flow)
7. [Event Ownership](#7-event-ownership)
8. [Observability](#8-observability)
9. [Evolution](#9-evolution)
10. [Related Documents](#10-related-documents)

---

# 1. Purpose

This document defines the event model used to represent meaningful occurrences within the rover system.

Events provide a mechanism for recording and observing significant changes or occurrences during simulation and execution.

---

# 2. Event Model

An event represents an occurrence that happened at a particular point in system execution.

Conceptually:

$$
e=(type,time,context)
$$

where:

- `type` identifies the kind of event,
- `time` identifies the simulation step at which it occurred,
- `context` contains information relevant to that occurrence.

Events describe what happened.

They do not themselves perform the action that caused the event.

---

# 3. Events and Actions

An Action is an operation requested for execution.

An Event records an occurrence.

Therefore:

$$
\boxed{Action\neq Event}
$$

For example:

```text
ActionSelected
    ↓
ActionExecuted
```

The selected Action may be:

```text
right
```

while the resulting events may indicate:

```text
ActionSelected
ActionExecuted
```

or:

```text
ActionSelected
CollisionDetected
ActionExecuted
```

depending on the execution model.

---

# 4. Initial Event Types

The initial event model includes the following event types.

| Event                  | Meaning                                          |
| ---------------------- | ------------------------------------------------ |
| `SimulationStarted`    | Simulation execution began                       |
| `ObservationReceived`  | Sensor produced an observation                   |
| `WorldModelUpdated`    | Rover knowledge was updated                      |
| `PlanCreated`          | Planning produced a plan                         |
| `ActionSelected`       | Controller selected an action                    |
| `ActionExecuted`       | An action execution completed                    |
| `CollisionDetected`    | An attempted movement encountered a collision    |
| `ReplanningRequired`   | Existing planning became invalid or insufficient |
| `GoalReached`          | Rover reached the destination                    |
| `SimulationTerminated` | Simulation execution ended                       |

These represent the initial event vocabulary and may be expanded as requirements evolve.

---

# 5. Event Information

An event should contain enough information to identify and understand the occurrence.

Depending on the event type, this may include:

- simulation step,
- event type,
- rover state,
- position,
- action,
- observation information,
- plan information,
- execution result,
- termination reason.

Not every event requires every field.

The event structure should remain specific enough to be useful without duplicating the entire system state.

---

# 6. Event Flow

Events are generated as consequences of system activity.

A simplified execution sequence is:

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

while the corresponding events may include:

$$
\begin{aligned}
&ObservationReceived\\
&WorldModelUpdated\\
&PlanCreated\\
&ActionSelected\\
&ActionExecuted\\
&GoalReached
\end{aligned}
$$

The event sequence therefore describes the history of occurrences rather than defining the system's execution algorithm.

---

# 7. Event Ownership

Components are responsible for identifying events associated with their own meaningful operations.

Examples:

| Component         | Relevant events                             |
| ----------------- | ------------------------------------------- |
| Simulation        | `SimulationStarted`, `SimulationTerminated` |
| Sensor            | `ObservationReceived`                       |
| World Model       | `WorldModelUpdated`                         |
| Planning          | `PlanCreated`, `ReplanningRequired`         |
| Controller        | `ActionSelected`                            |
| Rover/Environment | `ActionExecuted`, `CollisionDetected`       |
| Simulation/System | `GoalReached`                               |

The event system may centralize event collection and recording, but centralization of event recording must not transfer domain responsibility away from the relevant component.

---

# 8. Observability

Events provide a basis for observing and reconstructing significant system behavior.

They may later support:

- debugging,
- deterministic replay,
- simulation analysis,
- testing,
- performance analysis,
- failure investigation.

Event recording should not require every internal operation to become an event.

Only meaningful occurrences should normally be recorded.

---

# 9. Evolution

The event model may evolve as new capabilities and requirements are introduced.

New events may be added when a meaningful occurrence needs to become observable.

Existing events may be refined if their information is insufficient or their semantics change.

Events should not be added solely for the purpose of increasing the apparent amount of observability.

---

# 10. Related Documents

- [Requirements](requirements.md)
- [Architecture](architecture.md)
- [Design](design.md)
- [Development Model](development-model.md)
