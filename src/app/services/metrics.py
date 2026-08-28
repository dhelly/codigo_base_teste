from typing import Dict, Any, List

def get_dashboard_metrics() -> Dict[str, Any]:
    """
    Retorna métricas estruturadas, séries temporais para gráficos e atividades recentes.
    """
    return {
        "kpis": {
            "total_revenue": {
                "value": "R$ 148.520,00",
                "raw_value": 148520.00,
                "change": "+14.2%",
                "positive": True,
                "label": "Receita Total (Mês)"
            },
            "total_users": {
                "value": "3.842",
                "raw_value": 3842,
                "change": "+8.5%",
                "positive": True,
                "label": "Usuários Ativos"
            },
            "conversion_rate": {
                "value": "4.65%",
                "raw_value": 4.65,
                "change": "-0.4%",
                "positive": False,
                "label": "Taxa de Conversão"
            },
            "active_sessions": {
                "value": "892",
                "raw_value": 892,
                "change": "+22.1%",
                "positive": True,
                "label": "Sessões Concorrentes"
            }
        },
        "revenue_chart": {
            "labels": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"],
            "values": [65000, 72000, 84000, 81000, 95000, 110000, 118000, 125000, 131000, 142000, 145000, 148520]
        },
        "category_chart": {
            "labels": ["Assinaturas Pro", "Planos Enterprise", "Consultoria", "Add-ons & Plugins"],
            "values": [45, 30, 15, 10]
        },
        "recent_activities": [
            {
                "id": "TX-9841",
                "description": "Assinatura Plano Enterprise - Alpha Corp",
                "amount": "R$ 12.500,00",
                "timestamp": "há 10 minutos",
                "status": "Concluído"
            },
            {
                "id": "TX-9840",
                "description": "Renovação Anual Pro - Tech Soluções",
                "amount": "R$ 3.490,00",
                "timestamp": "há 35 minutos",
                "status": "Concluído"
            },
            {
                "id": "TX-9839",
                "description": "Add-on Capacidade Extra - DevStudio",
                "amount": "R$ 490,00",
                "timestamp": "há 2 horas",
                "status": "Concluído"
            },
            {
                "id": "TX-9838",
                "description": "Upgrade de Licença - Beta Ltda",
                "amount": "R$ 1.800,00",
                "timestamp": "há 4 horas",
                "status": "Pendente"
            }
        ]
    }
