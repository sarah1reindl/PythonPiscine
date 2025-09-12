import pandas as pd

def create_multi_index_df(df: pd.DataFrame) -> pd.DataFrame:
    try:
        multi_index_df = df.set_index(["year", "region"]).sort_index()
        return multi_index_df
    except Exception as e:
        print("Error :", e)
        return pd.DataFrame()

df = pd.read_csv("sales.csv")
multi_index_df = create_multi_index_df(df)
print(multi_index_df.head())







import pandas as pd

def retrieve_multi_index_data(df: pd.DataFrame, year: int, region: str) -> pd.DataFrame:
    try:
        result = df.loc[(year, region)]
        return result
    except Exception as e:
        print("Error :", e)
        return pd.DataFrame()
df = pd.read_csv("sales.csv")
multi_index_df = df.set_index(["year", "region"]).sort_index()
print(retrieve_multi_index_data(multi_index_df, 2018, "North"))








import pandas as pd

def multi_index_aggregate(df: pd.DataFrame) -> pd.DataFrame:
    try:
        result = df.groupby(["year", "region"]).agg({
            "quantity": "sum",
            "total_price": "sum"
        }).round(2)
        return result
    except Exception as e:
        print("Error :", e)
        return pd.DataFrame()
df = pd.read_csv("sales.csv")
print(multi_index_aggregate(df))








import pandas as pd

def columns_multi_index(df: pd.DataFrame) -> pd.DataFrame:
    try:
        agg = df.groupby(["year", "region", "category"]).agg({
            "quantity": "sum",
            "total_price": "sum"
        }).round(2)
        micdf = agg.unstack(level="category")
        return micdf
    except Exception as e:
        print("Error :", e)
        return pd.DataFrame()
df = pd.read_csv("sales.csv", keep_default_na=False, na_values='')
micdf = columns_multi_index(df)
print(micdf)








import pandas as pd

def swap_columns_multi_index(df: pd.DataFrame) -> pd.DataFrame:
    try:
        swapped = df.swaplevel(axis=1)
        swapped = swapped.sort_index(axis=1, level=0)
        return swapped
    except Exception as e:
        print("Error :", e)
        return pd.DataFrame()

df = pd.read_csv("sales.csv", keep_default_na=False, na_values='')
micdf = columns_multi_index(df)
swapdf = swap_columns_multi_index(micdf)
print(swapdf)








def retrieve_multi_index_column(df: pd.DataFrame, category: str) -> pd.DataFrame:
    try:
        return df.xs(category, axis=1, level=0)
    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()


def retrieve_multi_index_basic(df: pd.DataFrame, category: str, year: int) -> pd.DataFrame:
    try:
        subset = df.loc[year]
        return subset.xs(category, axis=1, level=0)
    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()

def retrieve_multi_index_advanced(df: pd.DataFrame, region: str, sub_column: str) -> pd.DataFrame:
    try:
        subset = df.xs(region, level="region")
        return subset.xs(sub_column, axis=1, level=1)
    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()

import pandas as pd

df = pd.read_csv("sales.csv", keep_default_na=False, na_values="")
print(retrieve_multi_index_column(micdf, ""))
print(retrieve_multi_index_basic(micdf, "Classic Cars", 2018))
print(retrieve_multi_index_advanced(micdf, "APAC", "total_price"))










import pandas as pd

def create_pivot_table_basic(df: pd.DataFrame) -> pd.DataFrame:
    try:
        pivot = pd.pivot_table(
            df,
            index=["year", "region"],
            columns="category",
            values=["quantity", "total_price"],
            aggfunc="sum"
        )
        return pivot.round(2)
    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()

def create_pivot_table_advanced(df: pd.DataFrame) -> pd.DataFrame:
    try:
        pivot = pd.pivot_table(
            df,
            index=["year", "region"],
            columns="category",
            values=["quantity", "total_price"],
            aggfunc=["sum", "mean"]
        )
        return pivot.round(2)
    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()

df = pd.read_csv("sales.csv", keep_default_na=False, na_values="")

basic = create_pivot_table_basic(df)
print(basic)
advanced = create_pivot_table_advanced(df)
print(advanced)


















