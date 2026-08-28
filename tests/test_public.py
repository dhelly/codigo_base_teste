def test_render_landing_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    html = response.text
    # Checks Tailwind / Dark mode elements & title
    assert "Painel de Métricas" in html or "Dashboard" in html
    assert "tailwindcss" in html.lower() or "tailwind" in html.lower()
    # Check Navigation to /dashboard
    assert 'href="/dashboard"' in html
