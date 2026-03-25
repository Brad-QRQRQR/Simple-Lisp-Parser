# Simple Lisp Parser & Interpreter

**Institution:** National Central University (NCU)  
**Course:** Compiler Course - Final Project

A lightweight, fully functional Mini Lisp Interpreter written in Python. This project parses and evaluates Lisp-like expressions, providing a robust execution environment that supports core Lisp features including mathematical operations, logical operators, variable definitions, and function executions.

## About The Project

This project implements a complete language processing pipeline: from lexical analysis and parsing to Abstract Syntax Tree (AST) transformation and execution. It uses the `lark` parsing library to generate the parser and handle the grammar, while the underlying execution engine evaluates the AST and manages variable scoping/environments.

## Technology Stack

* **Language:** Python 3.x
* **Parser Library:** [Lark](https://github.com/lark-parser/lark) (An Earley/LALR(1) parsing toolkit for Python)
* **Package Management:** `uv`

## Architecture

For this project, I developed the complete parsing and execution pipeline. The architecture is cleanly separated into different modules to handle the lifecycle of Lisp interpretation:

### 1. Grammar & Lexical Analysis (`scripts/grammar.py`)
* Designed the formal Context-Free Grammar (CFG) for the Mini Lisp language.
* Defined lexical rules for tokens such as `PLUS`, `MINUS`, numbers, identifiers, and nested list structures.

### 2. AST Transformation (`scripts/trans.py`)
* Implemented a custom `Transformer` (`ToPy`) subclassing Lark's transformer.
* Responsible for converting the raw parse tree into manageable Python objects and intermediate representations before evaluation.

### 3. Execution Engine & Environment (`scripts/runner.py` & `scripts/calculation.py`)
* **Environment Management:** Utilized Python's `ChainMap` to handle lexical scoping, allowing for local and global variable tracking during function calls.
* **Interpreter Logic:** Built the recursive evaluation engine that traverses the AST and executes Lisp commands.
* **Built-in Functions:** Implemented core operations (`builtin_plus`, `builtin_minus`, `builtin_mul`, `builtin_div`, logical comparisons, etc.) in a decoupled calculations module.

## Getting Started

### Prerequisites
Make sure you have Python 3.x installed. You can use `uv` to manage the project:
```bash
uv sync
```

To test the parser and runner, use:
```bash
uv run main.py *.lsp
```