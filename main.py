from src.hh_api import HeadHunterAPI


if __name__ == "__main__":

    api_connector = HeadHunterAPI()

    while True:
        print("\nВыберите действие:")
        print("1. Найти вакансии по запросу")
        print("2. Получить топ-N вакансий по зарплате")
        print("3. Найти вакансии по ключевому слову в описании")
        print("4. Выход")

        choice = input("Ваш выбор: ")

        if choice == "1":
            search_query = input("Введите поисковый запрос: ")
            results = api_connector.get_vacancies(search_query, 5)
            for i, item in enumerate(results, start=1):
                print(f"{i}. {item}")

        elif choice == "2":
            search_query = input("Введите название должности: ")
            n = int(input("Количество результатов: "))

            vacancies = api_connector.get_vacancies(search_query)
            sorted_vacancies = (
            sorted([v for v in vacancies if v.salary is not None]))[:n]
            print(sorted_vacancies)

        elif choice == "3":
            search_query = input("Введите название должности: ")
            n = int(input("Количество результатов: "))
            keyword = input(
            "Введите ключевое слово для фильтрации обязанностей: ").strip().lower()
            vacancies = api_connector.get_vacancies(search_query)

            results = sorted(vacancies)[:n]

            filtered_results = \
                [job for job in results if keyword in job.snippet.lower()]
            print(filtered_results)

        elif choice == "4":
            break
        else:
            print("Неверный ввод. Попробуйте снова.")
