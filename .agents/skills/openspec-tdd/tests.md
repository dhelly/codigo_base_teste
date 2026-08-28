# Testes Bons e Ruins

> Baseado em [Matt Pocock - TDD Skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/tests.md)

## Testes Bons

**Estilo integração**: Testam através de interfaces reais, não mocks de partes internas.

```python
# BOM: Testa comportamento observável
def test_usuario_pode_fazer_checkout_com_carrinho_valido():
    carrinho = criar_carrinho()
    carrinho.adicionar(produto)
    resultado = checkout(carrinho, metodo_pagamento)
    assert resultado.status == "confirmado"
```

Características:

- Testa comportamentos que usuários/chamadores se importam
- Usa apenas API pública
- Sobrevive a refatorações internas
- Descreve O QUÊ, não COMO
- Uma asserção lógica por teste

## Testes Ruins

**Testes acoplados à implementação**: Ligados à estrutura interna.

```python
# RUIM: Testa detalhes de implementação
def test_checkout_chama_payment_service_process():
    mock_payment = Mock(PaymentService)
    checkout(carrinho, pagamento)
    mock_payment.process.assert_called_once_with(carrinho.total)
```

Red flags:

- Mock de colaboradores internos
- Testar métodos privados
- Asserções sobre contagem/ordem de chamadas
- Teste quebra ao refatorar sem mudança de comportamento
- Nome do teste descreve COMO, não O QUÊ
- Verificar via meio externo em vez da interface

```python
# RUIM: Contorna a interface para verificar
def test_criar_usuario_salva_no_banco():
    criar_usuario({"nome": "Alice"})
    row = db.query("SELECT * FROM users WHERE name = ?", ["Alice"])
    assert row is not None

# BOM: Verifica através da interface
def test_criar_usuario_torna_usuario_recuperavel():
    usuario = criar_usuario({"nome": "Alice"})
    recuperado = obter_usuario(usuario.id)
    assert recuperado.nome == "Alice"
```

**Testes tautológicos**: O valor esperado recalcula o mesmo que o código, então o teste passa por construção.

```python
# RUIM: Valor esperado recalculado da mesma forma que o código
def test_calcular_total_soma_itens():
    itens = [{"preco": 10}, {"preco": 5}]
    esperado = sum(i["preco"] for i in itens)
    assert calcular_total(itens) == esperado

# BOM: Valor esperado é um literal independente
def test_calcular_total_soma_itens():
    assert calcular_total([{"preco": 10}, {"preco": 5}]) == 15
```
