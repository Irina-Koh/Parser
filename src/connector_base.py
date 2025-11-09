import tempfile
from abc import ABC, abstractmethod
import json
from src.vacancies import Vacancy
import os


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
    Класс для добавления, поиска и удаления вакансий
    """

    def __init__(self, file_path: str):
        self.filename = file_path

    def add_vacancy(self, vacancy):
        try:
            with open(self.filename, "a", encoding="utf-8") as file:
                file.write(json.dumps(vacancy.dict()) + "\n")
        except IOError as e:
            print(f"Ошибка при сохранении вакансии: {e}")

    def get_vacancies_by_criteria(self, criteria):
        result = []
        try:
            with open(self.filename, "r") as file:
                for line in file:
                    vacancy_dict = json.loads(line.strip())
                    if all(vacancy_dict[key] == value for key, value in criteria.items()):
                        result.append(Vacancy(**vacancy_dict))
        except FileNotFoundError:
            print("Файл не найден.")
        return result

    def delete_vacancy(self, vacancy_id):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                lines = file.readlines()
            temp_fd, temp_filename = tempfile.mkstemp(suffix=".json", text=True)
            with os.fdopen(temp_fd, "w", encoding="utf-8") as outfile:
                for line in lines:
                    vacancy_data = json.loads(line.strip())
                    if vacancy_data["id"] != vacancy_id:
                        outfile.write(json.dumps(vacancy_data) + "\\n")
            os.replace(temp_filename, self.filename)

        except Exception as e:
            print(f"Ошибка при удалении вакансии: {e}")
        finally:
            # Убедимся, что временные файлы очищены
            if temp_filename is not None and os.path.exists(temp_filename):
                os.remove(temp_filename)
