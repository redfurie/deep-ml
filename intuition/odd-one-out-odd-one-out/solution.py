import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    median = np.median(readings)
    mad = np.median([abs(r - median) for r in readings])
    return abs(value - median)/mad
