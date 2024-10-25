"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest


from hw1_registration import app


class TestRegistration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        app.config['WTF_CSRF_ENABLED'] = False
        cls.app = app.test_client()

    def setUp(self):
        self.data = {
            'email' : 'example@example.some',
            'phone' : 9991234567,
            'name' : 'Dima',
            'address' : 'Russia',
            'index' : 123456,
            'comment' : 'Hello world!'
        }

    def test_required_data(self):

        for i_key, i_value in self.data.items():
            with self.subTest(f'Test required {i_key}'):

                new_registration_data = self.data.copy()
                new_registration_data.pop(i_key)
                if i_key != 'comment':
                    response = self.app.post('/registration', data=new_registration_data)
                    self.assertEqual(response.status_code, 400)
                else:
                    response = self.app.post('/registration', data=new_registration_data)
                    self.assertEqual(response.status_code, 200)

    def test_validate_data(self):
        validate_case = [

            ('email', 'exampleex.ru', 400),
            ('email', 'example@exru', 400),
            ('email', 'example@ex.ru', 200),

            ('phone', 999123456, 400),
            ('phone', 999999999991, 400),
            ('phone', 9991234567, 200),

            ('index', 12356, 400),
            ('index', 4123456, 400),
            ('index', 123456, 200)
        ]
        for key, value, code in validate_case:
            with self.subTest(f'Test validation {key}'):
                self.data[key] = value
                response = self.app.post('/registration', data=self.data)
                self.assertEqual(response.status_code, code)


if __name__ == '__main__':
    unittest.main()
