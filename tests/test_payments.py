def test_payment_not_found(client):

    response = client.get("/api/v1/payments/1")

    assert response.status_code in [404, 401]