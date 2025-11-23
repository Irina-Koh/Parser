
class Vacancy:
    """Класс для работы с вакансиями. Включает проверку полей перед присвоением значений."""

    __slots__ = ("title", "url", "id", "salary", "snippet", "experience")

    def __init__(
        self, title: str, url: str, id_vacancy: int, salary: str | int | float, snippet: str, experience: str
    ):
        self._validate_title(title)
        self._validate_salary(salary)
        self._validate_url(url)

        self.title = title
        self.url = url
        self.id = id_vacancy
        self.salary = salary
        self.snippet = snippet
        self.experience = experience

    @staticmethod
    def _validate_title(title):
        """Статический метод проверки заголовка вакансии. Заголовок должен быть непустой строкой."""

        if not isinstance(title, str) or len(title.strip()) == 0:
            raise ValueError("Заголовок должен быть непустой строкой.")

    @staticmethod
    def _validate_salary(salary):
        """Статический метод проверки формата зарплаты. Преобразует строку в число и проверяет на положительность."""
        if salary is None or salary == "":
            salary = 0
        try:
            salary_value = float(salary)
            if salary_value <= 0:
                salary = 0
        except ValueError:
            raise ValueError("Некорректный формат зарплаты.")

    @staticmethod
    def _validate_url(url):
        """Статический метод проверки URL адреса. Адрес должен быть непустой строкой."""
        if not isinstance(url, str) or len(url.strip()) == 0:
            raise ValueError("URL-адрес должен быть непустой строкой.")

    def dict(self):
        """Возвращает словарь с полями объекта вакансий."""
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
        return (
            f'"Должность":'
            f"{self.title}, "
            f'"id":{self.id},'
            f' "url":{self.url}, '
            f'"Минимальная зарплата":{self.salary},'
            f' "Должностные обязанности":{self.snippet}, '
            f'"Опыт":{self.experience}'
        )

    def __eq__(self, other):
        """Метод сравнения двух объектов типа Vacancy на равенство всех полей."""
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
        """Метод сравнения зарплат двух объектов типа Vacancy для сортировки."""
        if self.salary is None:
            return True
        elif other.salary is None:
            return False
        else:
            return self.salary < other.salary
