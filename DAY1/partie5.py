import sys
def list_discovery() -> list:
    args = sys.argv[1:7]
    numbers = list(map(int, args[:5]))
    numbers.sort(reverse=True)
    numbers.pop()
    print(f"Numbers has {len(numbers)} elements and the sum of them all is {sum(numbers)}.")
    numbers.append(args[5])
    return numbers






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








    def tuple_discovery(a, b, c, d) -> tuple:
        return (d, c, b, a)

    def tuple_display(tpl: tuple):
        for element in tpl:
            print(element)

    if __name__ == "__main__":
        t = tuple_discovery(1, 2, 3, 4)
        tuple_display(t)
        try:
            t[0] = 99
        except TypeError as e:
            print("Erreur :", e)

