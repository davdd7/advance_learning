import unittest
from unittest import TestCase

from module_03_ci_culture_beginning.homework.hw2.decrypt import decrypt


class TestDecryption(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.abra_kadabra_req = [
            'абра-кадабра.',
            'абраа..-кадабра',
            'абраа..-.кадабра',
            'абра--..кадабра',
            'абрау...-кадабра'
        ]
        cls.empty_string_req = [
            'абра........',
            '.',
            '1.......................'
        ]
        cls.additional_check_list = [
            ('абр......a.', 'a'),
            ('1..2.3', '23')
        ]

    def test_abra_cadabra(self):
        expected = 'абра-кадабра'
        for i_req in self.abra_kadabra_req:
            with self.subTest(i_req=i_req):
                self.assertEqual(decrypt(i_req), expected)

    def test_empty_string(self):
        for i_req in self.empty_string_req:
            with self.subTest(i_req=i_req):
                self.assertEqual(decrypt(i_req), '')

    def test_string_first(self):
        for a, b in self.additional_check_list:
            with self.subTest(a=a, b=b):
                self.assertEqual(decrypt(a), b)

