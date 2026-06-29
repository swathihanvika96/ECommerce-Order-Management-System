def test_view_cart(client):

    response = client.get("/api/v1/cart")

    assert response.status_code in [200, 401]