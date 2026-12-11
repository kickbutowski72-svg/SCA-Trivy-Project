import requests #библиотека для HTTP-запросов

API_URL = "http://127.0.0.1:8000/appointments"

def count_appointments_per_service(): #Функция для подсчёта записей по услугам

    response = requests.get(API_URL)

    if response.status_code != 200: #Проверяем успешность запроса (код 200)
        raise Exception("Ошибка при запросе к API")

    appointments = response.json() #Преобразуем ответ API из JSON в Python-объект (список словарей)


    service_counts = {} #Словарь для подсчета


    for appt in appointments:
        service_id = appt["service_id"] #Получаем услуги по идентификатору
        if service_id in service_counts:
            service_counts[service_id] += 1 #Увеличиваем счетчик для функции
        else:
            service_counts[service_id] = 1 #Если попадается впервые


    for service_id, count in service_counts.items(): #Форматированный вывод статистики по каждой услуге
        print(f"Услуга {service_id}: {count} записей")


if __name__ == "__main__":
    count_appointments_per_service()