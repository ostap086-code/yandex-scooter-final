# Сергей Остапчук, 46-я когорта — Финальный проект. Инженер по тестированию расширенный

from tests.api_client import OrderApiClient
from tests.data import ORDER_PAYLOAD


class TestOrderAPI:
    def setup_method(self):
        self.client = OrderApiClient()

    def test_create_order(self):
        """Создание заказа возвращает статус 201."""
        response = self.client.create_order(ORDER_PAYLOAD)

        assert response.status_code == 201

    def test_get_order_by_track(self):
        """Получение заказа по треку возвращает статус 200."""
        track = self.client.create_order(ORDER_PAYLOAD).json()["track"]

        response = self.client.get_order_by_track(track)

        assert response.status_code == 200