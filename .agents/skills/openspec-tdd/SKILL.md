---
name: openspec-tdd
version: "1.0.0"
description: Test-driven development com ciclos red-green-refactor em fatias verticais (tracer bullets), não camadas horizontais. Use quando o usuário pedir TDD, "test-first", "red-green-refactor", "escreve o teste antes", ou sempre que uma feature tiver contrato observável claro. Integrado ao pipeline OpenSpec meu-fluxo-qa-tdd — complementa o qa-plan orientando a execução test-first das tasks.
based_on: https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md
---

<objective>
Implementar features através de ciclos red-green-refactor, uma fatia vertical por vez. Cada ciclo produz um único teste que falha e depois o código mínimo que o faz passar — com refatoração apenas no verde. Os cenários de teste vêm do `qa-plan.md` do OpenSpec; a execução segue a ordem do `tasks.md`.
</objective>

<context>
Esta skill opera dentro do pipeline OpenSpec `meu-fluxo-qa`: **proposal → specs → design → qa-plan → tasks → apply**. Ela é invocada durante a fase de `apply`, transformando cada task em um ciclo TDD:

1. Localiza o cenário de teste correspondente no `qa-plan.md`
2. Escreve o teste primeiro (RED)
3. Implementa o mínimo para passar (GREEN)
4. Refatora apenas no verde
5. Marca a task como concluída

**Quando usar:**
- A task descreve comportamento com contrato externo claro (endpoint, função pública, módulo)
- Bug fix — escreva o teste que reproduz o bug primeiro
- Refatoração com extração de módulo — teste a nova interface primeiro

**Quando NÃO usar:**
- Spikes exploratórios
- Ajustes puramente visuais onde verificação manual é mais eficaz
- Scripts descartáveis
</context>

<core_principle>
**TESTES VERIFICAM COMPORTAMENTO ATRAVÉS DE INTERFACES PÚBLICAS, NÃO DETALHES DE IMPLEMENTAÇÃO.** Um bom teste lê-se como especificação e sobrevive a refatorações. Um teste que faz mock de partes internas quebra toda vez que o código é reorganizado.

**FATIAS VERTICAIS, NÃO CAMADAS HORIZONTAIS.** Escrever todos os testes antes da implementação produz testes para comportamento *imaginado*, não para o comportamento real. Uma tracer bullet por vez: escreva um teste, faça passar, aprenda, escreva o próximo.

**NUNCA REFATORE NO VERMELHO.** Refatorar sem teste passando é adivinhar se quebrou algo. Chegue ao verde primeiro. Depois limpe.
</core_principle>

## O que é um bom teste

Testes verificam comportamento através de **interfaces públicas**, não detalhes internos. O código pode mudar completamente; os testes não deveriam. Um bom teste:

- Lê-se como especificação — "usuário pode fazer checkout com carrinho válido"
- Sobrevive a refatorações porque não se acopla à estrutura interna
- Usa valores esperados **independentes** (literais, não recalculados)
- Uma asserção lógica por teste

Veja [tests.md](tests.md) para exemplos concretos de testes bons vs ruins e [mocking.md](mocking.md) para diretrizes de mock.

## Seams — onde os testes vivem

Uma **seam** (costura) é a fronteira pública onde você testa: a interface onde se observa comportamento sem alcançar as entranhas. Testes vivem nas seams, nunca contra partes internas.

**Teste apenas em seams previamente acordadas.** Antes de escrever qualquer teste, identifique as seams sob teste e confirme com o contexto do projeto. Pergunte-se: "Qual é a interface pública desta task, e quais seams o qa-plan está cobrindo?"

## Anti-padrões

- **Acoplado à implementação** — faz mock de colaboradores internos, testa métodos privados, ou verifica via canal lateral (query no banco em vez da interface). O sinal: o teste quebra quando você refatora mas o comportamento não mudou.
- **Tautológico** — a asserção recalcula o valor esperado do mesmo jeito que o código (`expect(soma(a,b)).toBe(a+b)`), então passa por construção e nunca discorda do código. Valores esperados devem vir de fonte independente: um literal conhecido, um exemplo resolvido à mão, a spec.
- **Fatiamento horizontal** — escrever todos os testes primeiro, depois toda a implementação. Testes em lote verificam comportamento *imaginado*: você testa o formato das coisas em vez do comportamento observável, os testes ficam insensíveis a mudanças reais, e você se compromete com a estrutura de teste antes de entender a implementação. Trabalhe em **fatias verticais** — um teste → uma implementação → repita.
- **Refatorar no vermelho** — você perde o sinal. Qualquer mudança pode estar certa ou errada.
- **Pular a execução do teste falhando** — se você nunca viu RED, não sabe se o teste pegaria o bug.

## Regras do loop

- **Vermelho antes do verde.** Escreva o teste que falha primeiro, depois apenas o código suficiente para passar. Não antecipe testes futuros nem adicione funcionalidades especulativas.
- **Uma fatia por vez.** Uma seam, um teste, uma implementação mínima por ciclo.
- **Mínimo para passar.** Se hard-coding `return 42` faz o teste passar, hard-code `return 42`. Você vai generalizar no próximo ciclo.
- **Refatoração é no verde.** Refatorar pertence à etapa de limpeza com testes passando, não ao ciclo red-green de implementação.

## Processo

### Passo 1: Confirme a interface

Antes de escrever qualquer código:

1. Qual é a interface pública? (função, rota HTTP, exports do módulo)
2. Quais comportamentos importam? Liste em ordem de "quão grave seria se quebrassem"
3. Localize os cenários correspondentes no `qa-plan.md` — eles já estão rastreáveis via `**Traces**: specs/<capability>/spec.md → Requirement: X`

### Passo 2: Tracer bullet

Comece pelo **happy path** — o caminho feliz para a entrada mais comum. Escreva um teste que o exercite ponta a ponta através da interface pública. Execute. **Deve falhar (RED).** Se passar, o teste não está testando o que você pensa — corrija o teste antes de escrever código.

Depois escreva o código mínimo para passar. "Mínimo" significa: se `return 42` faz passar, é `return 42`. Você generaliza no próximo ciclo. Execute. **Deve passar (GREEN).**

Isso prova que o caminho ponta a ponta funciona — harness de teste, imports, wiring, build. Tudo a partir daqui é incremental.

### Passo 3: Loop red-green

Pegue o próximo comportamento. Escreva um teste que o capture. Execute — RED. Escreva o código mínimo que passa sem quebrar os testes anteriores. Execute — GREEN.

**Como escolher o próximo comportamento:**
- Alterne entre variante do happy path e edge case — não faça todos os happy paths e depois todos os edges
- Pare de adicionar happy paths quando eles pararem de revelar código novo
- Se o próximo teste não exigir código novo, você chegou ao fim da fatia — pule para o Passo 4

**Como escrever o teste:**
- Uma asserção por conceito (múltiplos `expect` que descrevem um comportamento são ok)
- Sem mock de partes internas. Mock apenas em fronteiras de sistema (rede, filesystem, relógio)
- O nome do teste lê-se como frase: "rejeita requisições sem header de autenticação"

**Como escrever o código:**
- Mínimo para passar. Se há três casos e dois não estão testados, implemente só o que está sob teste
- Copy-paste é aceitável na primeira e segunda ocorrência. Extraia na terceira

### Passo 4: Refatore no VERDE

Com o comportamento capturado pelos testes, limpe. Extraia lógica duplicada. Renomeie variáveis obscuras. Aprofunde o módulo — mova responsabilidades para trás da interface até que os internos parem de vazar para os testes.

Regras:
- Cada refatoração mantém todos os testes GREEN. Rode os testes após cada pequena mudança
- Se uma refatoração exigir mudar um teste, o teste estava acoplado à implementação — ou o teste está errado, ou a interface é diferente do que você pensava
- Não refatore especulativamente. Extraia em torno de duplicação real e seams reais

### Passo 5: Feche a fatia

Quando o comportamento especificado na task estiver completamente testado e o código limpo:

1. Rode a suite completa de testes — não apenas os que você escreveu. Verifique regressões
2. Marque a task como concluída no `tasks.md` (`- [ ]` → `- [x]`)
3. Passe para a próxima task

## Integração com OpenSpec meu-fluxo-qa

```
qa-plan.md  →  cenários de teste (GIVEN/WHEN/THEN) rastreáveis
tasks.md    →  ordem de implementação
apply       →  TDD: para cada task, escreva o teste primeiro
```

O `qa-plan.md` já gera os testes que o TDD manda escrever primeiro. A skill apenas muda a ordem: **teste antes, código depois**, em vez de código-depois-testa.

<success_criteria>

- [ ] Todo comportamento que o `qa-plan.md` especifica tem um teste que o captura através da interface pública
- [ ] Todo teste foi RED antes de ser GREEN. Nenhum teste nasceu passando
- [ ] Toda refatoração aconteceu no GREEN. O código final não é o primeiro rascunho
- [ ] Suite completa de testes roda limpa — sem regressões
- [ ] Nenhum teste faz mock de helper interno ou asserção de campo privado
- [ ] Tasks marcadas como concluídas no `tasks.md` após cada ciclo TDD

</success_criteria>
