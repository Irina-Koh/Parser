import json
import os
from typing import Dict, List
from abc import abstractmethod, ABC
from tempfile import mkstemp
from pathlib import Path

from src.vacancies import Vacancy


class AbstractStorage(ABC):
    @abstractmethod
    def add_vacancy(self, vacancy):
        """Добавляет вакансию в хранилище."""
        pass

    @abstractmethod
    def get_vacancies_by_criteria(self, criteria):
        """Возвращает вакансии по заданному критерию."""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy_id):
        """Удаляет вакансию по ID."""
        pass


class JsonStorage(AbstractStorage):
    """
    Класс для хранения вакансий в JSON-файле.
    Поддерживает операции добавления, поиска и удаления вакансий.
    """

    def __init__(self, filename=None):
        default_file = "data/vacancies.json"
        self.__filename = filename or default_file
        Path(os.path.dirname(self.__filename)).mkdir(parents=True, exist_ok=True)

    def add_vacancy(self, vacancy: Vacancy):
        """Метод добавляет вакансию"""
        existing_ids = set()
        try:
            with open(self.__filename, "r", encoding="utf-8") as f:
                for line in f:
                    data = json.loads(line.strip())
                    existing_ids.add(data.get("id"))
        except FileNotFoundError:
            pass

        if vacancy.id in existing_ids:
            raise ValueError(f"Вакансия с таким ID ({vacancy.id}) уже существует!")

        try:
            with open(self.__filename, "a", encoding="utf-8") as f:
                f.write(json.dumps(vacancy.dict(), ensure_ascii=False) + "\n")
        except IOError as e:
            print(f"Ошибка при сохранении вакансии: {e}")

    def get_vacancies_by_criteria(self, criteria: Dict[str, any]) -> List[Vacancy]:
        """Метод поиска вакансии по ключевому слову"""
        results = []
        try:
            with open(self.__filename, "r", encoding="utf-8") as f:
                for line in f:
                    vacancy_data = json.loads(line.strip())
                    match = True
                    for key, value in criteria.items():
                        if vacancy_data.get(key) != value:
                            match = False
                            break
                    if match:
                        results.append(Vacancy(title=vacancy_data["title"], salary=vacancy_data["salary"]))
        except FileNotFoundError:
            print("Файл не найден.")
        return results

    def delete_vacancy(self, vacancy_id: int):
        """
        Метод, который удаляет вакансию по заданному ID.
        """
        found = False
        temp_fd, temp_filename = mkstemp(suffix=".tmp", dir=os.path.dirname(self.__filename))
        try:
            with (
                open(self.__filename, "r", encoding="utf-8") as infile,
                os.fdopen(temp_fd, "w", encoding="utf-8") as outfile,
            ):
                for line in infile:
                    vacancy_data = json.loads(line.strip())
                    if vacancy_data["id"] != vacancy_id:
                        outfile.write(json.dumps(vacancy_data) + "\n")
                    else:
                        found = True
            os.replace(temp_filename, self.__filename)
        except Exception as e:
            print(f"Ошибка при удалении вакансии: {e}")
        finally:
            if os.path.exists(temp_filename):
                os.remove(temp_filename)
        if not found:
            print(f"Вакансия с указанным ID ({vacancy_id}) не найдена.")
