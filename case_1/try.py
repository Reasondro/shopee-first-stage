# ? see the raw files first
# ? using REPL (reason why there's the # %% above some code -> code block for repl)
# %%
import polars as pl
from polars.dataframe.frame import DataFrame
import matplotlib.pyplot as plt



# %%
customers_1_df: DataFrame =  pl.read_csv('../data/customers-100000.csv') # ! !!RUN FROM ROOT (if not using REPL)

# %%
print('customers_1_df snippet:\n')
print(customers_1_df.row(0, named=True))
print(customers_1_df.head())

# %%
print('\ncustomers_1_df describe:')
print(customers_1_df.describe())

# %%
# ? test for any nulls/repeated data
print(f'Empty Cells: {customers_1_df.null_count().sum_horizontal().item()}') #  * turns out theres no empty cell
print(f'Repeated Ids: {customers_1_df['Customer Id'].is_duplicated().sum()}') # * no repeated id
# Empty Cells: 0
# Repeated Ids: 0

# %%
print('\nUnique Values per column:')
for column in customers_1_df.columns:
    print(column,customers_1_df[column].n_unique()) # ? unique values / column
# ? TOTAL 12 COLUMNS
# Unique Values per column:
# Index 100000
# Customer Id 100000
# First Name 690
# Last Name 1000
# Company 71994
# City 49154
# Country 243
# Phone 1 100000
# Phone 2 100000
# Email 99995
# Subscription Date 880
# Website 50471

# %%
# print('\nMost Common Values per column')
# for column in customers_1_df.columns:
#     print(column,customers_1_df[column].value_counts(sort=True).head()) # ? which came up most oftne

# %%
countries: DataFrame = customers_1_df['Country'].value_counts(sort=True)
top_countries: DataFrame = countries.head(10)
print(top_countries.head(4))
# ┌──────────────────┬───────┐
# │ Country          ┆ count │
# │ ---              ┆ ---   │
# │ str              ┆ u32   │
# ╞══════════════════╪═══════╡
# │ Congo            ┆ 835   │
# │ Korea            ┆ 820   │
# │ Saudi Arabia     ┆ 463   │
# │ Pitcairn Islands ┆ 456   │
# └──────────────────┴───────┘

# %%
plt.barh(top_countries['Country'], top_countries['count'])
plt.gca().invert_yaxis()
plt.title('Customers per coutnry, top 10')
plt.show()
# ? cnogo and korea is the countires with the most users (doubled than the rest of the top 10)
# ? funnily enough, the other reaminig countries has almost the same amount of
# %%
plt.hist(countries['count'], bins = 50)
plt.title('How many customers does a country have')
plt.xlabel('Customers')
plt.ylabel('Countries')
plt.show()

print(countries.filter(pl.col('Country').str.contains('Congo|Korea')))
