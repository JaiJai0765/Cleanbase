"""Quick demo of Dataset. Run with: python demo_foundation.py"""

import pandas as pd

from cleanbase import Dataset

df = pd.DataFrame({
    "name": ["Ana", "Ben", "Ben", None],
    "age": [20, 21, 21, 22],
})

ds = Dataset(df)
print(ds)               # Dataset(rows=4, columns=2)
print(len(ds))          # 4
print(ds.inspect())
