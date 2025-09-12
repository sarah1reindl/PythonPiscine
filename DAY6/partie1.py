import pandas as pd

def read_parquet(filename: str) -> pd.DataFrame:
    DataFrame = pd.read_parquet("flights.parquet")
    return DataFrame.head(10)

print(read_parquet("flights.parquet"))







import pandas as pd

def read_parquet_columns(filename: str, columns: list) -> pd.DataFrame:
    try:
        DataFrame = pd.read_parquet("flights.parquet", columns=columns)
        return DataFrame.head(10)
    except Exception as e:
        print("Error:",e)








import pyarrow.parquet as pq
import pandas as pd

def read_parquet_batch(filename: str, batch_size: int) -> pd.DataFrame:
    try:
        parquet_flights = pq.ParquetFile(filename)

        dfs = []
        for batch in parquet_flights.iter_batches(batch_size=batch_size):
            df_batch = batch.to_pandas()
            dfs.append(df_batch.head(2))
        final_df = pd.concat(dfs).reset_index(drop=True)

        return final_df

    except Exception as e:
        print(f"Error : {e}")
        return pd.DataFrame()
