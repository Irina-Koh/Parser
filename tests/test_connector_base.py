import os
import tempfile
import unittest
from src.connector_base import JsonStorage
from src.vacancies import Vacancy


class TestJsonStorage(unittest.TestCase):
    def setUp(self):
        # Создаем временный файл с менеджером контекста
        self.file = tempfile.NamedTemporaryFile(mode="w+", suffix=".json", delete=False)
        self.file_path = self.file.name
        self.storage = JsonStorage(self.file_path)

    def tearDown(self):
        # Менеджер контекста автоматически закроет файл и удалит его
        self.file.close()
        os.unlink(self.file_path)

    def test_add_vacancy(self):
        # Добавляем одну вакансию
        vacancy = Vacancy(
            title="Разработчик",
            url="https://example.com/vacancy",
            id_vacancy=1, salary="100000",
            snippet="Разработка программ",
            experience="1 год"
        )
        self.storage.add_vacancy(vacancy)

        # Проверяем, что файл существует и содержит данные
        self.assertTrue(os.path.isfile(self.file_path))
        with open(self.file_path, "r") as f:
            content = f.read().strip()
            self.assertIn('"id": 1', content)

    def test_get_vacancies_by_criteria(self):
        # Добавляем две вакансии
        vacancy1 = Vacancy(
            title="Разработчик",
            url="https://example.com/vacancy",
            id_vacancy=2,
            salary="1000",
            snippet="Разработка программ",
            experience="1 год"
        )
        vacancy2 = Vacancy(
            title="Разработчик",
            url="https://example.com/vacancy",
            id_vacancy=3,
            salary="10000",
            snippet="Разработка программ",
            experience="1 год"
        )
        self.storage.add_vacancy(vacancy1)
        self.storage.add_vacancy(vacancy2)

        # Ищем вакансии по работодателю
        results = self.storage.get_vacancies_by_criteria({"title": "Разработчик"})
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0].title, "Разработчик")

    def test_delete_vacancy(self):
        # Добавляем две вакансии
        vacancy1 = Vacancy(
            title="Разработчик",
            url="https://example.com/vacancy",
            id_vacancy=10,
            salary="500000",
            snippet="Разработка программ",
            experience="5 год"
        )
        vacancy2 = Vacancy(
            title="Разработчик",
            url="https://example.com/vacancy",
            id_vacancy=15,
            salary="100000",
            snippet="Разработка программ",
            experience="3 год"
        )
        self.storage.add_vacancy(vacancy1)
        self.storage.add_vacancy(vacancy2)

        # Удаляем первую вакансию
        self.storage.delete_vacancy(10)

        # Проверяем, осталась ли вторая вакансия
        results = self.storage.get_vacancies_by_criteria({})
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0].title, "Разработчик")
