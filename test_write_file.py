import unittest
from functions.write_file import write_file

class TestWriteFile(unittest.TestCase):
    def test_lorem(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(f"Result for 'lorem.txt' test:\n{result}")

    def test_more_lorem(self):
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(f"Result for 'pkg/morelorem.txt' test:\n{result}")

    def test_temp(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(f"Result for '/tmp/temp.txt' test:\n{result}")

if __name__ == "__main__":
    unittest.main()