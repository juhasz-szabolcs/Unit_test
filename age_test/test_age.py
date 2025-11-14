import unittest
from age import categorize_by_age

class TestCategorizeByAge(unittest.TestCase):
    def test_child_age(self):
        self.assertEqual(categorize_by_age(5), "Child")
        self.assertEqual(categorize_by_age(0), "Child")
        self.assertEqual(categorize_by_age(9), "Child")

    def test_teenager_age(self):
        self.assertEqual(categorize_by_age(10), "Teenager")
        self.assertEqual(categorize_by_age(15), "Teenager")
        self.assertEqual(categorize_by_age(18), "Teenager")

    def test_adult_age(self):
        self.assertEqual(categorize_by_age(19), "Adult")
        self.assertEqual(categorize_by_age(30), "Adult")
        self.assertEqual(categorize_by_age(65), "Adult")

    def test_golden_age(self):
        self.assertEqual(categorize_by_age(66), "Golden Age")
        self.assertEqual(categorize_by_age(90), "Golden Age")
        self.assertEqual(categorize_by_age(125), "Golden Age")

    def test_invalid_age(self):
        self.assertEqual(categorize_by_age(-1), "This is not a valid age: -1!")
        self.assertEqual(categorize_by_age(130), "This is not a valid age: 130!")
        self.assertEqual(categorize_by_age(200), "This is not a valid age: 200!")


# python -m unittest test_age -v