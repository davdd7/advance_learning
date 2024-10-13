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


def markdown_report(test_result):
    report = '# Тестовый отчет\n\n'
    report += f'**Всего тестов:** {test_result.testsRun}\n'
    report += f'**Ошибки:** {len(test_result.errors)}\n'
    report += f'**Проваленные тесты:** {len(test_result.failures)}\n\n'

    if test_result.failures or test_result.errors:
        report += '## Ошибки и проваленные тесты\n\n'

        for test_case, traceback in  test_result.failures:
            report += f'### {test_case}\n'
            report += f'\n{traceback}\n\n'

        for test_case, traceback in test_result.errors:
            report += f'###{test_case}\n'
            report += f'\n{traceback}\n\n'


    return report


if __name__ == "__main__":
    # Запуск тестов
    loader = unittest.TestLoader()
    tests = loader.loadTestsFromTestCase(TestPerson)
    test_suite = unittest.TestSuite(tests)

    result = unittest.TestResult()
    test_suite.run(result)

    # Генерация отчета
    report = markdown_report(result)

    # Сохранение отчета в файл
    with open("ERRORS.md", "w") as file:
        file.write(report)

    print("Отчет о тестах сохранен в ERRORS.md")
