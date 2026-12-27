# %%
# ? EXPERIMENT if we focused on speed rather than memory
import sys
import time

import polars as pl
from polars.lazyframe import LazyFrame
from helpers import peak_memory_mb

# %%
C1 : str= 'customers-100000'
C2 : str = 'customers-2000000'
customers_type : str

# %%
if sys.argv[1] == 'C1' or sys.argv[1] == 'c1':
    customers_type = C1# %
elif sys.argv[1] == 'C2' or sys.argv[1] == 'c2':
   customers_type= C2
else:
   raise ValueError("No File Found")

# %%
path: str = f'data/{customers_type}.csv'

start:float = time.perf_counter() # ? start the stopwatch

# ! USE scan_csv rather than read_csv
customers_df_lazy: LazyFrame = pl.scan_csv(path).group_by('Country').len().sort('len', descending=True).head(3)
print(customers_df_lazy.collect(engine='streaming').rows())
print(f'Peak memory going through {path} {peak_memory_mb():.2f} MB')
print(f'Time: {time.perf_counter() - start:.2f} seconds')

# ? results from terminal (C1)
# *_* ☛ uv run case_2/fast.py c1
# [('Congo', 835), ('Korea', 820), ('Saudi Arabia', 463)]
# ! Peak memory going through data/customers-100000.csv 95.47 MB (about 1.25X SMALLER than running it all full, see full.py)
# * Time: 0.05 seconds

# ? results from terminal (C2)
# *_* ☛ uv run case_2/fast.py c2
# [('Korea', 16240), ('Congo', 16208), ('Jordan', 8428)]
# ! Peak memory going through data/customers-2000000.csv 428.77 MB (about 2.37X SMALLER than running it all full, see full.py)
# * Time: 0.13 seconds (3X FASTER than full.py)
