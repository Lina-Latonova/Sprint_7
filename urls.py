# Базовый класс для хранения общих настроек URL.
class BaseUrls:
    BASE_URL = "http://qa-scooter.praktikum-services.ru"

#Класс для хранения URL, относящихся к курьерам.
class CourierUrls:
    # Метод для создания нового курьера
    CREATE_COURIER = f"{BaseUrls.BASE_URL}/api/v1/courier"

    # Метод для входа курьера
    LOGIN_COURIER = f"{BaseUrls.BASE_URL}/api/v1/courier/login"

    # Метод для удаления курьера по его ID
    DELETE_COURIER = f"{BaseUrls.BASE_URL}/api/v1/courier/{{courier_id}}"

# Класс для хранения URL, относящихся к заказам.
class OrderUrls:
    # Метод для создания заказа
    CREATE_ORDER = f"{BaseUrls.BASE_URL}/api/v1/orders"
    
    # Метод для получения заказов
    GET_ORDERS = f"{BaseUrls.BASE_URL}/api/v1/orders"
   
    # Метод для отмены заказа
    CANCEL_ORDER = f"{BaseUrls.BASE_URL}/api/v1/orders/cancel"