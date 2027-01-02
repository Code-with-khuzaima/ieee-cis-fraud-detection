# Python and VS Code environment

The project uses 64-bit Python 3.14.5 on Windows and a local `.venv`. The pinned `requirements.txt` records the installed package versions. `requirements.in` lists the project dependencies by name.

## Set up or recreate the environment

Open PowerShell in the project folder. If `.venv` does not already exist, create it with Python 3.14:

```powershell
py -3.14 -m venv .venv
```

Install and verify using the environment's interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe scripts\check_environment.py
```

The commands work without activation. To activate for an interactive PowerShell session, run:

```powershell
.\.venv\Scripts\Activate.ps1
```

## VS Code

Open the project folder itself in VS Code. Install the recommended Python, Pylance and Jupyter extensions if prompted. The workspace settings point new interpreter discovery to `.venv` and enable terminal activation.

VS Code can retain a previously selected interpreter. If the status bar shows another interpreter, run **Python: Select Interpreter** from the Command Palette and choose `.venv\Scripts\python.exe`. Close old terminals and create a new one after changing the selection.

For notebooks, use the kernel picker at the top right and select **Python (IEEE-CIS .venv)** or the project’s `.venv` under Python Environments. Notebook kernels can retain a separate selection. If the named kernel is missing on another computer, register it using:

```powershell
.\.venv\Scripts\python.exe -m ipykernel install --user --name ieee-cis-fraud-venv --display-name "Python (IEEE-CIS .venv)"
```

Run `import sys; print(sys.executable)` in a notebook cell to confirm the executable. It should end in this project’s `.venv\Scripts\python.exe`.

## Diagnosis

The original workspace had no `.vscode/settings.json`. User settings pointed at `C:\Python314\python.exe`. The Python and Pylance logs also showed a workspace selection changing between the project environment, the global interpreter and Miniconda. The Jupyter log showed the notebook starting `E:\miniconda3\python.exe` and raising `ModuleNotFoundError` for pandas. The notebook’s original kernel display name was `base`.

The project environment itself used Python 3.14.5 with system site packages disabled. Its pandas and NumPy imports worked. Several other requested libraries were absent. The workspace now specifies the local interpreter, disables the Python Environments preview setting for this workspace, and includes a named notebook kernel. The interpreter was selected again through the Python extension. Pylance resolved the imports in scripts/check_environment.py to the project site-packages directory with no diagnostics.

The registered notebook kernel was started and the requested imports were executed successfully. VS Code can retain a separate kernel selection for an already-open notebook. If it still shows base, select Python (IEEE-CIS .venv) in the kernel picker. Preserve any unsaved notebook changes before reopening the file.

## Updating the dependency snapshot

Edit `requirements.in` when the project needs new dependencies, install them into `.venv`, and run the checks above. To refresh the Windows environment snapshot in PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip freeze | Set-Content -Encoding utf8 requirements.txt
```

The snapshot is specific to the Python and Windows versions used to create it. Other platforms may need their own resolved dependency files.