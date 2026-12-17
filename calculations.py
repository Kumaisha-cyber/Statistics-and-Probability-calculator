"""Core calculations for the Statistics and Probability Calculator."""
from collections import Counter
import math
import statistics


def descriptive_statistics(values):
    if not values:
        raise ValueError("Enter at least one number.")
    data = [float(value) for value in values]
    counts = Counter(data)
    highest = max(counts.values())
    modes = sorted(value for value, count in counts.items() if count == highest) if highest > 1 else []
    result = {
        "count": len(data), "mean": statistics.mean(data),
        "median": statistics.median(data), "modes": modes,
        "minimum": min(data), "maximum": max(data),
        "range": max(data) - min(data),
        "frequency": sorted(counts.items()),
    }
    if len(data) >= 2:
        result.update({
            "population_variance": statistics.pvariance(data),
            "population_stddev": statistics.pstdev(data),
            "sample_variance": statistics.variance(data),
            "sample_stddev": statistics.stdev(data),
        })
    return result


def probability(favourable, total):
    if total <= 0 or favourable < 0 or favourable > total:
        raise ValueError("Use 0 ≤ favourable outcomes ≤ total outcomes, with total greater than 0.")
    return favourable / total


def permutations(n, r):
    if n < 0 or r < 0 or r > n:
        raise ValueError("Require 0 ≤ r ≤ n.")
    return math.perm(n, r)


def combinations(n, r):
    if n < 0 or r < 0 or r > n:
        raise ValueError("Require 0 ≤ r ≤ n.")
    return math.comb(n, r)
