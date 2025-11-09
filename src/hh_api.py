from abc import ABC, abstractmethod
from typing import List, Dict
import requests
from src.utils import vacancies_from_json
from src.vacancies import Vacancy


class AbstractJobParserAPI(ABC):
    """
    Абстрактный класс для работы с API сервиса с вакансиями.
    Обязывает реализовать методы подключения по API и получение вакансий.
    """

    @abstractmethod
    def _connect(self):
        """Метод подключения к API"""
        pass

    @abstractmethod
    def get_vacancies(self, search_query: str) -> List[Dict]:
        """Метод получения вакансии по ключевому слову"""
        pass


class HeadHunterAPI(AbstractJobParserAPI):
    """Класс для работы с API hh.ru"""

    def __init__(self, base_url: str = "https://api.hh.ru/vacancies/"):
        self._HeadHunterAPI__base_url = None
        self.__base_url = base_url

    def _connect(self):
        """Метод подключения к API"""
        response = requests.head(self.__base_url)
        response.raise_for_status()

    def get_vacancies(self, search_query: str, per_page: int = 20) -> list[Vacancy]:
        """Метод получения вакансии по ключевому слову"""
        self._connect()
        params = {"text": search_query, "per_page": per_page}

        response = requests.get(self.__base_url, params=params)
        response.raise_for_status()
        data = response.json()
        return vacancies_from_json(data.get("items", []))
