import freezegun


import unittest
from datetime import datetime


from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app


class TestWeekday(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/username'

    @freezegun.freeze_time('2024-10-07')
    def test_monday(self):

        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошего понедельника', response)

    @freezegun.freeze_time('2024-10-08')
    def test_tuesday(self):
        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошего вторника', response)

    @freezegun.freeze_time('2024-10-09')
    def test_wednesday(self):
        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошей среды', response)

    @freezegun.freeze_time('2024-10-10')
    def test_thursday(self):
        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошего четверга', response)

    @freezegun.freeze_time('2024-10-11')
    def test_friday(self):
        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошей пятницы', response)

    @freezegun.freeze_time('2024-10-12')
    def test_saturday(self):
        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошей субботы', response)

    @freezegun.freeze_time('2024-10-13')
    def test_sunday(self):
        response = self.app.get(self.base_url).data.decode()
        self.assertIn('Хорошего воскресенья', response)

    def test_not_username(self):

        with self.assertRaises(ValueError):
            self.app.get('/hello-world/have a nice day')
