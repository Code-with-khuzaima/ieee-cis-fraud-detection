# IEEE-CIS dataset

The project uses the training files from the [IEEE-CIS Fraud Detection competition](https://www.kaggle.com/competitions/ieee-fraud-detection).

Place them in the project folder as shown below.

```text
DataSet/
  train_transaction.csv
  train_identity.csv
```

The local project already contains both files. The `DataSet/` folder is excluded from Git. Competition test and submission files are optional for work using only the training data.

From the project root, a small sample can be loaded with pandas.

```python
import pandas as pd

transactions = pd.read_csv("DataSet/train_transaction.csv", nrows=5)
identity = pd.read_csv("DataSet/train_identity.csv", nrows=5)
```