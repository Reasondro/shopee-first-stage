# %%
import sys
import time
import polars as pl
from polars.dataframe import DataFrame
from helpers import peak_memory_mb

# %%
C1 : str= 'customers-100000'
C2 : str = 'customers-2000000'
customers_type : str

# %%
if sys.argv[1] == 'C1' or sys.argv[1] == 'c1':
    customers_type = C1# %%
elif sys.argv[1] == 'C2' or sys.argv[1] == 'c2':
   customers_type= C2
else:
   raise ValueError("No File Found")

# %%
path: str = f'data/{customers_type}.csv'

# %%
start:float = time.perf_counter() # ? start the stopwatch
customers_df: DataFrame  = pl.read_csv(path) # ! ALL data goes into memory

print(f'{path} have {customers_df.shape[0]} rows and {customers_df.shape[1]} columns') # ? see how many actually does a dataset c ontains
print(customers_df['Country'].value_counts(sort=True).head(3).rows())
print(f"Peak Memory {peak_memory_mb():.2f} MB")
print(f'Time: {time.perf_counter() - start:.2f} seconds')

# ? results from terminal (C1)
# *_* ☛ uv run case_2/full.py c1
# * data/customers-100000.csv have 100000 rows and 12 columns
# [('Congo', 835), ('Korea', 820), ('Saudi Arabia', 463)]
# ! 119.12 MB PEAK memory usage from loading c1 instantly
# * Time: 0.06 seconds

# ? results from terminal (C2)
# *_* ☛ uv run case_2/full.py c2
# * data/customers-2000000.csv have 2000000 rows and 12 columns (20X bigger than c1)
# [('Korea', 16240), ('Congo', 16208), ('Jordan', 8428)]
# ! 1014.60 MB PEAK memory usage from loading c2 instantly (8.5x more memory usage than c1)
# * Time: 0.39 seconds
