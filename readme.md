*** Begin Expanded Case Study — Implementation Details & Deep Dive

# Project: Scientific Calculator — Case Study (expanded)

Version: October 2025

Overview
--------
This project is a small desktop scientific calculator written in Python with a Qt-based GUI (PyQt5 / PySide). The goals were:

- Build a robust, themeable calculator UI.
- Provide a safe and testable expression evaluator separated from the UI.
- Offer clear UX features: memory keys, history, angle-mode, and keyboard shortcuts.

Scope of this document
- This case study goes beyond a usage README. It documents design decisions, the evaluator contract and API, precise mapping of UI tokens to math functions, typical usage scenarios, implementation notes for important methods, unit testing guidance, and operational troubleshooting.

Project layout (what to look at)
- The main application code is in `main.py`, which wires the UI and the evaluator.
- `style.qss` contains the theme definitions and named blocks used by the UI.
- This `readme.md` is a descriptive case study and no code snippets are included.

User-facing features and behaviours (detailed)
- Expression input: users can type and edit expressions using a compact token set; the UI accepts common symbols and maps them internally to their evaluation equivalents.
- Result display: shows the evaluated result and uses formatting rules to avoid long noisy floating output.
- Buttons: the UI exposes digits, decimal point, parentheses, arithmetic operators, exponent, percent handling, constants (pi and e), memory keys, trig and other scientific functions.
- History: last N calculations are shown and can be reused by selecting or double-clicking entries.
- Memory operations: three-letter keys (MC, MR, M+, M-) provide standard calculator memory semantics mapped to a single numeric memory value.
- Angle mode: Degree and Radian modes affect trig function inputs and outputs; the UI exposes a simple toggle.
- Theme switching: theme names are parsed from `style.qss`; selecting a theme applies its style block to the UI.

Token mapping and preprocessing rules (no code)
- The UI accepts a few human-friendly tokens and converts them before evaluation. Examples:
  - The multiplication sign (`×`) and the asterisk (`*`) are treated as multiplication.
  - The division sign (`÷`) and the slash (`/`) are treated as division.
  - The caret symbol (`^`) is treated as exponentiation.
  - The pi symbol (`π`) and the letter `e` map to their mathematical constants.
  - An `Ans` token (if present in the UI) is replaced by the last computed result.
  - A trailing or unary percent symbol is interpreted as a percent operation (equivalent to dividing the preceding value by 100 in most contexts).

- Preprocessing does three important things: normalize symbols, translate UI operators into evaluator-friendly tokens, and perform a conservative whitelist check of allowed characters to reduce risk of invalid or malicious input.

SafeEvaluator — conceptual contract and API (no code)
- Responsibilities:
  - Normalize and sanitize user expressions.
  - Provide a whitelist of allowed names (constants and math functions).
  - Evaluate expressions using a restricted execution environment so that arbitrary code execution is prevented.
  - Support an angle mode setting (DEG or RAD) that automatically adjusts trig inputs/outputs.

- Public behaviors expected from the evaluator:
  - Initialization accepts an angle-mode parameter (default: RAD).
  - Ability to set or change angle mode at runtime.
  - A preprocess function that returns a safe, evaluator-ready expression string.
  - An eval function that returns numeric results or raises controlled exceptions for domain or syntax errors.

Notes on safety and implementation choices
- Use a compiled-expression approach and a carefully built namespace for names available during evaluation. Do not expose Python builtins, file or OS functions, or import mechanics. Reject obvious suspicious tokens such as double-underscore names or the `import` keyword during preprocessing.

Whitelist mapping and available functions (descriptive)
- The evaluator provides the following categories of names to expressions:
  - Numeric constants: pi, e.
  - Basic algebra: abs, round.
  - Exponential/logarithmic: pow, sqrt, log (base-10), ln (natural log alias), exp.
  - Trigonometric: sin, cos, tan and their inverses; these are wrapped in the evaluator to account for angle mode.
  - Misc: factorial (validated for non-negative integers), floor, ceil.

How trig/angle handling works (no code)
- In Radian mode, trig functions are passed their numeric input directly.
- In Degree mode, trig function inputs are converted from degrees to radians before computation; inverse trig functions convert results back to degrees before returning.

Evaluation result formatting & presentation rules (descriptive)
- Results are presented using a compact numeric format: integer-like floats are shown without a decimal point, and floating values are shown with up to a reasonable number of significant digits (the default formatting aims for clarity without losing precision). Very large or very small values are shown in exponential notation.

History and memory (data shape and persistence approach)
- History entries use a simple schema with three fields: expression text, result text, and a timestamp. The UI keeps the most recent entries in memory and caps the list to a configured maximum (for example, 200 entries).
- Persistence is handled by serializing the history list to JSON on application exit and loading it at startup. Errors during save/load are handled gracefully to avoid corrupting the user experience.

Memory behavior (semantic rules)
- The application holds one memory cell (a single numeric value). The `M+` operation adds the current numeric result to the memory store (creating it if empty). `M-` subtracts the current numeric result. `MR` recalls the stored value into the expression input, and `MC` clears it.

Testing plan (conceptual, no code)
- Unit tests should target the evaluator only. Key tests include basic arithmetic, exponent precedence, trig behavior in both DEG and RAD modes, domain errors, and syntax errors.
- UI tests are higher level and primarily manual smoke tests: launch the UI, run through example expressions, check memory and history behavior, switch themes and angle mode, and ensure the UI does not crash on invalid input.

Troubleshooting appendix (concrete steps described)
- Missing Qt package: If the application fails importing PyQt, activate your virtual environment and install the GUI package appropriate for your environment (PyQt5 or PySide).
- Blank or frozen UI: check the Python console for tracebacks. Confirm the UI event loop is starting and that there are no blocking operations running on the main thread.
- PowerShell activation blocked: Windows PowerShell may prevent running activation scripts due to ExecutionPolicy settings; temporarily adjust the policy for the current user or activate using the batch script in the virtual environment's Scripts directory.

Security note (summary)
- Dynamic expression evaluation is inherently risky if unguarded. This project reduces risk by sanitizing input and limiting the evaluator namespace. For stronger guarantees, replace the dynamic evaluator with a safe AST-based parser or a vetted library designed for expression evaluation.

Developer notes & recommended refactors
- Consider moving the evaluator into its own module for easier unit testing and smaller UI code.
- If the app grows, split the UI components into view/controller modules and add a small persistence/settings module.
- Add developer tooling: pre-commit hooks, an automated test runner, and linting/formatting rules.

Persistence & settings (approach summary)
- Save a small JSON file in the user's home directory to store history and simple settings (for example, last-selected theme and angle mode). Implement save and load functions that swallow transient IO errors and return a sensible default state when issues occur.

How to run locally (high-level instructions)
- Open a terminal in the project folder.
- Optionally create and activate a virtual environment in the project folder to isolate dependencies.
- Install the GUI dependency (PyQt5 or PySide) and test runner if you plan to run unit tests.
- Run the application entry point using the system's Python interpreter.

Next steps & how I can help (pick one or more)

1) Remove the UI nameplate permanently from `main.py` — find and delete or replace the label text. I can edit the code and run a quick smoke test.
2) Add a `requirements.txt` (e.g. `PyQt5>=5.15`, `pytest`) and commit it.
3) Extract the evaluator into its own module and add tests; I can run pytest and iterate until green.
4) Add history persistence and a small settings file for default angle mode; I can implement save/load with JSON and validate.

If you want one of these done, tell me the number and I'll implement it and run quick validations.

Contributor notes & license

If you plan to re-distribute or publish this, add a LICENSE file. MIT or BSD-2 are reasonable default choices for educational/demo code.

Contact / support

Open an issue or submit a PR with changes. If you need a version of this evaluator adapted to another UI framework (web or terminal), I can sketch the adapter.

*** End Expanded Case Study
*** Begin Layman Case Study

# Scientific Calculator — Simple Case Study

What is this?
- It's a small desktop calculator app you can run on your computer. Think of it like a physical scientific calculator but in a window on your screen.
- It does basic math (add, subtract, multiply, divide) and scientific stuff (powers, square roots, trigonometry, logarithms, factorial).

How I built it (simple)
- I used Python as the programming language because it's easy to write and read.
- For the visual part (buttons, display, windows) I used a toolkit called Qt via a Python wrapper. That just means I didn't draw everything by hand — I used ready-made buttons and input fields.
- The program has two main parts:
  1. The user interface (UI) — the buttons, screens and how you interact.
  2. The evaluator — the part that takes the text you type (like "sin(30)" or "2^5") and turns it into a number.

How to run it (very short)
1. Open a terminal (PowerShell on Windows).
2. Go to this project folder.
3. (Optional) Make a Python virtual environment and activate it.
4. Install the GUI package (PyQt5) if you don't have it.
5. Run `python main.py` and the calculator window should appear.

If you want exact commands, tell me and I will paste them for your shell.

What it can do (user features)
- Enter expressions by typing or clicking buttons.
- Basic arithmetic: +, -, ×, ÷.
- Powers and roots: ^ for power, sqrt for square root.
- Trigonometry: sin, cos, tan (works in degrees or radians depending on the setting).
- Logs: natural log (ln) and log base 10.
- Memory buttons: save a number, add to memory, recall memory, clear memory.
- History: recent calculations are saved in a list you can reuse.
- Theme: you can switch the app appearance (dark/light or other themes if provided).

Simple examples (what to type)
- 2 + 3 → 5
- 2 ^ 5 → 32
- sin(30) in Degree mode → 0.5
- ln(e) → 1

Limitations & notes
- It's a local app — nothing is sent to the internet.
- It tries to be safe when evaluating typed expressions, but don't paste code or unknown strings from untrusted sources.
- If something looks wrong, check the status bar or error message in the app; I'll help interpret it.

What I can do next for you
- Remove any author nameplate from the UI (if you still see "PYTHON PROJECT BY SHANVI ...").
- Add an easy copy/paste set of commands to run the app.
- Create a small requirements file so installing dependencies is one command.

Tell me which of the above you want and I'll do it immediately.

*** End Layman Case Study



