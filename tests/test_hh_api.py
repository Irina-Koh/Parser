import unittest
from unittest.mock import patch, Mock
from src.hh_api import HeadHunterAPI
from src.vacancies import Vacancy


class TestHeadHunterAPI(unittest.TestCase):

    def setUp(self):
        self.api = HeadHunterAPI()

    @patch("requests.head")
    def test_connect_success(self, mock_head):
        # Подменяем реальный head-запрос на mock-заглушку
        mock_response = Mock(status_code=200)
        mock_head.return_value = mock_response

        # Выполняем подключение
        self.api._connect()

        # Проверяем, что подключение было выполнено успешно
        mock_head.assert_called_once_with(self.api._HeadHunterAPI__base_url)

    @patch("requests.get")
    def test_get_vacancies(self, mock_get):
        # Данные для успешного результата
        mock_data = {"items": [{"id": "1", "name": "Разработчик"}, {"id": "2", "name": "Менеджер"}]}
        mock_response = Mock(ok=True)
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        # Получаем вакансии
        vacancies = self.api.get_vacancies(search_query="Python разработчик")

        # Проверяем, что был сделан правильный GET-запрос
        expected_params = {"text": "Python разработчик", "per_page": 20}
        mock_get.assert_called_once_with(self.api._HeadHunterAPI__base_url, params=expected_params)

        # Проверяем, что получили ожидаемые вакансии
        self.assertEqual(len(vacancies), len(mock_data["items"]))
        self.assertIsInstance(vacancies[0], Vacancy)

    @patch("requests.get")
    def test_get_vacancies_error(self, mock_get):
        # Подмена неудачного ответа сервера
        mock_response = Mock(ok=False, status_code=404)
        mock_get.return_value = mock_response

        # Ожидаемая ошибка
        with self.assertRaises(Exception):
            self.api.get_vacancies(search_query="Python разработчик")
