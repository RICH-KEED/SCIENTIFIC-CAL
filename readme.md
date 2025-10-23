# Scientific Calculator — Project Case Study

Overview
--------
This repository contains a compact Python-based scientific calculator application implemented with a focus on clarity, testability, and a modern desktop UI.

Note: Any personal nameplate previously included in the UI and earlier documentation has been removed. The application and this README no longer show the line "PYTHON PROJECT BY SHANVI – UID 24BCS10058".

Highlights
----------
- Desktop GUI (PyQt5/PySide compatible)
- Standard + scientific operations (trig, logs, powers, roots, factorial)
- Keyboard support, history, memory operations, clipboard shortcuts
- Two theme blocks in `style.qss` (modern_dark and modern_light)

Repository layout
-----------------
- `main.py` — application entry point and UI wiring
- `style.qss` — stylesheet for theming and visual polish
- `readme.md` — this document

Design summary
--------------
- Separation of concerns: calculator logic is kept separate from UI code for easier testing and reuse.
- Safe expression evaluation: user expressions are preprocessed and evaluated in a restricted namespace to reduce risk.
- Theme-driven UI: visual changes are applied via `style.qss` so logic files remain untouched.

Prerequisites
-------------
- Python 3.8 or newer
- (Optional) Virtual environment tooling: `venv` or similar
- GUI backend: PyQt5 or PySide2/6 if the application is run with a Qt-based UI

Clone and setup
---------------
1. Clone the repository:

   git clone https://github.com/RICH-KEED/SCIENTIFIC-CAL.git
   cd "scientific cal"

2. (Recommended) Create a virtual environment and activate it on Windows PowerShell:

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

3. Install dependencies (if you add any):

   pip install -r requirements.txt

   Note: This project keeps dependencies minimal. If you use the GUI, install PyQt5 explicitly:

   pip install PyQt5

Run the app
-----------
From the project root, run:

   python main.py

If the application window does not appear, verify that a Qt backend (PyQt5 or PySide) is installed and that your virtual environment is active.

Usage notes
-----------
- Angle mode: switch between Degree and Radian for trigonometric functions.
- History: the app stores recent calculations; double-click an entry to reuse it.
- Memory: MC/MR/M+/M- behave as standard calculator memory controls.
- Input symbols: × and ÷ are shown in the UI but evaluated as `*` and `/` respectively.

Troubleshooting
---------------
- Missing PyQt5 error: run `pip install PyQt5` in your active environment.
- PowerShell script policy blocking activation: run the recommended activation command for your shell or consult Microsoft docs on execution policies.

Contributing
------------
1. Fork the repository.
2. Create a branch for your feature/fix.
3. Run and test your changes locally.
4. Open a pull request with a clear description.

License
-------
This repository is provided for educational and demonstration purposes. Add or update a LICENSE file if you plan to publish or distribute.

Contact
-------
Open an issue or supply a pull request for questions, fixes, or enhancements.

---

End of case study README