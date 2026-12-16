def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    a_dot_d = sum(a*d for a,d in zip(arrow, direction)) 
    norm_d = sum(d**2 for d in direction)**(1/2)
    return a_dot_d / norm_d
