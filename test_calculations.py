import unittest
from calculations import descriptive_statistics, probability, permutations, combinations


class CalculatorTests(unittest.TestCase):
    def test_descriptive_statistics(self):
        result = descriptive_statistics([10, 20, 20, 30, 40])
        self.assertEqual(result["mean"], 24)
        self.assertEqual(result["median"], 20)
        self.assertEqual(result["modes"], [20])
        self.assertEqual(result["range"], 30)

    def test_single_value(self):
        self.assertEqual(descriptive_statistics([7])["mean"], 7)

    def test_probability(self):
        self.assertAlmostEqual(probability(1, 4), 0.25)

    def test_invalid_probability(self):
        with self.assertRaises(ValueError):
            probability(5, 4)

    def test_permutation_combination(self):
        self.assertEqual(permutations(5, 2), 20)
        self.assertEqual(combinations(5, 2), 10)

    def test_invalid_r(self):
        with self.assertRaises(ValueError):
            combinations(3, 4)


if __name__ == "__main__":
    unittest.main()
