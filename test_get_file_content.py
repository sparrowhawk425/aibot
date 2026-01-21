import unittest
from functions.get_file_content import get_file_content
from config import MAX_CHARS

class TestGetFileContent(unittest.TestCase):

    def test_lorem(self):
        result = get_file_content("calculator", "lorem.txt")
        print(f"Result for 'lorem.txt' test:\nContent length: {len(result)}\nIs truncated: {'truncated' in result}")

    def test_main(self):
        result = get_file_content("calculator", "main.py")
        print(f"Result for 'main.py' test:\n{result}")

    def test_calculator(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(f"Result for 'pkg/calculator.py' test:\n{result}")

    def test_bin_cat(self):
        result = get_file_content("calculator", "/bin/cat")
        print(f"Result for '/bin/cat' test:\n{result}")

    def test_does_not_exist(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(f"Result for 'pkg/does_not_exist.py' test:\n{result}")

if __name__ == "__main__":
    unittest.main()