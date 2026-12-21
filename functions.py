
def calculate_mean(values):
    """Return the average body mass."""
    return sum(values) / len(values)


def calculate_gap(mean1, mean2):
    """Return the difference between two averages."""
    difference = mean1 - mean2
    return difference
