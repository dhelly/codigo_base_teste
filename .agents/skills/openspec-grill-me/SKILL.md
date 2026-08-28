---
name: openspec-grill-me
version: "1.0.1"
based_on: https://github.com/gsd-build/gsd-2/blob/main/src/resources/skills/grill-me/SKILL.md
description: Entrevista sequencial implacável que testa sob estresse qualquer artefato OpenSpec (proposal, specs, design, qa-plan) até que todos os ramos de decisão estejam resolvidos. Use quando o usuário quiser "me sabatina", "testa o plano", "interroga meu design", "resolve a árvore de decisão" ou sempre que um artefato parecer vago, subespecificado ou carregar dependências ocultas que precisam emergir antes da próxima fase. Feito para o pipeline SDD meu-fluxo-qa — sabatine cedo, capture ambiguidade antes das tasks.
---

<objective>
Entrevistar o usuário uma pergunta por vez até que cada ramo material da árvore de decisão esteja resolvido e ambos compartilhem um único modelo mental do artefato sob revisão. A saída não é um documento — é alinhamento. Exponha suposições ocultas, elimine linguagem vaga e percorra as dependências entre decisões em vez de perguntar tudo em paralelo.
</objective>

<context>
Esta skill testa sob estresse artefatos do pipeline OpenSpec `meu-fluxo-qa`: **proposal → specs → design → qa-plan → tasks**. Pode mirar qualquer um desses artefatos — escolha o que precisa de interrogação.

O pipeline se constrói da esquerda para a direita. Ambiguidade num artefato inicial se acumula nos seguintes:
- **proposal** (`proposal.md`) — "porquê" obscuro ou capabilities desalinhadas → specs vagam
- **specs** (`specs/<capability>/spec.md`) — cenários não testáveis → QA plan vira adivinhação
- **design** (`design.md`) — trade-offs não decididos → tasks viram lista de desejos sem ordem
- **qa-plan** (`qa-plan.md`) — edge cases ausentes → bugs vão para produção

Use esta skill quando:
- O usuário pedir para ser sabatinado, testado sob estresse ou interrogado sobre um artefato
- Um artefato parece uma lista de happy paths sem modos de falha
- Duas ou mais seções dependem implicitamente de uma escolha ainda não decidida
- O usuário disser "acho que" ou "provavelmente" sobre algo que vai definir o design
- Um QA plan tiver traces ambíguos ou edge cases não cobertos
- Antes de arquivar uma mudança — sabatine a proposal e o design juntos para confirmar alinhamento
</context>

<core_principle>
**UMA PERGUNTA POR VEZ.** Perguntas em paralelo destroem a ordem de dependência — a resposta da Q2 muitas vezes depende da resposta da Q1, e perguntar ambas de uma vez força o usuário a raciocinar sobre um espaço combinatório em vez de uma única bifurcação. Pergunte, espere, absorva, pergunte a próxima.

**RECOMENDE UMA RESPOSTA.** Toda pergunta vem com sua recomendação e uma justificativa de uma frase. O trabalho do usuário é confirmar, substituir ou redirecionar — não gerar respostas do zero.

**CODEBASE ANTES DA PERGUNTA.** Se a resposta já existe no repo — uma convenção, um padrão existente, uma decisão anterior, as regras do AGENTS.md — encontre e cite em vez de perguntar. Verifique o diretório de código-fonte do projeto em busca de convenções, padrões existentes e definições de domínio antes de perguntar "como devemos fazer X."
</core_principle>

<process>

## Passo 1: Identifique o artefato alvo e mapeie a árvore de decisão

Antes de perguntar qualquer coisa:
1. Leia os artefatos da mudança atual: `openspec/changes/<nome>/proposal.md`, `design.md`, `qa-plan.md`, `tasks.md` e todos os `specs/**/*.md`.
2. Leia o `AGENTS.md` para regras de projeto que restrinjam o espaço de decisão.
3. Leia o código-fonte relevante no diretório do projeto — convenções, padrões existentes, definições de domínio.
4. Monte uma lista privada de cada decisão em aberto, em ordem de dependência. Não mostre essa lista — é só para você.

## Passo 2: Faça a Pergunta 1

Escolha a decisão raiz — aquela da qual a maioria das outras decisões depende. Formato:

```text
**Q1:** <pergunta precisa>.

**Recomendação:** <sua escolha>, porque <uma frase>.

**Alternativas:**
- **A:** <nome> — <breve descrição de quando faz sentido>
- **B:** <nome> — <breve descrição de quando faz sentido>
```

Pare. Aguarde a resposta.

## Passo 3: Absorva e ramifique

Receba a resposta. Se ela eliminar ramos da árvore, risque-os do seu mapa privado. Se abrir novos ramos, adicione-os. Não avance para a Q2 até que a resposta atual tenha sido integrada. Se a resposta for ambígua, faça uma única pergunta de esclarecimento — não três.

## Passo 4: Continue até a árvore estar fechada

Repita Q2, Q3, … em ordem de dependência. Cada pergunta segue o mesmo formato (pergunta, recomendação, alternativas). Pare no fim natural da árvore de decisão, não num número redondo.

Pare a entrevista quando:
- Toda decisão restante em aberto estiver delegada por escolha explícita do usuário ("decidir no momento da implementação") ou fora de escopo
- O usuário disser para parar
- Não houver mais nada em que a resposta mudaria materialmente o artefato

## Passo 5: Apresente o sumário e encaminhe ao `/opsx:update`

Ao final da entrevista, apresente um sumário compacto do que foi resolvido:

```text
### Decisões resolvidas

| # | Decisão | Resolução | Impacta |
|---|---------|-----------|---------|
| 1 | <tópico> | <decisão tomada> | proposal, design |
| 2 | <tópico> | <decisão tomada> | specs/auth |
| ... | ... | ... | ... |
```

Em seguida, **instrua o usuário a chamar `/opsx:update`** para incorporar essas decisões aos artefatos. Exemplo:

> As decisões estão resolvidas. Agora chame **`/opsx:update`** para aplicar essas resoluções aos artefatos — ele vai ler o que já existe, incorporar cada decisão e garantir que proposal, specs, design e qa-plan fiquem coerentes entre si.

**Por que `/opsx:update` e não editar aqui mesmo?**
- O grill-me resolve decisões; o `/opsx:update` aplica-as nos artefatos.
- O `/opsx:update` lê o schema ativo, respeita `artifactPaths`, e reconcilia todos os artefatos entre si.
- Editar um artefato isolado fora desse fluxo quebra a coerência que o update-change garante.

**Nunca** edite os artefatos diretamente durante o grill-me. A saída do grill-me é alinhamento + encaminhamento.

</process>

<gatilhos_por_artefato>

## Sabatinando uma proposal

Foco: o "porquê" está claro e o escopo está delimitado?
- Que problema isso realmente resolve, e para quem?
- As capabilities estão granulares o suficiente? Uma capability chamada "backend" precisa ser dividida.
- Quais specs existentes isso toca? Modified vs New está classificado corretamente?
- O que está explicitamente fora de escopo? Falta de Non-Goals = scope creep depois.
- A seção Impact nomeia arquivos/módulos reais ou está vaga?

## Sabatinando specs

Foco: os requisitos são testáveis, inequívocos e completos?
- Todo requisito tem pelo menos um cenário com WHEN/THEN?
- Os cenários estão usando exatamente `#### Scenario:` (4 hashtags)? 3 hashtags falham silenciosamente.
- Requisitos MODIFIED: o bloco original INTEIRO foi copiado? Cópias parciais perdem detalhes no archive.
- Há cenários ausentes — caminhos de erro, estados vazios, acesso concorrente?
- Algum requisito contradiz outro entre capabilities diferentes?

## Sabatinando um design

Foco: as decisões técnicas estão justificadas e os riscos estão expostos?
- Para cada decisão: por que X em vez de Y? Se só uma opção está listada, não é uma decisão, é uma preferência.
- O design toca em auth, modelo de dados ou APIs externas? Essas áreas precisam de decisões explícitas.
- Há plano de migração para mudanças de schema? Se o AGENTS.md especificar uma ferramenta de migração obrigatória, verifique se o design a contempla.
- Ainda há Open Questions não respondidas? Elas vão bloquear as tasks.
- O design respeita as restrições declaradas no AGENTS.md do projeto?

## Sabatinando um qa-plan

Foco: os testes rastreiam as specs e os edge cases estão cobertos?
- Todo `### Test:` tem uma linha `**Traces**:` vinculando a um cenário de spec específico?
- Os edge cases são substanciais (SQL injection, entrada vazia, acesso concorrente) ou triviais?
- Há **Review Notes** sinalizando cenários de spec ambíguos ou não testáveis?
- Os Integration Points cobrem interações entre capabilities?
- Testes CRITICAL estão no happy path e testes EDGE estão em condições de contorno?

</gatilhos_por_artefato>

<anti_padroes>

- **Perguntas em paralelo:** "Qual o schema? E a API? E o modelo de auth?" — pergunte uma.
- **Condução por sim/não:** "Devemos usar X?" em vez de "Entre X e Y, qual se encaixa — dada a restrição Z?"
- **Perguntas sem recomendação:** força o usuário a gerar do zero; você tem mais contexto do que imagina.
- **Perguntar o que o código já responde:** verifique o diretório de código-fonte e o `AGENTS.md` primeiro.
- **Sabatinar além do horizonte útil:** se a próxima pergunta for sobre detalhe de implementação no nível de task, pare.
- **Sabatinar o artefato errado:** não faça perguntas de design durante uma revisão de spec, nem perguntas de spec durante revisão de design. Fique na pista do artefato.

</anti_padroes>

<criterios_de_sucesso>

- [ ] Toda decisão com impacto transversal tem uma resposta.
- [ ] Nenhum "provavelmente", "acho que" ou "a gente resolve depois" permanece em decisões estruturais.
- [ ] O usuário confirmou a forma do artefato como um todo, não apenas cada resposta individual.
- [ ] Sumário de decisões resolvidas foi apresentado em formato tabular (decisão → resolução → artefatos impactados).
- [ ] O usuário foi instruído a chamar `/opsx:update` para aplicar as decisões aos artefatos.
- [ ] Nenhum artefato foi editado diretamente — a fronteira grill-me/update-change foi respeitada.
- [ ] A próxima fase do pipeline tem o que precisa — proposals ambíguas não chegam às specs, specs não testáveis não chegam ao QA, designs indecisos não chegam às tasks.

</criterios_de_sucesso>
