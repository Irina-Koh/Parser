import unittest
from src.vacancies import Vacancy


class TestVacancyClass(unittest.TestCase):
    def setUp(self):
        # Создаем тестовые объекты
        self.vacancy1 = Vacancy(
            title="Software Engineer",
            url="https://example.com/jobs/123",
            id_vacancy=123,
            salary=100000,
            snippet="Develop software applications",
            experience="Mid-level",
        )
        self.vacancy2 = Vacancy(
            title="Senior Developer",
            url="https://example.com/jobs/456",
            id_vacancy=456,
            salary=120000,
            snippet="Manage projects",
            experience="Experienced",
        )

    def test_init(self):
        # Проверяем корректность инициализации
        self.assertEqual(self.vacancy1.title, "Software Engineer")
        self.assertEqual(self.vacancy1.url, "https://example.com/jobs/123")
        self.assertEqual(self.vacancy1.id, 123)
        self.assertEqual(self.vacancy1.salary, 100000)
        self.assertEqual(self.vacancy1.snippet, "Develop software applications")
        self.assertEqual(self.vacancy1.experience, "Mid-level")

    def test_dict_method(self):
        # Проверяем метод dict
        expected_dict = {
            "title": "Software Engineer",
            "url": "https://example.com/jobs/123",
            "id": 123,
            "salary": 100000,
            "snippet": "Develop software applications",
            "experience": "Mid-level",
        }
        self.assertEqual(self.vacancy1.dict(), expected_dict)

    def test_repr_method(self):
        # Проверяем метод repr
        expected_repr = (
            '"Должность":Software Engineer, '
            '"id":123, "url":https://example.com/jobs/123,'
            ' "Минимальная зарплата":100000, '
            '"Должностные обязанности":Develop software applications, '
            '"Опыт":Mid-level'
        )
        self.assertEqual(repr(self.vacancy1), expected_repr)
