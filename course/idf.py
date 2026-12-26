import math

idf_cases = [
    (10, 1),
    (10, 5),
    (10, 10),
    (100, 1),
    (100, 10),
    (100, 50),
    (100, 99),
    (100, 100),
    (20, 0),
    (20, 20),
    (50, 2),
    (50, 25),
    (50, 49),
    (1000, 5),
    (1000, 500),
    (1000, 1000),
    (5, 1),
    (5, 3),
    (5, 5),
    (500, 250),
]


def idf(N: int, DF: int) -> int:
    return math.log(1 + ((N - DF + 0.5) / (DF + 0.5)))






def main():
    for n, df in idf_cases:
        print(idf(n, df))



if __name__ == "__main__":
    main()







