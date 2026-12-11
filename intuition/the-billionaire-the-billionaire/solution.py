import statistics
def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    return statistics.median(salaries)
