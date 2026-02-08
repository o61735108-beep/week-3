import pandas as pd
import time

chunks = pd.read_csv("day13_large_users.csv", chunksize=10)
starts = time.perf_counter()
total_rows, sum_income = 0, 0.0
for chunk in chunks:
    sum_income += chunk["income"].sum()
    mean_income = sum_income / total_rows
    na = chunk.dropna(subset=["income"])
    total_rows += len(na)
    print(na)

timmm = time.perf_counter() - starts
print(f"Total rows: {total_rows}")
print(f"Total sum income: {sum_income}")
print(f"time to run: {timmm}")
