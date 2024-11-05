import unittest
from remote_execution import app


class TestRemoteExecution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        app.config['WTF_CSRF_ENABLED'] = False
        cls.app = app.test_client()

    def test_timeout_3(self):
        data = {
            'code': 'from time import sleep;sleep(10);print("Hello world!")',
            'timeout': 5
        }

        response = self.app.post('/run_code', data=data)
        self.assertEqual(response.status_code, 400)

    def test_timeout_1(self):
        data = {
            'code': 'print("Hello world!")',
            'timeout': 5
        }
        response = self.app.post('/run_code', data=data)
        self.assertEqual(response.status_code, 200)

    def test_timeout_2(self):
        data = {
            'code': 'print("Hello world!")',
            'timeout': 31
        }
        # response = self.app.post('/run_code', data=data)
        with self.assertRaises(TypeError):
            response = self.app.post('/run_code', data=data)


if __name__ == '__main__':
    unittest.main()
