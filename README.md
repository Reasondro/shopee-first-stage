**Assumptions I made**

Case 1
- "Get the insight" is open, so I look at three things: is the data clean, where are the customers from, and when did they subscribe.

Case 2
- The task does not say what to do with the rows. As an example, all three scripts find the top 3 countries.
- "Low memory" means the peak memory of the whole program, measured on Linux.

Case 4
- "Without a high level library" means that I write the dot product, the length and the cosine similarity in plain Python (no NumPy or scikit-learn).
- The task does not say what to store or search for. As an example I use 12 food names, because case 5 is also about food and 12 is few enough to check the results by eye.
- A search shows the top 3 most similar foods.
- The embedding model is not part of the task. I use bge-small-en-v1.5, because it is small, free and runs locally without an API key. It is made for English, so the food names are in English.

**Analysis of each case :**

c1 = customers-100000.csv (100,000 rows), c2 = customers-2000000.csv (2,000,000 rows).

**Case 1: find insight**

insight.py: explores c1 step by step (run it cell by cell in the REPL)

| What I checked | Result |
|---|---|
| Size | 100,000 rows, 12 columns |
| Empty cells | 0 |
| Repeated customer ids | 0 |
| Countries | 243 |
| Top 2 countries | Congo 835, Korea 820 |
| All other countries | 359 to 463 customers each, 408 on average |
| Subscription dates | 2020-01-01 to 2022-05-29 |
| New customers per month | 3,448 on average (lowest 3,106, highest 3,616) |

Summary (so far)
1. Data is clean (no missing and no duplicate row)
2. Customers are spread almost evenly over the countries --> Only Congo and Korea stand out, with about 2x more than the rest.
3. New customers/month stay flat -->  no growth. 
   The dips are in February, because that month is shorter (about 112 new customers per day, against 114 on average).
4. Congo and Korea have double amount of users than the rest (possibly because it combines both north korea & south korea and democratic and republic of congo ????)
5. MOST LIkely this data, is generated hence the low variance of data

**Case 2: reading a large CSV with low memory**

Run from the main folder, for example: `uv run case_2/full.py c1`

full.py: loads the whole file (DataFrame consists of all the rows) into memory (`pl.read_csv`)

| File | Peak memory | Time |
|---|---|---|
| c1 | 119.12 MB | 0.06 s |
| c2 | 1014.60 MB | 0.39 s |

fast.py: makes a LazyDataFrame first THEN reads only the column it needs (`pl.scan_csv`)

| File | Peak memory | Time |
|---|---|---|
| c1 | 95.47 MB | 0.05 s |
| c2 | 428.77 MB | 0.13 s |

efficient.py: reads one row at a time and keeps only the counts (`csv` and `Counter`)

| File | Peak memory | Time |
|---|---|---|
| c1 | 35.67 MB | 0.48 s |
| c2 | 36.55 MB | 9.12 s |

Comparison on (c2)

| Script | Peak memory | Compared to full.py | Time | Compared to full.py | Memory growth from c1 to c2 |
|---|---|---|---|---|---|
| full.py | 1014.60 MB | - | 0.39 s | - | 8.5x |
| fast.py | 428.77 MB | 2.4x less | 0.13 s | 3x faster | 4.5x |
| efficient.py | 36.55 MB | 27.8x less | 9.12 s | 23.4x slower | almost none |

Summary
1. efficient.py uses the least memory. Use around 36 MB (even when the file has 20x more rows).
2. fast.py is the fastest and uses less than half the memory of full.py. (balance between speed & low memory)
3. full.py is the simplest and is fine for the small file, but its memory grows with the file.
4. FINAL ANSWER --> For the task (aim for lowest memory) -> efficient.py. BUT If speed also mattered -> choose fast.py.
