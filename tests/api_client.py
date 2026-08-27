import requests

from tests.config import BASE_URL


class OrderApiClient:
    """Технические методы для работы с API заказов."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def create_order(self, payload: dict):
        """Создать заказ."""
        return requests.post(
            f"{self.base_url}/api/v1/orders",
            json=payload,
            headers={"Content-Type": "application/json"},
        )

    def get_order_by_track(self, track: int):
        """Получить заказ по трек-номеру."""
        return requests.get(f"{self.base_url}/api/v1/orders?track={track}")