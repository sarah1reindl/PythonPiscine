import pandas as pd

def pandas_json_read(file: str) -> pd.DataFrame:
    return pd.read_json(file)






def  pandas_json_write(file: str, data: pd.DataFrame) :
    data.to_json(file, orient="records", indent=4)
    return
products = ["Smartphone", "Headphones"]
quantities = [7, 4]
prices = [4911.92, 753.37]
DataFrame = pd.DataFrame({
    "product": products,
    "quantity": quantities,
    "total_price": prices
})
pandas_json_write("orders.json", DataFrame)






