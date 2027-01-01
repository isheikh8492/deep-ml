def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    initial, money = 100, 100
    total = len(factors)
    print(f"factors: {factors}")

    for f in factors:
        print(f"{money} * {f}: {money * f}")
        money = money * f

    print(f"money / initial: {money / initial}")
    return pow(money / initial, 1/total)
