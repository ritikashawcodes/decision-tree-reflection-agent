# 🌙 Daily Reflection Agent

## 📌 Overview

A **CLI-based reflection system** built using a **deterministic decision tree**.
It simulates an adaptive conversation where each user choice drives the next step, tracks behavioral signals, and generates a personalized summary.

Unlike traditional surveys, this system:

Adapts based on user responses
Tracks behavioral patterns
Generates a personalized reflection summary

The goal is to model real-world decision-making and self-reflection using a data-driven approach.

---

## ⚙️ How It Works

### 🌳 Data Layer

* File: `/tree/reflection-tree.tsv`
* Each row = one node in the tree
* Node types: `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end`
* The tree defines full conversation flow (no hardcoded logic)

### 🤖 Execution Engine

* File: `/agent/agent.py`
* Loads tree from TSV
* Displays questions and captures input
* Routes to next node using deterministic rules
* Tracks answers + signals
* Outputs final reflection summary

---

## 🧠 Core Design

The system evaluates behavior across **3 axes**:

| Axis   | Focus        | Spectrum                   |
| ------ | ------------ | -------------------------- |
| Axis 1 | Ownership    | External → Internal        |
| Axis 2 | Contribution | Entitlement → Contribution |
| Axis 3 | Perspective  | Self → Others              |

Each choice adds signals like:

```
axis1:internal
axis2:contribution
axis3:self
```

Final summary is based on dominant signals.

---

## 🚀 Run the Project

```bash
cd decision-tree-reflection-agent
python agent/agent.py
```

**Required structure:**

```
/decision-tree-reflection-agent
├── /tree/reflection-tree.tsv
├── /agent/agent.py
└── README.md
```

---

## 💡 Key Features

* Deterministic branching (no randomness)
* Data-driven (tree editable without code changes)
* State tracking (answers + signals)
* Personalized reflection output
* Scalable structure

---

## ⚠️ Design Choices

* **Decision tree over survey** → adaptive + meaningful flow
* **TSV over JSON** → easier to edit and debug
* **No LLM usage** → predictable, testable system

---

## 🔧 Improvements (Next Steps)

* Capture patterns across axes
* Make Web based UI
* Test with real users

---

