import pandas as pd
def create_series() -> pd.Series:
    return pd.Series([1, 2, 3])

series = create_series()
print(series)






def series_operations(series: pd.Series) -> (int, float, float) :
    total = series.sum()
    mean = series.mean()
    std = series.std()
    return (total, mean, std)
t = create_series()
print(series_operations(t))






import pandas as pd

def create_dataframe(products: list[str], quantities: list[int], prices: list[float]) -> pd.DataFrame:
    data = {}
    data["product"] = products
    data["quantity"] = quantities
    data["price"] = prices
    DataFrame = pd.DataFrame(data)
    return DataFrame







def dataframe_accession(data: pd.DataFrame) -> tuple:
    products = list(data["product"])
    price = data.loc[1].to_dict()
    quantity = data.loc[2, "quantity"]

    return (products, price, quantity)

products = ['Smartphone', 'Headphones', 'Printer', 'Keyboard']
quantities = [7, 4, 8, 5]
prices = [4911.924342502764, 753.3786756443856, 4701.49172549989, 5099.099081811153]
df = create_dataframe(products, quantities, prices)
res = dataframe_accession(df)
for elem in res:
    print(elem)
