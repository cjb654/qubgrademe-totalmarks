import unittest
import totalmarks

class TestMaxMin(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        module_marks = {"Test 1": 80, "Test 2": 70, "Test 3": 60}
        cls.max_module, cls.max_mark, cls.min_module, cls.min_mark = totalmarks.get_total_marks(module_marks)
        print("Starting all the tests.")

    def test_total_marks(self):
        self.assertEqual(self.max_module, 210)

if __name__ == '__main__':
    unittest.main()