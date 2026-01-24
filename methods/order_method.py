import requests
import allure
from data.data_provider import STATUS_CREATED, FIELD_TRACK
from urls import OrderUrls


class OrderPage:
    @staticmethod
    @allure.step('Создание заказа')
    def create_order(order_data):
        with allure.step('POST /api/v1/orders'):
            return requests.post(OrderUrls.CREATE_ORDER, json=order_data)

    @staticmethod
    @allure.step('Получение списка заказов')
    def get_orders():
        with allure.step('GET /api/v1/orders'):
            return requests.get(OrderUrls.GET_ORDERS)

    @staticmethod
    @allure.step('Отмена заказа')
    def cancel_order(track):
        with allure.step(f'PUT /api/v1/orders/cancel (track={track})'):
            return requests.put(OrderUrls.CANCEL_ORDER, json={'track': track})
    
    @staticmethod
    @allure.step('Создает заказ и возвращает данные о заказе')
    def create_order_helper(order_data):
        with allure.step('Создание заказа (helper)'):  # Оставляем шаг allure здесь
            response = OrderPage.create_order(order_data)
            track_number = None
        if response.status_code == STATUS_CREATED:
            track_number = response.json().get(FIELD_TRACK)
        return {'order_data': order_data, 'track': track_number, 'response': response}