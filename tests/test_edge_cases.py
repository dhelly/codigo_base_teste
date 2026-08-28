def test_404_not_found_page(client):
    response = client.get("/rota-inexistente-xyz")
    assert response.status_code == 404
    assert "text/html" in response.headers["content-type"]
    assert "Página Não Encontrada" in response.text or "404" in response.text

def test_content_type_headers(client):
    res_home = client.get("/")
    assert "text/html" in res_home.headers["content-type"]
    
    res_dash = client.get("/dashboard")
    assert "text/html" in res_dash.headers["content-type"]

def test_static_non_existent_file(client):
    response = client.get("/static/css/non_existent.css")
    assert response.status_code == 404
