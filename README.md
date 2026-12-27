**Video of the test result:** https://drive.google.com/file/d/1ChJQ_MvVA2c4eZjnUQkcyCmT1_IqwA-c/view?usp=sharing

Shopee Asessment by Alessandro JH

**Assumptions I made**

Case 1
- "Get the insight" is open, so I look at three things: is the data clean, where are the customers from, and when did they subscribe.

Case 2
- The task does not say what to do with the rows. As an example, all three scripts find the top 3 countries.
- "Low memory" means the peak memory of the whole program, measured on Linux.

Case 3
- I read "splitting" as reading the file in pieces instead of all at once (not dumping the whole file into memory)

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

**Case 3: small vs large files**

(uses the numbers from case 2)

| | Small file (c1) | Large file (c2) |
|---|---|---|
| Read everything at once (full.py) | 119.12 MB --> fine | 1014.60 MB --> grows with the file |
| Read in pieces (efficient.py) | 35.67 MB | 36.55 MB --> stays the same |
| Do I need to split? | No | Yes, if memory matters |

Summary
1. 1. Small file --> no need to split. It fits in memory, so I just read all of it at once.
2. Large file --> split it. Read per row (take 1 row instead loading all the rows into the memory), process it, then go to the next row. Memory stays low because I only keep the counts (243 countries), not the 2,000,000 rows..
3. The price is time: 9.12 s vs 0.39 s on c2. So for a small file --> splitting  makes it slower (0.48 s vs 0.06 s).
4. Splitting also makes some questions harder. Counting is easy, just add up the count of each piece. BUT counting unique values (ex: how many different companies) is not, because the same company can be in 2 different pieces, so it gets counted twice.

**Case 4: vector DB and cosine similarity**

 Run from the main folder.

1. Start the database 
```
docker compose -f case_4/compose.yaml up -d --wait
```
2. Search
```
uv run case_4/search.py "something cold to drink"
```
What to see: 2 lines with the same foods and the same scores --> "mine" is my own cosine similarity (cosine.py), "database" is the one from pgvector.
```
mine:     [('Iced coffee with milk', 0.7502), ('Vanilla ice cream', 0.6921), ('Orange juice', 0.6542)]
database: [('Iced coffee with milk', 0.7502), ('Vanilla ice cream', 0.6921), ('Orange juice', 0.6542)]
```
3. Stop it 
```
docker compose -f case_4/compose.yaml down
```

**Case 5: food receipt app**
(I use OpenRouter for the LLM provider with my own personal API Key)
Needs: Docker and an OpenRouter API key.

1. Make the file `case_5/backend/.env` 
```
OPENROUTER_API_KEY=your-key
```
2. Start the app
```
cd case_5
docker compose up --build
```
3. Open http://localhost:5173

How to use
1. Choose a photo of a food receipt --> click "Read receipt"
2. Check if it is right --> click "Save receipt"
3. Ask a question, for example (from the instructions of the PDF)
   - What food did I buy yesterday
   - Give me total expenses for food on 20 June
   - Where did I buy hamburger from last 7 day

The database is empty at the start, so save a receipt first.
No receipt? Make one (it saves sample.png in case_5/backend)
```
cd case_5/backend
uv run sample.py
uv run sample.py 2026-06-20
```
The first one is a receipt from yesterday, the second one is from 20 June (it overwrites sample.png, so upload the first one before you make the second one).

Run the tests (what to see: 3 passed)
```
cd case_5/backend
uv run pytest
```

CI/CD: `.github/workflows/receipts.yml` --> on every push to main it runs the tests, then builds the 2 images (backend and frontend) and pushes them to GitHub.
