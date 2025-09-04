import sys
import pandas as pd

def create_series() -> pd.Series:
    args = sys.argv[1:]
    numbers = list(map(int, args))
    s = pd.Series(numbers)
    return s

if __name__ == "__main__":
    series = create_series()
    print(series)
