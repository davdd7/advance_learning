import unittest


from module_02_linux.homework.hw7 import accounting


class TestFunc(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        accounting.storage.update({2024:
                                       {10:
                                            {15: 400, 20: 100, 'total': 500},
                                        9:
                                            {3: 200, 18: 100, 'total': 300},
                                        11: {2: 100, 5: 100, 'total': 200},
                                        'total': 1000
                                        }
                                   })
        cls.add_url = '/add/'
        cls.calculate_url = '/calculate/'
        accounting.app.config['TESTING'] = True
        accounting.app.config['DEBUG'] = False
        cls.app = accounting.app.test_client()

    @classmethod
    def tearDownClass(cls):
        accounting.storage.clear()

    def test_add_function_text(self):
        add_new_expense = '20241019/400'
        response = self.app.get(self.add_url + add_new_expense)
        response_text = response.data.decode()
        self.assertIn(f'Total day expense 400', response_text)

    def test_add_function_storage(self):
        add_new_expense = '20241026/400'
        self.app.get(self.add_url + add_new_expense)
        total_year = accounting.storage[2024]['total']
        total_month = accounting.storage[2024][10]['total']
        for i_test, i_total in [(1400, total_year), (900, total_month)]:
            with self.subTest(i_test=i_test):
                self.assertEqual(i_test, i_total)

    def test_calculate_year_function(self):
        calculate_year_request = '2024'
        response = self.app.get(self.calculate_url + calculate_year_request)
        response_text = response.data.decode()
        self.assertIn(str(accounting.storage[2024]['total']), response_text)

    def test_calculate_month_function(self):
        calculate_month_request = '2024/10'
        response = self.app.get(self.calculate_url + calculate_month_request)
        response_text = response.data.decode()
        self.assertIn(str(accounting.storage[2024][10]['total']), response_text)

    def test_add_function_errors(self):
        requests_with_errors = [
            '2024jan8/100',
            '202453/20',
        ]
        for i_error in requests_with_errors:
            with self.subTest(i_error=i_error):
                with self.assertRaises(ValueError):
                    self.app.get(self.add_url + i_error)

