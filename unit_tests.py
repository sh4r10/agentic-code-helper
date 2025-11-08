import unittest

from functions.get_files_info import get_files_info

class FunctionTests(unittest.TestCase):
    def test_calculator_directory(self):
        expected_files=["main.py", "tests.py", "pkg"]
        result = get_files_info("calculator", ".")

        for file in expected_files:
            self.assertIn(file, result)

        res_lines = result.split("\n")

        for line in res_lines:
            self.assertRegex(line, r'^[\w\.]+: file_size=\d+ bytes, is_dir=(True|False)$')

    def test_calculator_nested_directory(self):
        expected_files=["calculator.py", "render.py"]
        result = get_files_info("calculator", "pkg")

        for file in expected_files:
            self.assertIn(file, result)

        res_lines = result.split("\n")

        for line in res_lines:
            self.assertRegex(line, r'^[\w\.]+: file_size=\d+ bytes, is_dir=(True|False)$')


    def test_traversal_attack(self):
        expected = 'Error: Cannot list "/bin" as it is outside the permitted working directory'
        res = get_files_info("calculator", "/bin")
        self.assertEqual(expected, res)


    def test_relative_traversal(self):
        expected = 'Error: Cannot list "../" as it is outside the permitted working directory'
        res = get_files_info("calculator", "../")
        self.assertEqual(expected, res)

if __name__ == "__main__":
    unittest.main()
