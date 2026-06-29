def test_register(client):

    response = client.post(
        "/api/v1/auth/register",
        json={
            "name": "Admin",
            "email": "admin@test.com",
            "password": "Password@123",
            "role": "Admin"
        }
    )

    assert response.status_code == 201


def test_login(client):

    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "admin@test.com",
            "password": "Password@123"
        }
    )

    assert response.status_code == 200

    assert "access_token" in response.json()