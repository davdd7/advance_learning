import unittest
from block_errors import BlockErrors


class TestBlockErrors(unittest.TestCase):
    def test_error_ignore(self):
        try:
            err_types = {ZeroDivisionError, TypeError}
            with BlockErrors(err_types):
                a = 1 / 0

        except ZeroDivisionError:
            self.fail('Error not blocked')

    def test_error_not_ignore(self):
        with self.assertRaises(TypeError):
            err_types = {ZeroDivisionError}
            with BlockErrors(err_types):
                a = 1 / '0'

    def test_outer_error(self):
        try:
            outer_err_types = {TypeError}
            with BlockErrors(outer_err_types):
                inner_err_types = {ZeroDivisionError}
                with BlockErrors(inner_err_types):
                    a = 1 / '0'
        except TypeError:
            self.fail('Error not blocked')

    def test_subclass_errors_blocked(self):
        try:
            err_types = {Exception}
            with BlockErrors(err_types):
                a = 1 / '0'
        except TypeError:
            self.fail('Error not blocked')



if __name__ == '__main__':
    unittest.main()
