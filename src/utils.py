from typing import List, Dict, Any
from src.vacancies import Vacancy


def vacancies_from_json(data: List[Dict[str, Any]]) -> List[Vacancy]:
    """Функция создает список объектов Vacancy из JSON-данных, полученных из API HeadHunter."""
    vacancies = []
    for item in data:  #   Извлечение необходимых данных из каждой записи
        title = item["name"]
        id = item["id"]
        url_ = item.get("alternate_url")
        if url_ is not None:
            url = url_
        else:
            url = ""
        salary_data = item.get("salary")
        if salary_data is not None:
            salary = salary_data.get("from")
        else:
            salary = 0
        snippet_ = item.get("snippet")
        if snippet_ is not None:
            snippet = snippet_.get("responsibility")
        else:
            snippet = ""
        experience_ = item.get("experience")
        if isinstance(experience_, dict):
            experience = experience_.get("name", "")
        else:
            experience = experience_ or ""

        vacancy = Vacancy(title, url, id, salary, snippet, experience)  # Создаем объект Vacancy и добавляем в список
        vacancies.append(vacancy)

    return vacancies
