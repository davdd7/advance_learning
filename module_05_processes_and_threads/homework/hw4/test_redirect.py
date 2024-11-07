import os
import sys
import unittest
from redirect import Redirect


class TestRedirect(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.path_to_stdout = 'test_stdout.txt'
        cls.path_to_stderr = 'test_stderr.txt'

    def test_flow_change(self):
        with open(self.path_to_stdout, 'w') as test_stdout:
            with open(self.path_to_stderr, 'w') as test_stderr:

                with Redirect(stdout=test_stdout, stderr=test_stderr):
                    print('Hello world!')
                    raise ValueError('Test is Done!')


        cases = [
            (self.path_to_stdout, 'Hello world!'),
            (self.path_to_stderr, 'ValueError: Test is Done!')
        ]

        for file, res in cases:
            with self.subTest():
                with open(file, 'r') as f:
                    data = f.read()
                    self.assertIn(res, data)

        os.remove(self.path_to_stdout)
        os.remove(self.path_to_stderr)

    def test_only_out(self):
        with open(self.path_to_stdout, 'w') as test_stdout:
            with Redirect(stdout=test_stdout):
                with Redirect(stdout=test_stdout):
                    print('Hello world!')

        with open(self.path_to_stdout, 'r') as file:
            data = file.read()
            self.assertIn('Hello world!', data)

        os.remove(self.path_to_stdout)

    def test_error_raises(self):
        try:
            with Redirect():
                raise ValueError('SomethingError')
        except ValueError:
            self.fail('Error not catched in standart flow')




if __name__ == '__main__':
    unittest.main()
    # with open('test_results.txt', 'a') as test_file_stream:
    #     runner = unittest.TextTestRunner(stream=test_file_stream)
    #     unittest.main(testRunner=runner)
