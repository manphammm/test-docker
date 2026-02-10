import sys
import pandas as pd

print('argument', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df.head())
df.to_parquet(f'output_{month}.parquet')

print('hello pipeline, month={month}')