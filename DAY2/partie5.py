import pandas as pd


def pandas_excel_read(file: str, sheet: str) -> pd.DataFrame :
  return pd.read_excel(file, sheet_name=sheet)








def pandas_excel_write(data: pd.DataFrame, filename: str):
        data.to_excel(filename, sheet_name="orders", index=False)
DataFrame = pd.read_csv("orders_semicolon2.csv", sep=";")
pandas_excel_write(DataFrame, "orders.xlsx")







def  pandas_excel_selective_read(filename: str) -> pd.DataFrame :
    return pd.read_excel(filename, sheet_name="orders")