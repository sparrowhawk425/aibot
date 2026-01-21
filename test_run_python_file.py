import unittest
from functions.run_python_file import run_python_file

class TestRunPythonFile(unittest.TestCase):
    def test_main(self):
        result = run_python_file("calculator", "main.py")
        print(f"Result for 'main.py' no args test:\n{result}")

    def test_main_args(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(f"Result for 'main.py' with args test:\n{result}")

    def test_tests(self):
        result = run_python_file("calculator", "tests.py")
        print(f"Result for 'tests.py' test:\n{result}")

    def test_parent_main(self):
        result = run_python_file("calculator", "../main.py")
        print(f"Result for '../main.py' test:\n{result}")

    def test_nonexistent(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(f"Result for 'nonexistent.py' test:\n{result}")

    def test_not_python(self):
        result = run_python_file("calculator", "lorem.txt")
        print(f"Result for 'lorem.txt' test:\n{result}")

if __name__ == "__main__":
    unittest.main()