<required_reading>
Leia `templates/agents-md-template.md` antes de começar — é a estrutura de saída.
</required_reading>

<process>

## Fase 1: Entrevista estruturada

Como não há código para analisar, faça perguntas ao usuário em 3 rodadas. Cada rodada cobre uma dimensão. Use `AskUserQuestion` com opções baseadas no que o usuário já disse.

### Rodada 1 — Stack e propósito (até 4 perguntas)

1. "Qual o propósito do projeto em 1 frase?" (ex: "API REST de catálogo de produtos", "CLI de backup", "dashboard SSR com FastAPI")
2. "Qual a stack principal?" (linguagem, framework, banco de dados)
3. "Tem Makefile, Justfile ou task runner?" Se sim, "quais os comandos principais?"
4. "Ferramentas de lint, format e test?"

### Rodada 2 — Arquitetura e domínios (até 4 perguntas)

1. "A arquitetura é SSR, SPA, REST API, GraphQL, mensageria, CLI...?"
2. "Como funciona a autenticação? (JWT, session, OAuth, none...)"
3. "Tem banco de dados? Qual padrão de acesso? (ORM, query builder, raw SQL)"
4. "Tem algum domínio não-óbvio que um agente precisa entender? (ex: wiki-links customizados, design system próprio, pipeline de deploy específico)"

### Rodada 3 — Convenções e ambiente (até 3 perguntas)

1. "Conventional commits? Algum formato específico?"
2. "Variáveis de ambiente importantes? Tem `.env.example`?"
3. "Tem CI/CD? Onde está configurado?"

## Fase 2: Geração

Monte o AGENTS.md a partir das respostas, seguindo `templates/agents-md-template.md`.

**Para comandos:** peça ao usuário para especificar exatamente o comando e o que ele faz. Formate como:

```bash
make comando              # O que faz
uv run pytest             # Roda todos os testes
```

**Para arquitetura:** sintetize as respostas em 1-2 parágrafos. Liste decisões-chave como bullets. Exemplo:

> This is a **REST API** for managing product catalogs, built for internal use by the operations team.
>
> **Stack**: Python 3.13, FastAPI, PostgreSQL, SQLAlchemy 2.0 (async), Alembic.
>
> **Key architecture decisions:**
> - Async throughout — all endpoints use `async def`, all DB queries are async
> - JWT auth with HttpOnly cookies, not Bearer tokens in headers

**Para layout de diretórios:** peça ao usuário a estrutura esperada ou use um scaffold padrão da stack escolhida. Anote com responsabilidades.

**Para domínios:** cada resposta da rodada 2 vira uma seção se tiver substância. Padrão:

```
## Authentication

JWT-based with HttpOnly cookies. Two dependency functions in `src/core/auth.py`:
- `get_current_user` — required auth; raises 401
- `get_optional_current_user` — optional auth; returns `User | None`

Passwords hashed with bcrypt. Tokens created with python-jose.
```

**Para convenções:** compile as respostas da rodada 3.

## Fase 3: Validação

Revise com o usuário antes de salvar:

1. Mostre os comandos — "Esses comandos estão corretos?"
2. Mostre a seção de arquitetura — "A descrição está precisa?"
3. Pergunte — "Tem algum gotcha que eu não capturei?"

Após aprovação, salve como `AGENTS.md` na raiz do repositório.

</process>

<success_criteria>
AGENTS.md gerado contém:
- [ ] Comandos especificados pelo usuário, agrupados por categoria
- [ ] Arquitetura descrita em 1-2 parágrafos + stack + decisões-chave
- [ ] Layout de diretórios esperado (scaffold ou especificado)
- [ ] Seções de domínio conforme respostas da rodada 2
- [ ] Convenções e configuração de ambiente conforme rodada 3
- [ ] Revisado e aprovado pelo usuário antes de salvar
</success_criteria>
