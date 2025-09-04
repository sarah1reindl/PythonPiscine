def concat_with_space(a: str, b: str) -> str:
    result = a + " " + b
    print(result)
    return result
concat_with_space("Hello", "World!")



def format_with_fstring(username: str, age: int) -> str:
    result = f"Hello {username}, you are {age} years old!"
    return result
print(format_with_fstring("Sadie", 21))