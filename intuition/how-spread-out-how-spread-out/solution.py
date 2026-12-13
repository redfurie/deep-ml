from math import sqrt
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mean = sum(values)/len(values)
    sq_diff = sum((x - mean)**2 for x in values)
    return sqrt(sq_diff/len(values))
