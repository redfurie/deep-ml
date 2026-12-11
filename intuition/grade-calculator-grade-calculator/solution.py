def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    weighted_sum = sum(score * weight for score, weight in zip(scores, weights))
    return  weighted_sum / sum(weights)
