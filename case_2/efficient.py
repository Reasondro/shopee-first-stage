import sys
import time
from collections import Counter


from helpers import peak_memory_mb, rows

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

countries: Counter[str] = Counter()
years: Counter[str] = Counter(
)

# %%
# ? example case of "processing" the dataset
start = time.perf_counter() # ? start the stopwatch
for row in rows(path):
    countries[row['Country']] +=1
    years[row['Subscription Date'][:4]] +=1 # ? takes the 4 first chars, (from say 2021-09-08)

print(f'Top 3 countries in {path} {countries.most_common(3)}')
print(f'Amount of Subscription per year for {path}: {sorted(years.items())}')
print(f'Peak memory going through {path} {peak_memory_mb():.2f} MB')
print(f'Time: {time.perf_counter() - start:.2f} seconds')


# ? results from terminal (C1)
# ^_^ ☛ uv run case_2/efficient.py c1
# Top 3 countries in data/customers-100000.csv [('Congo', 835), ('Korea', 820), ('Saudi Arabia', 463)]
# Amount of Subscription per year for data/customers-100000.csv: [('2020', 41898), ('2021', 41211), ('2022', 16891)]
# ! Peak memory going through data/customers-100000.csv 35.67 MB (about 3.34X SMALLER) than runing it all full (see full.py)
# * Time: 0.48 seconds

# ? results from terminal (C2)
# *_* ☛ uv run case_2/efficient.py c2
# Top 3 countries in data/customers-2000000.csv [('Korea', 16240), ('Congo', 16208), ('Jordan', 8428)]
# Amount of Subscription per year for data/customers-2000000.csv: [('2020', 831045), ('2021', 830392), ('2022', 338563)]
# ! Peak memory going through data/customers-2000000.csv 36.55 MB (Roughly 27.76X SMALLER ) than running it all full (see full.py)
# * Time: 9.12 seconds
