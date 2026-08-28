from app.services.metrics import get_dashboard_metrics

def test_get_dashboard_metrics_structure():
    data = get_dashboard_metrics()
    
    # Validação de KPIs
    assert "kpis" in data
    kpis = data["kpis"]
    assert "total_revenue" in kpis
    assert "total_users" in kpis
    assert "conversion_rate" in kpis
    assert "active_sessions" in kpis
    
    # Validação das séries de receita (para gráfico de linha/barra)
    assert "revenue_chart" in data
    rev_chart = data["revenue_chart"]
    assert "labels" in rev_chart
    assert "values" in rev_chart
    assert len(rev_chart["labels"]) == len(rev_chart["values"])
    assert len(rev_chart["labels"]) > 0

    # Validação da distribuição por categoria (para gráfico doughnut)
    assert "category_chart" in data
    cat_chart = data["category_chart"]
    assert "labels" in cat_chart
    assert "values" in cat_chart
    assert len(cat_chart["labels"]) == len(cat_chart["values"])
    assert len(cat_chart["labels"]) > 0

    # Validação de atividades recentes
    assert "recent_activities" in data
    assert isinstance(data["recent_activities"], list)
    assert len(data["recent_activities"]) > 0
    activity = data["recent_activities"][0]
    assert "id" in activity
    assert "description" in activity
    assert "amount" in activity
    assert "timestamp" in activity
    assert "status" in activity
