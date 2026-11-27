
import unittest
from logic import calculate_grade


class TestCalculateGrade(unittest.TestCase):

    def test_grade_a_plus(self):
        self.assertEqual(calculate_grade(95), "A+")

    def test_grade_a(self):
        self.assertEqual(calculate_grade(85), "A")

    def test_grade_b(self):
        self.assertEqual(calculate_grade(75), "B")

    def test_grade_c(self):
        self.assertEqual(calculate_grade(65), "C")

    def test_grade_d(self):
        self.assertEqual(calculate_grade(45), "D")

    def test_grade_fail(self):
        self.assertEqual(calculate_grade(0), "Fail")

    def test_grade_boundary_90(self):
        self.assertEqual(calculate_grade(90), "A+")

    def test_grade_boundary_40(self):
        self.assertEqual(calculate_grade(40), "D")


if __name__ == "__main__":
    unittest.main()
