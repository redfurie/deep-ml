import math
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    mean = sum(class_scores)/len(class_scores)
    var = sum((x - mean)**2 for x in class_scores)/len(class_scores)
    std = math.sqrt(var)
    z = (score - mean)/std
    return z