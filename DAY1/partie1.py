from selectors import SelectSelector


def multiply(a: int, b: int) -> int:
    return a * b
result = multiply(3, 5)
print(result)


def compare(a: int, b: int):
    if a > b:
        return f"{a} est plus grand que {b}"
    if a < b:
        return f"{a} est plus petit que {b}"
    if a==b:
        return f"{a} et {b} sont égaux"
result = compare(10,21)
print(result)


def counting(x: int):
    for i in  range(1,12,2):
        print(i, end=",")
    print()
    counting(0)


def ask_user():
    while (mot := input("saisir un mot : ")) != "exit":
        print(f"Vous avez entré : {mot}")
ask_user()


def safe_divide(a: int, b: int) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        print("Impossible de diviser par zéro")
        return None
result = safe_divide(8,3)
print(result)


def display_square(size: int, char: chr):
    for i in range(size):
        print(char, end="")
        return display_square(5,8)



















import sys

def dict_creation() -> dict:
    args = sys.argv[1:]
    it = iter(args)
    my_dict = dict(zip(it, it))
    return my_dict

def dict_display(my_dict: dict):
    for key in my_dict.keys():
        print(key)
    for value in my_dict.values():
        print(value)
    for key, value in my_dict.items():
        print(f"Key: {key} - Value: {value}")
if __name__ == "__main__":
    d = dict_creation()
    dict_display(d)












