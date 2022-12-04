import unittest
import totalmarks

class TestTotalMarks(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        module_marks = {"Test 1": 80, "Test 2": 70, "Test 3": 60}
        cls.total_marks = totalmarks.get_total_marks(module_marks)
        print("Starting all the tests.")

    def test_total_marks(self):
        self.assertEqual(self.total_marks, 210)

if __name__ == '__main__':
    unittest.main()