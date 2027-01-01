def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    return (len(speeds) * 60) / sum([60 / s for s in speeds]) 


