def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    return sum([(a-f) ** 2 for a, f in zip(actual, forecast)]) / len(actual)
