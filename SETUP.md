# Setting up on a new computer

You need: **VS Code**, **Python 3**, and **Git**. Works on Mac and Windows.

## 1. Install the tools

- VS Code: https://code.visualstudio.com
- Python 3: https://www.python.org/downloads (on Windows, tick **"Add Python to PATH"**)
- Git: https://git-scm.com/downloads

## 2. Get the code

In VS Code: **View → Command Palette** → `Git: Clone` → paste the GitHub link for this repo → open it.

## 3. Install the extensions

When the project opens, VS Code asks to install **recommended extensions**. Click **Install All**. You get:

- **Python** + **Pylance** (for type ahead)
- **LEGO Robots BlocklyPy Commander** (to connect to the hub and run code)

Missed the popup? Open Extensions (the 4-squares icon) and type `@recommended`.

## 4. Turn on type ahead

Open a terminal in VS Code (**Terminal → New Terminal**) and run:

Mac:
```bash
python3 -m venv .venv
```
```bash
source .venv/bin/activate
```
```bash
pip install -r requirements.txt
```

Windows:
```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Then: **Command Palette** → `Python: Select Interpreter` → pick the one with **.venv**.

Check it works: open `Setup.py`, type `robot.` and a list of commands should pop up.

## 5. Run code on the robot

1. Turn on the hub (it must have Pybricks firmware).
2. Click the **BlocklyPy** icon in the left sidebar and connect to the hub.
3. Open the file you want (e.g. `Main_run_mission.py`) and press **Run** in BlocklyPy.
