---
name: openspec-config-lint
version: "1.0.0"
description: Valida a aderência do config.yaml do OpenSpec às boas práticas da fase de planejamento. Lê o schema.yaml do fluxo para entender o contexto e audita o config.yaml linha a linha, reportando violações e sugerindo correções.
---

<objective>
Auditar o arquivo `openspec/config.yaml` de um projeto OpenSpec, verificando se
ele contém apenas o necessário para a fase de planejamento, sem ruído, sem
duplicação e sem regras de implementação.
</objective>

<assumptions>
O assistente tem acesso de leitura a `openspec/config.yaml`. Se o projeto
usa schema personalizado, o arquivo `openspec/schemas/<schema>/schema.yaml`
estará disponível. Se não houver pasta `openspec/schemas/`, trata-se do schema
padrão do OpenSpec — a auditoria ignora verificações que dependem de schema.yaml.
</assumptions>

<process>
<step n="1" goal="Ler o schema do fluxo (se existir)">
<action>Leia `openspec/config.yaml` e extraia o valor do campo `schema`.</action>

<branch condition="config.yaml tem campo schema E existe openspec/schemas/">
  <action>Leia `openspec/schemas/<schema>/schema.yaml`.</action>
  <action>Anote os artefatos que o fluxo gera (`artifacts[].id`) e a ordem
  (`artifacts[].requires`).</action>
  <action>Anote as instruções que cada artefato já contém (`artifacts[].instruction`),
  especialmente regras de git, formatação e convenções.</action>
  <note>Modo: schema personalizado. As verificações dos passos 3 e 4 usarão
  a lista de artefatos e instruções obtidas aqui.</note>
</branch>

<branch condition="config.yaml NÃO tem campo schema OU openspec/schemas/ não existe">
  <note>Modo: schema padrão do OpenSpec. Não há schema.yaml para comparar.
  A auditoria verificará apenas a qualidade do `context` e `rules` (conteúdo),
  sem cruzar com uma lista de artefatos personalizada.</note>
  <note>No modo padrão, as verificações de "rules órfãs", "rules faltantes"
  e "duplicação com instruções do schema" são desabilitadas.</note>
</branch>
</step>

<step n="2" goal="Auditar o bloco context">
<check>O `context` tem mais de 6 linhas?</check>
<violation>Contexto extenso demais. Deve conter apenas: projeto (1 frase), stack
principal (1 linha) e idioma (1 linha).</violation>

<check>O `context` contém regras de implementação?</check>
<violation>Regras de implementação não pertencem ao contexto de planejamento.
Exemplos: "Nunca quebrar o frontend estático", "use apenas migrations do Alembic",
"tipagem estática obrigatória", "JWT em cookies HttpOnly". Remova — isso é
responsabilidade do AGENTS.md.</violation>

<branch condition="modo schema personalizado">
  <check>O `context` contém regras de Git Workflow?</check>
  <violation>Regras de Git (branching, commits) já estão na instrução do artefato
  `tasks` no schema.yaml. Duplicação aqui polui proposal, design, specs e qa-plan
  com informação irrelevante.</violation>
</branch>

<branch condition="modo schema padrão">
  <check>O `context` contém regras de Git Workflow?</check>
  <violation>Regras de Git (branching, commits) são detalhes de implementação.
  O contexto de planejamento deve se limitar a domínio, stack e idioma.
  Se as regras de git forem críticas para o projeto, documente-as no AGENTS.md.</violation>
</branch>

<check>O `context` contém mensagens de debug?</check>
<violation>Mensagens como "INFORME", "Teste de Leitura", emojis ou confirmações
verbosas são artefatos de desenvolvimento. Remova.</violation>

<check>O `context` contém detalhes de segurança ou infraestrutura?</check>
<violation>Detalhes como "JWT armazenado em cookies HttpOnly, passlib com bcrypt"
ou "Docker e Docker Compose, gerenciador de pacotes uv" são granularidade
excessiva para planejamento. A stack deve ser enxuta: "FastAPI + Jinja2 +
PostgreSQL + SQLAlchemy 2.0, Docker Compose".</violation>
</step>

<step n="3" goal="Auditar o bloco rules">
<action>Se estiver no modo schema personalizado, para cada artefato listado no
schema verifique se existe uma rule correspondente.</action>

<check>Alguma rule contém checklist de verificação?</check>
<violation>A rule não deve repetir o que a skill chamada já verifica.
Exemplo incorreto:
  "execute a skill grill-me. Verifique: há ambiguidades? O escopo está
  bem delimitado? As capabilities estão granulares?"
Exemplo correto:
  "Após gerar proposal.md, execute a skill grill-me para refinar o artefato."
A regra de ouro: se a skill sumir, a rule perde o sentido — não o conteúdo.</violation>

<check>Alguma rule contém mensagens de confirmação ou debug?</check>
<violation>Padrões como "INFORME, '‼️VOCÊ SERÀ QUESTIONADO...‼️'" são ruído.
Remova.</violation>

<branch condition="modo schema personalizado">
  <check>Existem rules para artefatos que o schema não gera?</check>
  <violation>Remova rules órfãs — artefatos que não estão no schema não precisam
  de regra.</violation>

  <check>Faltam rules para artefatos que o schema gera?</check>
  <violation>Se o schema gera um artefato sem rule correspondente, o fluxo não
  terá validação pós-geração para ele. Adicione ou justifique a ausência.</violation>
</branch>

<branch condition="modo schema padrão">
  <note>Verificações de rules órfãs/faltantes ignoradas — não há schema.yaml
  para cruzar. Apenas qualidade do conteúdo das rules é auditada.</note>
</branch>
</step>

<step n="4" goal="Auditar o campo schema">
<branch condition="config.yaml NÃO tem campo schema">
  <note>Schema ausente. O OpenSpec usará o schema padrão. Se o projeto não
  tem schema personalizado, isso é esperado — nenhuma violação.</note>
</branch>

<branch condition="config.yaml tem campo schema">
  <check>O valor de `schema` corresponde a um schema existente em
  `openspec/schemas/`?</check>
  <violation>Schema "X" não encontrado em `openspec/schemas/`. Se for schema
  personalizado, verifique se a pasta foi criada. Se for o schema padrão, o
  campo `schema` é desnecessário e pode ser removido.</violation>
</branch>
</step>

<step n="5" goal="Gerar relatório e solicitar correções">
<action>Consolide todas as violações encontradas em uma tabela:</action>

```
| # | Campo | Violação | Sugestão |
|---|-------|----------|----------|
| 1 | context:L15 | Regra de implementação | Remover "Nunca quebrar o frontend..." |
| 2 | rules:proposal | Checklist duplicado | Reduzir para 1 linha |
```

<action>Se não houver violações, informe: "✅ config.yaml está aderente às boas
práticas de planejamento."</action>

<action>Se houver violações, pergunte: "Deseja que eu aplique as correções no
config.yaml?"</action>

<action>Se o usuário confirmar, edite o arquivo aplicando todas as correções.</action>
</step>
</process>

<success_criteria>
- O schema foi lido e seus artefatos e instruções foram compreendidos
- Cada linha do `context` foi justificada ou marcada para remoção
- Cada rule foi validada contra o schema correspondente
- O relatório final cobre 100% das violações encontradas
- As correções foram oferecidas e, se aceitas, aplicadas
</success_criteria>

<references>
Este skill aplica as lições documentadas em `docs/licoes-config-yaml.md`:
- Lição 1: O arquivo serve ao fluxo, não ao projeto inteiro
- Lição 2: Context deve responder "onde estou?" e "qual idioma?"
- Lição 3: Nunca duplique o que o schema já define
- Lição 4: Rules orquestram; skills executam
- Lição 5: Remova mensagens de debug antes de versionar
</references>