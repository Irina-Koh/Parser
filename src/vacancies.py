class Vacancy:
    """Класс для работы с вакансией"""

    def __init__(self, title: str, url: str, id: int, salary: str | int | float, snippet: str, experience: str):
        self.title = title
        self.url = url
        self.id = id
        self.salary = salary
        self.snippet = snippet
        self.experience = experience

    def dict(self):
        return {
            "title": self.title,
            "url": self.url,
            "id": self.id,
            "salary": self.salary,
            "snippet": self.snippet,
            "experience": self.experience,
        }

    def __repr__(self):
        """Строковое представление объекта"""
        return f'"Должность":{self.title}, "id":{self.id}, "url":{self.url}, "Минимальная зарплата":{self.salary}, "Должностные обязанности":{self.snippet}, "Опыт":{self.experience}'

    def __eq__(self, other):
        if isinstance(other, Vacancy):
            return (
                self.title == other.title
                and self.url == other.url
                and self.id == other.id
                and self.salary == other.salary
                and self.snippet == other.snippet
                and self.experience == other.experience
            )
        return NotImplemented

    def __lt__(self, other):
        if self.salary is None:
            return True
        elif other.salary is None:
            return False
        else:
            return self.salary < other.salary
