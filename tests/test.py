import unittest
from main import bubble_sort

class BubbleSortTests(unittest.TestCase):

    def test_partial_sort(self):
        a = [4, 1, 3, 2]
        bubble_sort(a, 2)
        self.assertEqual(a, [1, 3, 4, 2])

    def test_duplicates(self):
        a = [3, 1, 3, 1, 2]
        swaps, comparisons, passes = bubble_sort(a, 10)
        self.assertEqual(swaps, 5)

    def test_pass_comparisons(self):
        a = [5, 4, 3, 2, 1]
        swaps, comparisons, passes = bubble_sort(a, 6)
        self.assertEqual(passes, [4, 2])
        self.assertEqual(comparisons, 6)

if __name__ == "__main__":
    unittest.main()
    