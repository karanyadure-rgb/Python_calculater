# 🧮 Python Calculator Toolkit

Welcome to the **Python Calculator Toolkit**! This repository features a collection of clean, command-line calculation utilities designed to showcase clean code architecture, error handling, and functional programming paradigms in Python.

Instead of heavy, hard-coded conditional structures (`if-elif` chains), these scripts utilize **dictionary dispatch mapping** and **higher-order functions** to handle arithmetic elegantly and efficiently.

---

## 📂 Project Architecture

The toolkit provides two distinct calculation patterns depending on your computational needs:

### 1. Simple Two-Number Calculator (`continue_operater.py`)
A highly intuitive, terminal-based calculator designed for quick operations between pairs of values.
* **Dictionary Dispatch:** Maps standard operator characters (`+`, `-`, `*`, `/`, `%`) directly to dedicated functions, ensuring modularity.
* **Fault-Tolerant Arithmetic:** Built-in validation loops guard against invalid user inputs and catch division-by-zero errors gracefully without crashing the application state.
* **Continuous Execution:** Features a post-calculation loop asking the user if they want to run another calculation.

### 2. Advanced Functional Calculator (`advance_calculater.py`)
An advanced execution pipeline engineered to process mathematical operations across a dynamic sequence of multiple numbers.
* **Functional Reduction:** Harnesses `functools.reduce` alongside anonymous `lambda` expressions to collapse lists of arbitrary sizes down to a single outcome.
* **Streamlined Stream Input:** Features a localized data collection routine utilizing Python's walrus operator (`:=`) for swift, dynamic list tokenization.

---

## 🛠️ Tech Stack
* **Language:** Python 3.8+
* **Core Paradigms:** Functional Programming (`reduce`), Object-Oriented/Procedural hybrid patterns, Dictionary Dispatching

---

## 🚀 Getting Started

### Prerequisites
Make sure you have Python 3.8 or higher installed on your computer to support the syntax patterns (like the walrus operator).
* [Download Python](https://www.python.org/downloads/)

