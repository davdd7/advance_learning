import unittest


from module_03_ci_culture_beginning.homework.hw4.person import Person


class TestPerson(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.some_person = Person(name='Bob', year_of_birth=2022)

    def test_get_person_age(self):
        expected = 2
        result = self.some_person.get_age()
        self.assertEqual(expected, result)

    def test_get_person_name(self):
        expected = 'Bob'
        result = self.some_person.get_name()
        self.assertEqual(expected, result)

    def test_set_person_name(self):
        new_name = 'Patrick'
        self.some_person.set_name(new_name)
        result = self.some_person.name
        self.assertEqual(new_name, result)

    def test_set_person_address(self):
        new_address = 'luxury_box'
        self.some_person.set_address(new_address)
        result = self.some_person.address
        self.assertEqual(new_address, result)

    def test_get_person_address(self):
        new_address = 'some_address'
        self.some_person.address = new_address
        result = self.some_person.get_address()
        self.assertEqual(new_address, result)

    def test_person_is_homeless(self):
        self.some_person.address = ''
        self.assertTrue(self.some_person.is_homeless())
