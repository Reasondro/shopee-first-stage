# ? see the raw files first
# %%
import polars as pl
from polars.dataframe.frame import DataFrame


# %%
customers_1_df: DataFrame =  pl.read_csv("../data/customers-100000.csv")

# %%
print(customers_1_df.head())

# %%
print(customers_1_df.describe())
# %%
for column in customers_1_df.columns:
    print(column,customers_1_df[column].n_unique())

# %%
for column in customers_1_df.columns:
    print(column,customers_1_df[column].value_counts(sort=True).head())

# %%
