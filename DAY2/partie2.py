import csv


def native_csv_read(file: str) -> list[tuple]:
    result = []
    with open(file, "r") as file:
        next(file)
        for index, line in enumerate(file):
             parts = line.strip().split(";")
             row = (index, *parts)
             result.append(row)

    return result
if __name__ == "__main__":
    input_file = "orders_semicolon2.csv"
    text = native_csv_read(input_file)
print(text)







def  native_csv_write(file: str, headers: list, data: list[tuple]):
    with open(file, "w") as file:
        file.write(",".join(headers))
        for row in data:
            values = row[1:]
            file.write(",".join(values) + "\n")

if __name__ == "__main__":
            headers = ["name", "price", "quantity"]
            data = [
                (0, "iphones", "1200", "10"),
                (1, "chargers", "45", "55"),
                (2, "watches", "2500", "2"),
            ]
            native_csv_write("electronics.csv", headers, data)
            print("Created")



