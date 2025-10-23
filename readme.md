# Scientific Calculator - PyQt5 Modern Edition (Detailed Documentation)
This document explains every operation, the libraries used and why, and provides a guided walk-through of the codebase to help understand and extend the project.

Project nameplate shown in the UI: PYTHON PROJECT BY SHANVI – UID 24BCS10058

Overview
--------
- Desktop GUI built with PyQt5 for Windows/Linux/macOS.
- Modern dark and light themes, rounded corners, subtle shadows.
- Standard and scientific functions, memory keys, history panel, keyboard input, clipboard integration.

Setup
-----
1) Install Python 3.8+ and select the interpreter in VS Code.
2) Optional: create/activate a virtual environment.
3) Install dependencies: pip install PyQt5
4) Run: python main.py

User Interface Overview
-----------------------
- Displays: Expression (editable) and Result (read-only), both right-aligned with large font.
- Controls:
  - Angle Mode dropdown: Degree or Radian.
  - Theme button: toggles between modern_dark and modern_light.
  - AC button: clears expression and result.
- Memory row: MC, MR, M+, M-.
- Scientific button rows: sin, cos, tan, asin, acos, atan, log, ln, sqrt, x^y, exp, factorial, π, e, (, ), %, Back.
- Basic button rows: digits 0–9, ., +, −, ×, ÷, =.
- History panel: lists last 10 calculations; double-click an entry to reuse its expression. Clear History button empties the list.
- Status bar: displays success messages and errors.

Expressions and Operators
-------------------------
Basic arithmetic
- + : Addition
- − : Subtraction (keyboard '-' maps to this)
- × : Multiplication (keyboard '*' displays as ×, evaluates as *)
- ÷ : Division (keyboard '/' displays as ÷, evaluates as /)
- % : Modulo (remainder). Example: 10 % 3 => 1
- Parentheses: ( and ) for precedence control.
- Decimals: . for floating-point numbers.

Power
- ^ : Exponentiation (power). Internally translated to Python '**'.
- Example: 2 ^ 3 => 8

Constants
- π (or Π) : Pi ≈ 3.14159
- e : Euler’s number ≈ 2.71828

Trigonometric functions
- sin(x), cos(x), tan(x) : Input x is interpreted using the current Angle Mode.
- Degree mode: x is converted to radians internally (sin(radians(x))).
- Radian mode: x is used directly.
- Example: sin(30) in Degree mode => 0.5

Inverse trigonometric functions
- asin(x), acos(x), atan(x) : Return the angle.
- Degree mode: return value is converted to degrees.
- Radian mode: return value is in radians.
- Example: asin(0.5) in Degree mode => 30

Logarithms and exponentials
- log(x) : Base-10 logarithm (math.log10). Requires x > 0.
- ln(x) : Natural logarithm (math.log). Requires x > 0.
- exp(x) : e^x (math.exp).

Roots and factorial
- sqrt(x) : Square root. Requires x ≥ 0.
- factorial(x) : Factorial of integer part of x; uses math.factorial(int(x)). Valid for non-negative integers.

Error handling
- Domain errors (like ln(0), sqrt(-1)) show a dialog and a status bar message.
- Syntax errors are caught and reported without crashing.

Memory operations
- MC : Clears memory (sets to 0).
- MR : Inserts the stored memory value into the current expression.
- M+ : Adds current result to memory.
- M- : Subtracts current result from memory.

History
- Stores up to 10 entries of the form 'expression = result'.
- Oldest entries are removed when the limit is exceeded.
- Double-click an entry to load its expression into the input.

Keyboard and Clipboard
- Enter/Return : Evaluate (same as =).
- Backspace : Delete one character from expression.
- Esc : Clear both displays.
- Ctrl+C : Copy result to clipboard.
- Ctrl+V : Paste clipboard text into expression.
- Keyboard '*' and '/' map to × and ÷ for display, but evaluate as multiplication/division.

Libraries Used and Why
----------------------
Python standard library
- sys : Application management, handles command-line arguments, and clean exit.
- math : Accurate scientific computations (trigonometric, logarithmic, exponential, factorial, constants).

PyQt5
- QtCore.Qt : Provides keyboard modifiers/keys and alignment constants used in the UI.
- QtGui.QFont, QKeySequence : Font styling and standard shortcuts (Ctrl+C/Ctrl+V).
- QtWidgets : Main GUI components:
  - QApplication : Application event loop.
  - QMainWindow : Main window container with status bar and central widget.
  - QWidget, QFrame : Containers for layouts and visual grouping.
  - QLineEdit : Expression and result displays.
  - QPushButton : All calculator buttons.
  - QLabel : Nameplate and labels.
  - QListWidget : History list.
  - QGridLayout, QVBoxLayout, QHBoxLayout : Layout management for button grids and panels.
  - QComboBox : Angle mode control.
  - QAction, QMenuBar, QStatusBar : Shortcuts and status messages.
  - QMessageBox : User-friendly error dialogs.
  - QGraphicsDropShadowEffect : Adds subtle shadows for modern feel.

Style Sheets (QSS)
- The application loads styles from style.qss with two sections tagged as '# THEME: modern_dark' and '# THEME: modern_light'.
- Rounded corners (border-radius), hover/pressed states, and color schemes provide modern aesthetics.
- If style.qss is missing, built-in minimal styles are applied.

Code Walk-through
------------------
File: main.py
- SafeEvaluator: Encapsulates expression evaluation safely.
  - set_angle_mode(mode) : Switches Degree/Radian behavior.
  - _wrap_trig() : Wraps trig functions to convert inputs or outputs depending on angle mode.
  - names() : Exposes allowed math functions/constants to the evaluator (no __builtins__).
  - preprocess(expr) : Replaces UI symbols (×, ÷, ^, π/Π) with Python-friendly tokens.
  - eval(expr) : Compiles and evaluates with a restricted namespace; raises exceptions to be handled by UI.
- load_qss_theme(theme_name) : Reads style.qss and extracts the selected theme block; falls back to built-ins.
- CalculatorWindow(QMainWindow): Builds and wires the GUI.
  - Displays: expression_edit (editable) and result_edit (read-only).
  - Controls: angle mode combo, theme toggle, AC.
  - Memory row: MC/MR/M+/M- with handlers updating an internal memory float.
  - Buttons grid: scientific and basic rows; functions auto-insert '('.
  - Nameplate: bottom label with required text and accent color.
  - History panel: QListWidget storing last 10 entries; double-click inserts expression.
  - Status bar: transient messages and error reporting.
  - Shortcuts: copy/paste actions bound to standard key sequences.
  - apply_theme() : Loads QSS and updates toggle label.
  - on_button(t) : Interprets button text, maps symbols, inserts into expression, or triggers evaluation.
  - on_equals() : Preprocess/evaluate and record history; errors shown via show_error().
  - keyPressEvent(e) : Keyboard handling (Enter/Escape/Backspace/typing).
  - show_error(msg) : Status bar + QMessageBox for user-friendly feedback.
- main(): Creates QApplication, shows the window, enters event loop.

File: style.qss
- Contains two complete themes for dark and light modes with modern visuals.
- You can tweak colors, border radii, and hover/pressed states freely.

Design Choices and Safeguards
-----------------------------
- Safe evaluation: eval() is limited to a curated namespace; __builtins__ are disabled to prevent unsafe access.
- Preprocessing phase ensures user-friendly symbols (×, ÷, ^, π) translate into correct Python/math operations.
- Angle mode consistency: inputs for sin/cos/tan are interpreted per mode; inverse trig outputs are converted back to the selected mode.
- Error messages are visible yet unobtrusive; dialogs prevent silent failures.
- History cap keeps the UI uncluttered and responsive.

Extending the Calculator
------------------------
- Add functions: include mapping in SafeEvaluator.names() and, if needed, wrap in _wrap_trig().
- Add buttons: extend the sci_rows/basic_rows lists and wire in on_button().
- Add themes: create new QSS section labeled '# THEME: your_theme' and update apply_theme() to select it.
- Add angle options: extend the combo box and adjust conversions accordingly.

Examples
--------
- sin(45) in Degree mode => 0.707106...
- ln(e) => 1
- 3 × (2 + 5) => 21
- 2 ^ 5 => 32
- sqrt(16) => 4
- factorial(5) => 120

Troubleshooting
---------------
- If PyQt5 is not found, install with: pip install PyQt5 (ensure correct interpreter/venv).
- Keyboard '*' and '/' appear as × and ÷ respectively; this is expected and purely cosmetic.
- Domain errors: check your inputs (e.g., log requires x > 0).

Credits
-------
- Project by Shanvi (UID 24BCS10058).

License
-------
Educational use.