stocks = {
    "AAPL": 612.78,
    "IBM": 205.55,
    "HPQ": 37.2,
    "TSLA": 850.0,
    "KO": 61.3,
    "F": 9.8
}

tech_stocks = {
    "AAPL": stocks["AAPL"],
    "IBM": stocks["IBM"],
    "HPQ": stocks["HPQ"]
}

for k, v in tech_stocks.items():
    print(k, v)

