"""Verify the project interpreter and ML dependencies."""
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
expected = (root / ".venv" / "Scripts" / "python.exe").resolve()
print(f"Python: {sys.executable}")
print(f"Version: {sys.version.split()[0]}")
if Path(sys.executable).resolve() != expected:
    raise SystemExit(f"Expected the project interpreter at {expected}")

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn
from sklearn.model_selection import train_test_split
import scipy
import plotly
import missingno
import xgboost
import lightgbm
import catboost
import imblearn
import optuna
import shap
import joblib
import jupyter
import notebook
import ipykernel
import tqdm

for module in (pd, np, matplotlib, sns, sklearn, scipy, plotly, missingno,
               xgboost, lightgbm, catboost, imblearn, optuna, shap, joblib,
               jupyter, notebook, ipykernel, tqdm):
    print(f"{module.__name__}: {getattr(module, '__version__', 'installed')} ({module.__file__})")

train_test_split(np.arange(10), test_size=0.2, random_state=42)
fig, ax = plt.subplots()
sns.lineplot(x=[0, 1], y=[0, 1], ax=ax)
plt.close(fig)
print("Project imports and a small plotting and split test passed.")