import unittest
from remote_execution import app


class TestRemoteExecution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        app.config['WTF_CSRF_ENABLED'] = False
        cls.app = app.test_client()

    def test_timeout_status_400(self):
        data = {
            'code': 'from time import sleep;sleep(10);print("Hello world!")',
            'timeout': 5
        }

        response = self.app.post('/run_code', data=data)
        self.assertEqual(response.status_code, 400)

    def test_timeout_status_200(self):
        data = {
            'code': 'print("Hello world!")',
            'timeout': 5
        }
        response = self.app.post('/run_code', data=data)
        self.assertEqual(response.status_code, 200)

    def test_correct_timeout(self):
        data = {
            'code': 'print("Hello world!")',
            'timeout': 31
        }
        # response = self.app.post('/run_code', data=data)
        with self.assertRaises(TypeError):
            response = self.app.post('/run_code', data=data)

    def test_incorrect_python_command(self):
        data = {
            'code': '',
            'timeout': 5
        }
        cases = [
            ('fghui', 'Traceback (most recent call last)'),
            ('5/0', 'Traceback (most recent call last)'),
            ('from subprocess import run;run(["./kill_the_system.sh"])', 'BlockingIOError')
        ]
        for code, result in cases:
            data['code'] = code
            with self.subTest():
                response = self.app.post('/run_code', data=data)
                self.assertIn(result, response.data.decode())


if __name__ == '__main__':
    unittest.main()
