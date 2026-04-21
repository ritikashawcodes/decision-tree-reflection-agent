# Design Write-Up — The Daily Reflection Tree
**DT Fellowship Assignment | BA/DS Candidate**
---

## Psychological Design 

The hardest part of this assignment was not writing questions — it was designing questions that a real, tired person at the end of a workday would still answer **honestly instead of mechanically clicking through**.

The core design constraint was simple:

> If the question feels abstract, people perform.
> If the question feels real, people reveal themselves.

So every question was anchored in **specific workplace situations that people silently experience but rarely articulate directly**.

---

## How I Designed the Branching — Trade-offs Made

Each axis is anchored in a realistic workplace situation to capture actual decision-making rather than theoretical self-description.

---

### Axis 1 — Ownership (Internal vs External Control)

**Core scenario:**

> “You made a mistake. Nobody has noticed yet.”

This question was designed because there is no socially “safe” answer. Every option reveals a different instinct:

* Take ownership immediately
* Delay or avoid acknowledgment
* Quietly fix it
* Seek validation before acting

The intent was to surface **real attribution behavior in the moment of pressure**, not self-reported personality.

A follow-up scenario:

> “You gave everything to a piece of work and were told to change it”

This explores how people react to feedback under emotional investment. Some defend their work, others adapt immediately. In real environments, both reactions are valid — which is what makes the question useful.

The design focus here was not correctness, but **how people interpret feedback: as identity threat or as information**.

---

### Axis 2 — Contribution vs Recognition

**Core scenario:**

> “You did most of the work. Credit was split equally.”

This was designed as a controlled ambiguity test. Every option is socially defensible:

* Speak up privately
* Stay silent
* Raise a system issue
* Accept it as part of the job

This ambiguity is intentional. It prevents “obvious good behavior” selection and forces users to reveal their default orientation under fairness tension.

A branching scenario:

> “A teammate is making a clear mistake. What do you do?”

This tests real workplace behavior under friction. The key distinction is between:

* Fixing the problem directly (efficiency, but no learning transfer)
* Explaining it (effortful but developmental)
* Staying silent (social comfort over responsibility)

The intent was to capture **discretionary effort vs passive participation**, based on real team dynamics rather than idealized collaboration.

---

### Axis 3 — Self vs Others Orientation

**Core scenario:**

> “You’ve explained something three times and they still don’t get it.”

This question was designed to observe whether a person:

* Adapts communication to the other person
* Or stays anchored to their own method of explanation

The underlying distinction is between:

* Task-centered persistence
* Perspective-aware adaptation

The options were structured so that both “helpful” and “frustrated” responses feel natural, which reveals true behavioral preference rather than idealized empathy.

---

## Design Trade-offs in Branching

The first key decision was **where to introduce real divergence**. The opening question intentionally avoids branching complexity so that early engagement is smooth. The first meaningful fork only appears after emotional context is established.

This is a deliberate trade-off:

* Early simplicity improves completion
* Later branching increases signal quality

---

The second major design decision was **controlled convergence across branches**.

Instead of letting every option create a fully separate path, several branches intentionally converge at reflection nodes. This prevents exponential tree growth while preserving interpretability.

This is a trade-off between:

* Full personalization (high complexity)
* Manageable structure (buildable system)

Given the scope of the project, convergence was necessary to keep the system coherent and maintainable.

---

## Reflection Layer Design

Reflection nodes were not written as evaluation or judgment. They are designed as **interpretation prompts**, based on the previous choice path.

The goal is to:

* Mirror behavior back to the user
* Avoid moral labeling
* Encourage self-awareness instead of correction

---

## System-Level Constraint

A key constraint throughout the design was:

> The system must feel natural to interact with, but remain fully deterministic and explainable.

This required balancing:

* Human-like flow
* Strict rule-based execution
* Minimal ambiguity in routing logic

---

## What Was Intentionally Limited

To keep the system buildable within scope:

* Some similar behavioral choices converge to the same reflection node
* Cross-axis interaction is not yet modeled
* Branching depth is capped to avoid exponential explosion
* Reflections are path-based, not fully personalized per answer combination

These are deliberate simplifications to ensure the system remains structurally clean and extendable.

---

## Final Note

This project is not intended to classify or evaluate users.

It is a structured attempt to represent **how real decisions under workplace pressure can be mapped into a deterministic system**, using simple data structures and controlled branching logic.

---

## Psychological Sources That Informed the Design

This system is not based on formal academic study of specific papers, but it draws from widely accepted psychological concepts about behavior, motivation, and reflection.

It is also influenced by **personal observation and experience** — particularly around how people respond to mistakes, feedback, recognition, and team dynamics in real work environments.

| Concept | How It Was Applied |
|--------|-------------------|
| Locus of Control | Axis 1 questions test whether the user takes ownership (internal) or avoids responsibility (external), especially in mistakes and feedback situations |
| Growth Mindset | Branches differentiate between learning-oriented behavior (asking, adapting) and defensive behavior (avoiding, staying silent) |
| Contribution vs Entitlement | Axis 2 scenarios surface whether the user focuses on adding value or on receiving recognition |
| Prosocial Behavior | Questions around helping teammates test whether the user actively contributes or avoids discomfort in team settings |
| Perspective-Taking | Axis 3 evaluates how much the user considers others vs staying focused only on their own tasks |

### Design Principle

The goal was not to diagnose personality, but to:
- surface patterns in behavior
- make them visible through structured choices
- and prompt reflection that can lead to change

These concepts were applied practically — shaped by both general psychological understanding and real-world observation — rather than strict academic frameworks.

---

## What I Would Improve With More Time

**1. Capture patterns across axes.**  
Each axis is currently evaluated independently. In reality, interesting insights come from combinations — for example, someone taking ownership individually but expecting recognition from others. I would surface these patterns in the summary to make it more meaningful.

**2. Make Web based UI.** 
Extend the current CLI interface into a lightweight web application (e.g., using Flask) to improve usability and accessibility.

**3. Test with real users.**  
So far, testing has been limited to simulated scenarios. Real users would help identify which questions feel natural, where people disengage, and how the wording can be improved.

---

*Tree stats: 53 total nodes | 10 question nodes | 3 axes | 4 unique end summaries*
