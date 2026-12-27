# ? see the raw files first
# ? using REPL (reason why there's the # %% above some code -> code block for repl)
# %%
import polars as pl
from polars.dataframe.frame import DataFrame


# %%
customers_1_df: DataFrame =  pl.read_csv("../data/customers-100000.csv")

# %%
print("customers_1_df snippet:\n")
print(customers_1_df.head())

# %%
print("\ncustomers_1_df describe:")
print(customers_1_df.describe())
# %%
print("\nUnique Values per column:")
for column in customers_1_df.columns:
    print(column,customers_1_df[column].n_unique()) # ? unique values / column

# %%
print("\nMost Common Values per column")
for column in customers_1_df.columns:
    print(column,customers_1_df[column].value_counts(sort=True).head()) # ? which came up most oftne

# %%
