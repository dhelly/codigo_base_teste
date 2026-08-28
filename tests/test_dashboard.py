import json

def test_render_dashboard_overview(client):
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    html = response.text

    # Verifica estrutura do layout do dashboard
    assert "Dashboard" in html
    assert "Receita Total" in html
    assert "Usuários Ativos" in html
    
    # Verifica a presença dos elementos Canvas para Chart.js
    assert 'id="revenueChart"' in html
    assert 'id="categoryChart"' in html
    
    # Verifica inclusão do script Chart.js e dashboard.js
    assert "chart.js" in html.lower() or "chart.umd.js" in html.lower()
    assert "/static/js/dashboard.js" in html
    
    # Valida presença e integridade da tag JSON #dashboard-data
    assert '<script id="dashboard-data" type="application/json">' in html
    # Extração e validação do JSON embutido
    start_tag = '<script id="dashboard-data" type="application/json">'
    end_tag = '</script>'
    start_idx = html.find(start_tag) + len(start_tag)
    end_idx = html.find(end_tag, start_idx)
    raw_json = html[start_idx:end_idx].strip()
    parsed_json = json.loads(raw_json)
    
    assert "revenue_chart" in parsed_json
    assert "category_chart" in parsed_json
    assert len(parsed_json["revenue_chart"]["labels"]) > 0
