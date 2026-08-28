from typing import Dict, Any

def get_current_user() -> Dict[str, Any]:
    """
    Dependência injetável para obtenção do usuário autenticado.
    Retorna usuário padrão/mock na fase atual e serve de ponto de extensão
    para autenticação JWT/sessão em iterações futuras.
    """
    return {
        "name": "Administrador",
        "role": "Superuser",
        "email": "admin@metricshub.io",
        "is_authenticated": True
    }
