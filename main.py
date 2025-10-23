import sys
import math
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QKeySequence
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QGridLayout, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QListWidget, QSplitter, QFrame, QComboBox,
    QAction, QMenuBar, QStatusBar, QMessageBox, QGraphicsDropShadowEffect
)


class SafeEvaluator:
    def __init__(self, angle_mode="Degree"):
        self.angle_mode = angle_mode

    def set_angle_mode(self, mode):
        self.angle_mode = mode

    def _wrap_trig(self):
        def to_rad(x):
            return math.radians(x) if self.angle_mode == "Degree" else x
        def to_deg(x):
            return math.degrees(x) if self.angle_mode == "Degree" else x
        return {
            "sin": lambda x: math.sin(to_rad(x)),
            "cos": lambda x: math.cos(to_rad(x)),
            "tan": lambda x: math.tan(to_rad(x)),
            "asin": lambda x: to_deg(math.asin(x)),
            "acos": lambda x: to_deg(math.acos(x)),
            "atan": lambda x: to_deg(math.atan(x)),
        }

    def names(self):
        n = {
            "abs": abs,
            "round": round,
            "log": lambda x: math.log10(x),
            "ln": lambda x: math.log(x),
            "sqrt": lambda x: math.sqrt(x),
            "exp": lambda x: math.exp(x),
            "factorial": lambda x: math.factorial(int(x)),
            "pi": math.pi,
            "e": math.e,
        }
        n.update(self._wrap_trig())
        return n

    def preprocess(self, expr: str) -> str:
        expr = expr.replace("×", "*").replace("÷", "/")
        expr = expr.replace("^", "**")
        expr = expr.replace("π", "pi")
        # Allow unicode pi symbol fallback uppercase
        expr = expr.replace("Π", "pi")
        return expr

    def eval(self, expr: str):
        expr = self.preprocess(expr)
        allowed = self.names()
        try:
            code = compile(expr, "<expr>", "eval")
            return eval(code, {"__builtins__": None}, allowed)
        except Exception as ex:
            raise ex


def load_qss_theme(theme_name: str) -> str:
    """Load theme section from style.qss; fallback to built-in."""
    try:
        with open("style.qss", "r", encoding="utf-8") as f:
            content = f.read()
        # Sections demarcated by lines: # THEME: modern_dark / modern_light
        sections = {}
        current = None
        buf = []
        for line in content.splitlines():
            if line.strip().startswith("# THEME:"):
                if current and buf:
                    sections[current] = "\n".join(buf).strip()
                    buf = []
                current = line.strip().split(":", 1)[1].strip()
            else:
                if current:
                    buf.append(line)
        if current and buf:
            sections[current] = "\n".join(buf).strip()
        if theme_name in sections:
            return sections[theme_name]
    except Exception:
        pass
    # Built-in minimal styles
    if theme_name == "modern_dark":
        return """
QWidget { background: #121212; color: #FFFFFF; }
QLineEdit { background: #1E1E1E; color: #FFFFFF; padding: 8px; border: 1px solid #2E2E2E; border-radius: 8px; }
QPushButton { background: #2E2E2E; color: #FFFFFF; border: none; padding: 10px; border-radius: 10px; }
QPushButton:hover { background: #3A3A3A; }
QListWidget { background: #1E1E1E; color: #FFFFFF; border: 1px solid #2E2E2E; border-radius: 8px; }
QLabel#nameplate { color: #00CED1; }
"""
    else:
        return """
QWidget { background: #FAFAFA; color: #222222; }
QLineEdit { background: #FFFFFF; color: #222222; padding: 8px; border: 1px solid #CCCCCC; border-radius: 8px; }
QPushButton { background: #F0F0F0; color: #222222; border: 1px solid #DDDDDD; padding: 10px; border-radius: 10px; }
QPushButton:hover { background: #E6E6E6; }
QListWidget { background: #FFFFFF; color: #222222; border: 1px solid #DDDDDD; border-radius: 8px; }
QLabel#nameplate { color: #00CED1; }
"""


class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Scientific Calculator - PyQt Edition")
        self.resize(900, 600)
        self.memory = 0.0
        self.angle_mode = "Degree"
        self.theme = "modern_dark"
        self.evaluator = SafeEvaluator(self.angle_mode)
        self._build_ui()
        self.apply_theme()

    def _build_ui(self):
        central = QWidget(self)
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        # Left panel: calculator
        self.left_panel = QFrame()
        left_layout = QVBoxLayout(self.left_panel)
        # Shadow effect
        shadow = QGraphicsDropShadowEffect(self.left_panel)
        shadow.setBlurRadius(18)
        shadow.setOffset(0, 4)
        self.left_panel.setGraphicsEffect(shadow)

        # Displays
        self.expression_edit = QLineEdit()
        self.expression_edit.setPlaceholderText("Enter expression")
        self.expression_edit.setAlignment(Qt.AlignRight)
        self.expression_edit.setFont(QFont("Arial", 18))
        self.result_edit = QLineEdit()
        self.result_edit.setReadOnly(True)
        self.result_edit.setAlignment(Qt.AlignRight)
        self.result_edit.setFont(QFont("Arial", 18))
        left_layout.addWidget(self.expression_edit)
        left_layout.addWidget(self.result_edit)

        # Top controls: angle mode and theme toggle
        ctrl_row = QHBoxLayout()
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Degree", "Radian"])
        self.mode_combo.currentTextChanged.connect(self.on_angle_mode_change)
        self.theme_btn = QPushButton("Theme: Dark")
        self.theme_btn.clicked.connect(self.on_theme_toggle)
        self.clear_btn = QPushButton("AC")
        self.clear_btn.clicked.connect(self.on_clear_all)
        ctrl_row.addWidget(self.mode_combo)
        ctrl_row.addWidget(self.theme_btn)
        ctrl_row.addWidget(self.clear_btn)
        left_layout.addLayout(ctrl_row)

        # Memory row
        mem_row = QHBoxLayout()
        for text in ["MC", "MR", "M+", "M-"]:
            btn = QPushButton(text)
            btn.clicked.connect(lambda _, t=text: self.on_memory(t))
            mem_row.addWidget(btn)
        left_layout.addLayout(mem_row)

        # Buttons Grid
        grid = QGridLayout()
        # Scientific rows
        sci_rows = [
            ["sin", "cos", "tan", "asin", "acos", "atan"],
            ["log", "ln", "sqrt", "x^y", "exp", "factorial"],
            ["π", "e", "(", ")", "%", "Back"],
        ]
        # Basic rows
        basic_rows = [
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "−"],
            ["0", ".", "=", "+"],
        ]

        # Build scientific buttons
        for r, row in enumerate(sci_rows):
            for c, text in enumerate(row):
                btn = QPushButton(text)
                btn.clicked.connect(lambda _, t=text: self.on_button(t))
                grid.addWidget(btn, r, c)
        base_start = len(sci_rows)
        # Build basic buttons
        for r, row in enumerate(basic_rows):
            for c, text in enumerate(row):
                # replace unicode minus display but handle in click
                btn = QPushButton(text)
                btn.clicked.connect(lambda _, t=text: self.on_button(t))
                grid.addWidget(btn, base_start + r, c)
        left_layout.addLayout(grid)

        # Nameplate at bottom
        self.nameplate = QLabel("PYTHON PROJECT BY SHANVI – UID 24BCS10058")
        self.nameplate.setObjectName("nameplate")
        self.nameplate.setAlignment(Qt.AlignCenter)
        self.nameplate.setFont(QFont("Arial", 10, QFont.Bold))
        left_layout.addWidget(self.nameplate)

        # Right panel: history
        self.right_panel = QFrame()
        right_layout = QVBoxLayout(self.right_panel)
        hist_label = QLabel("History")
        right_layout.addWidget(hist_label)
        self.history_list = QListWidget()
        self.history_list.itemDoubleClicked.connect(self.on_history_use)
        right_layout.addWidget(self.history_list)
        self.clear_history_btn = QPushButton("Clear History")
        self.clear_history_btn.clicked.connect(lambda: self.history_list.clear())
        right_layout.addWidget(self.clear_history_btn)

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(self.left_panel)
        splitter.addWidget(self.right_panel)
        splitter.setSizes([650, 250])
        root.addWidget(splitter)

        # Status bar for errors/info
        self.setStatusBar(QStatusBar(self))

        # Shortcuts
        copy_act = QAction(self)
        copy_act.setShortcut(QKeySequence.Copy)
        copy_act.triggered.connect(self.on_copy)
        paste_act = QAction(self)
        paste_act.setShortcut(QKeySequence.Paste)
        paste_act.triggered.connect(self.on_paste)
        self.addAction(copy_act)
        self.addAction(paste_act)

    def apply_theme(self):
        qss = load_qss_theme(self.theme)
        self.setStyleSheet(qss)
        self.theme_btn.setText("Theme: Dark" if self.theme == "modern_dark" else "Theme: Light")

    def on_theme_toggle(self):
        self.theme = "modern_light" if self.theme == "modern_dark" else "modern_dark"
        self.apply_theme()

    def on_angle_mode_change(self, mode):
        self.angle_mode = mode
        self.evaluator.set_angle_mode(mode)

    def on_clear_all(self):
        self.expression_edit.clear()
        self.result_edit.clear()
        self.statusBar().clearMessage()

    def on_memory(self, op):
        try:
            current = float(self.result_edit.text()) if self.result_edit.text() else 0.0
        except ValueError:
            current = 0.0
        if op == "MC":
            self.memory = 0.0
            self.statusBar().showMessage("Memory cleared", 2000)
        elif op == "MR":
            self.expression_edit.setText(self.expression_edit.text() + (str(self.memory) if self.expression_edit.text() else str(self.memory)))
            self.statusBar().showMessage(f"Memory recalled: {self.memory}", 2000)
        elif op == "M+":
            self.memory += current
            self.statusBar().showMessage(f"Memory added: {current}", 2000)
        elif op == "M-":
            self.memory -= current
            self.statusBar().showMessage(f"Memory subtracted: {current}", 2000)

    def on_button(self, text):
        if text == "=":
            self.on_equals()
            return
        if text == "Back":
            self.expression_edit.backspace()
            return
        if text == "−":
            text = "-"
        if text == "×":
            text = "×"  # keep symbol; evaluator replaces to *
        if text == "÷":
            text = "÷"
        if text == "x^y":
            text = "^"
        if text in {"sin", "cos", "tan", "asin", "acos", "atan", "sqrt", "log", "ln", "exp", "factorial"}:
            insert = f"{text}("
            self._insert_text(insert)
            return
        self._insert_text(text)

    def _insert_text(self, text):
        cursor_pos = self.expression_edit.cursorPosition()
        current = self.expression_edit.text()
        new_text = current[:cursor_pos] + text + current[cursor_pos:]
        self.expression_edit.setText(new_text)
        self.expression_edit.setCursorPosition(cursor_pos + len(text))

    def on_equals(self):
        expr = self.expression_edit.text().strip()
        if not expr:
            return
        try:
            result = self.evaluator.eval(expr)
            self.result_edit.setText(str(result))
            self.statusBar().showMessage("OK", 1000)
            self._add_history(f"{expr} = {result}")
        except Exception as ex:
            self.result_edit.clear()
            self.show_error(str(ex))

    def _add_history(self, text):
        self.history_list.addItem(text)
        # Enforce max 10 entries
        while self.history_list.count() > 10:
            self.history_list.takeItem(0)

    def on_history_use(self, item):
        try:
            expr = item.text().split("=", 1)[0].strip()
            self.expression_edit.setText(expr)
        except Exception:
            pass

    def on_copy(self):
        QApplication.clipboard().setText(self.result_edit.text())
        self.statusBar().showMessage("Copied result", 1000)

    def on_paste(self):
        clip = QApplication.clipboard().text()
        self._insert_text(clip)
        self.statusBar().showMessage("Pasted to expression", 1000)

    def keyPressEvent(self, event):
        key = event.key()
        modifiers = event.modifiers()
        if modifiers & Qt.ControlModifier:
            if key == Qt.Key_C:
                self.on_copy()
                return
            if key == Qt.Key_V:
                self.on_paste()
                return
        if key in (Qt.Key_Enter, Qt.Key_Return):
            self.on_equals()
            return
        if key == Qt.Key_Escape:
            self.on_clear_all()
            return
        if key == Qt.Key_Backspace:
            self.expression_edit.backspace()
            return
        text = event.text()
        if text:
            # map caret to ^, ascii multiplication to ×, division to ÷ for display
            if text == "*":
                self._insert_text("×")
                return
            if text == "/":
                self._insert_text("÷")
                return
            self._insert_text(text)
            return
        super().keyPressEvent(event)

    def show_error(self, msg):
        self.statusBar().showMessage(msg, 4000)
        QMessageBox.warning(self, "Error", msg)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Scientific Calculator - PyQt Edition")
    win = CalculatorWindow()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()