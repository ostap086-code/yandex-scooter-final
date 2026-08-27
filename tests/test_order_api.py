# Сергей Остапчук, 46-я когорта — Финальный проект. Инженер по тестированию расширенный
import requests
import pytest

BASE_URL = "https://58dc0e5f-847b-4c12-a100-da4015fcc53e.serverhub.praktikum-services.ru"


class TestOrderAPI:
    def test_create_and_get_order(self):
        # Шаг 1: Создать заказ
        order_payload = {
            "firstName": "Иван",
            "lastName": "Иванов",
            "address": "ул. Тестовая, д. 1",
            "metroStation": 1,
            "phone": "+79999999999",
            "rentTime": 1,
            "deliveryDate": "2026-08-25",
            "comment": "Автотест",
            "color": ["BLACK"]
        }
        
        print("\n1. Создаём заказ...")
        response_create = requests.post(
            f"{BASE_URL}/api/v1/orders",
            json=order_payload,
            headers={"Content-Type": "application/json"}
        )
        
        assert response_create.status_code == 201
        track_number = response_create.json()["track"]
        print(f"✅ Трек-номер: {track_number}")
        
        # Шаг 2: Получить заказ по треку
        print(f"2. Получаем заказ...")
        response_get = requests.get(f"{BASE_URL}/api/v1/orders?track={track_number}")
        
        # Шаг 3: Проверить код 200
        assert response_get.status_code == 200
        print("✅ Тест пройден!")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])