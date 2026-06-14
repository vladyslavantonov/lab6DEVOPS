import pytest
from main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_calculate_endpoint(client):
    # Відправляємо тестовий запит до нашого API
    response = client.get('/calculate?demand=115&overbooking=20&mode=comfort')
    
    # Перевіряємо, чи сервер відповів успішно (код 200)
    assert response.status_code == 200
    
    # Перевіряємо, чи структура JSON містить твої дані
    data = response.get_json()
    assert data["developer"] == "Antonov V. V."
    assert data["group"] == "AI-235"
    assert data["selected_mode"] == "comfort"