# Computational Theory & Algorithms Library

A collection of core Computer Science algorithms and theoretical models implemented in Python. This repository focuses on the clean implementation of Automata Theory, Number Theory, and String Processing algorithms.

## Features

### 1. Automata Visualization
- **Pushdown Automata (PDA)**: A Graphviz-based visualizer that renders state transitions for Context-Free Grammars.
- Supports custom states, start/accept pointers, and stack operations (`pop` -> `push`).

### 2. Number Theory
- **Chinese Remainder Theorem (CRT)**: Implementation using the Extended Euclidean Algorithm to solve systems of congruences.
- **Extended GCD**: Recursive implementation to find integer coefficients for linear combinations.

### 3. String Algorithms
- **Naive String Matching**: A robust implementation of the sliding window pattern matching algorithm.

## Getting Started

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   # Note: You also need Graphviz installed on your system (apt-get install graphviz or brew install graphviz)