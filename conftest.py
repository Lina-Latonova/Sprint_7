import pytest
import allure
from methods.courier_method import CourierPages
from methods.order_method import OrderPage
from data.generator import CourierGenerator, OrderGenerator
from data.data_provider import FIELD_TRACK, STATUS_CREATED

# Fixture для подготовки и очистки данных курьера.
@pytest.fixture

def courier():
    with allure.step('Генерировать данные курьера'):
        courier_data = CourierGenerator.random_courier()

    # Отправляем запрос на создание курьера с новыми данными.
    with allure.step('Создать курьера'):
        response = CourierPages.create_courier(courier_data)

    yield courier_data
    
    # Удаляем курьера после завершения теста для чистоты последующих проверок
    with allure.step('Удалить курьера после теста'):
        CourierPages.delete_courier(courier_data)


# Фикстура для получения учетных данных курьера
@pytest.fixture
def courier_creds():

    with allure.step('Сгенерировать учетные данные курьера'):
        courier_data = CourierGenerator.random_courier()
        credentials = {
            'login': courier_data['login'],
            'password': courier_data['password'],
            'firstName': courier_data.get('firstName')
        }
    return credentials


# Фикстура для создания заказа с автоматической отменой
@pytest.fixture
def created_order():
    track_number = None
    order_data = None

    with allure.step('Генерация данных для заказа'):
        order_data = OrderGenerator.random_order()  # Получаем словарь

    with allure.step('Создание заказа'):
        response = OrderPage.create_order(order_data)

        if response.status_code == STATUS_CREATED:
            track_number = response.json().get(FIELD_TRACK)

    yield {'order_data': order_data, 'track': track_number, 'response': response}

    if track_number:
        with allure.step(f'Отмена заказа (track={track_number})'):
            OrderPage.cancel_order(track_number)