from app.dependencies.auth import get_current_user
from app.main import app

def test_auth_dependency_default():
    user = get_current_user()
    assert isinstance(user, dict)
    assert "name" in user
    assert "role" in user

def test_auth_dependency_override(client):
    custom_user = {"name": "Maria Silva", "role": "Diretora Financeira", "email": "maria@empresa.com"}
    app.dependency_overrides[get_current_user] = lambda: custom_user
    
    try:
        response = client.get("/dashboard")
        assert response.status_code == 200
        assert "Maria Silva" in response.text
        assert "Diretora Financeira" in response.text
    finally:
        app.dependency_overrides.clear()
