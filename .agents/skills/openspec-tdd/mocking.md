# Quando Mockar

> Baseado em [Matt Pocock - TDD Skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/mocking.md)

Mock **apenas em fronteiras de sistema**:

- APIs externas (pagamento, email, etc.)
- Bancos de dados (às vezes — prefira banco de teste)
- Tempo/aleatoriedade
- Sistema de arquivos (às vezes)

Não mockar:

- Suas próprias classes/módulos
- Colaboradores internos
- Qualquer coisa que você controla

## Design para Testabilidade

Em fronteiras de sistema, projete interfaces fáceis de mockar:

**1. Use injeção de dependência**

Passe dependências externas como parâmetro em vez de criá-las internamente:

```python
# Fácil de mockar
def processar_pagamento(pedido, cliente_pagamento):
    return cliente_pagamento.cobrar(pedido.total)

# Difícil de mockar
def processar_pagamento(pedido):
    cliente = StripeClient(os.environ["STRIPE_KEY"])
    return cliente.cobrar(pedido.total)
```

**2. Prefira interfaces estilo SDK a fetchers genéricos**

Crie funções específicas para cada operação externa em vez de uma função genérica com lógica condicional:

```python
# BOM: Cada função é independentemente mockável
class Api:
    def obter_usuario(self, id): ...
    def obter_pedidos(self, usuario_id): ...
    def criar_pedido(self, dados): ...

# RUIM: Mock exige lógica condicional dentro do mock
class Api:
    def fetch(self, endpoint, options): ...
```

A abordagem SDK significa:
- Cada mock retorna um formato específico
- Sem lógica condicional no setup de teste
- Mais fácil ver quais endpoints um teste exercita
- Type safety por endpoint
