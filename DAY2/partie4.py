import pandas as pd

def  pandas_csv_read(file: str) -> pd.DataFrame:
    DataFrame = pd.read_csv(file)
    return DataFrame






def  pandas_csv_write(file: str, headers: list, data: list[tuple]):
    DataFrame = pd.DataFrame(data, columns=headers)
    DataFrame.to_csv(file, header=headers, index=False)






    