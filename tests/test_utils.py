import unittest
from src.utils import vacancies_from_json
from src.vacancies import Vacancy


class TestVacanciesFromJson(unittest.TestCase):
    def test_basic_case(self):
        input_data = [
            {
                "name": "Software Engineer",
                "alternate_url": "https://example.com/jobs/123",
                "id": 123,
                "salary": {"from": 100000},
                "snippet": {"responsibility": "Develop software applications"},
                "experience": "1 год",
            }
        ]
        expected_result = [
            Vacancy(
                title="Software Engineer",
                url="https://example.com/jobs/123",
                id_vacancy=123,
                salary=100000,
                snippet="Develop software applications",
                experience="1 год",
            )
        ]
        actual_result = vacancies_from_json(input_data)
        self.assertEqual(expected_result, actual_result)
