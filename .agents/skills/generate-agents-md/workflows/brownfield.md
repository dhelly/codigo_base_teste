<required_reading>
Leia `templates/agents-md-template.md` antes de começar — é a estrutura de saída.
</required_reading>

<process>

## Fase 1: Levantamento automático

Vasculhe o repositório para extrair o máximo sem perguntar ao usuário. A ordem importa — cada passo informa o seguinte.

### 1.1 Comandos

Procure por scripts e ferramentas de build:

```bash
# Detecta task runners e build tools
ls Makefile Justfile Taskfile.yml package.json pyproject.toml Cargo.toml go.mod 2>/dev/null

# Se Makefile existe, extrai targets com comentários
grep -B1 '^##\|^[a-zA-Z_-]*:' Makefile 2>/dev/null | head -80

# Se package.json, extrai scripts
grep -A20 '"scripts"' package.json 2>/dev/null

# Se pyproject.toml, extrai scripts e dependencies
grep -A10 '\[tool\.poetry\.scripts\]\|\[project\.scripts\]\|\[project\.optional-dependencies\]' pyproject.toml 2>/dev/null

# Ferramentas de lint/format/test
ls .eslintrc* .prettierrc* biome.json ruff.toml pyproject.toml 2>/dev/null
grep '\[tool\.ruff\]\|\[tool\.pytest\]\|\[tool\.black\]' pyproject.toml 2>/dev/null
```

**Agrupe comandos por categoria** (dev, build, test, lint, db, deploy). Priorize comandos de 1 linha. Cada comando ganha comentário inline com o que faz.

### 1.2 Stack e arquitetura

```bash
# Dependências
cat package.json 2>/dev/null | grep -E '"dependencies"|"devDependencies"' -A30
cat pyproject.toml 2>/dev/null | grep -E 'dependencies|version' -A20
cat Cargo.toml go.mod pom.xml build.gradle 2>/dev/null

# README (contexto humano)
head -50 README.md 2>/dev/null

# Arquivos de documentação
ls README.md ARCHITECTURE.md CONTRIBUTING.md docs/ 2>/dev/null

# Config de deploy
ls Dockerfile docker-compose* .github/workflows/ k8s/ helm/ 2>/dev/null
```

**Escreva 1-2 parágrafos** que respondam: o que é, para quem, stack principal. Liste decisões arquiteturais não-óbvias (SSR vs SPA, REST vs GraphQL, tipo de autenticação, padrão de persistência).

### 1.3 Layout de diretórios

```bash
# Estrutura de diretórios (2 níveis) com arquivos-chave
find . -maxdepth 3 -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/__pycache__/*' -not -path '*/venv/*' -not -path '*/.venv/*' -not -path '*/target/*' -not -path '*/dist/*' -not -path '*/build/*' | sort | head -150

# Se tiver src/, explora com mais detalhe
ls -la src/ 2>/dev/null && find src/ -maxdepth 2 -type f | head -80

# Padrão de testes
find . -name '*.test.*' -o -name '*.spec.*' -o -name 'test_*' -o -name '*_test.*' | head -30
```

**Anote cada arquivo/diretório com sua responsabilidade** em 3-8 palavras. Foque nos arquivos que um agente vai tocar com frequência.

### 1.4 Domínios

Para cada área abaixo, leia os arquivos relevantes e extraia padrões:

**Autenticação/Autorização:**
```bash
grep -rl 'auth\|login\|jwt\|session\|oauth\|token\|permission' --include='*.py' --include='*.ts' --include='*.js' --include='*.go' --include='*.rs' src/ 2>/dev/null | head -20
```

**Banco de dados:**
```bash
grep -rl 'migration\|schema\|prisma\|sqlalchemy\|sequelize\|drizzle\|knex' --include='*.py' --include='*.ts' --include='*.js' --include='*.sql' . 2>/dev/null | head -20
ls migrations/ alembic/ prisma/ drizzle/ 2>/dev/null
```

**Testes:**
```bash
head -80 tests/conftest.py conftest.py vitest.config.ts jest.config.ts 2>/dev/null
grep -r 'fixture\|mock\|stub\|test.*setup' tests/ --include='*.py' --include='*.ts' -l 2>/dev/null | head -10
```

**CI/CD:**
```bash
ls .github/workflows/ 2>/dev/null && head -40 .github/workflows/*.yml 2>/dev/null
```

**Design system (se houver):**
```bash
ls DESIGN.md .impeccable/ tailwind.config.* 2>/dev/null
grep -r 'design\|theme\|style' README.md ARCHITECTURE.md docs/ 2>/dev/null -l
```

Para cada domínio com conteúdo relevante, crie uma seção no AGENTS.MD com:
- Padrão principal em 1-2 frases
- Gotchas e "nunca faça X"
- Snippets de código se ajudarem

### 1.5 Convenções

```bash
# Conventional commits
grep -r 'conventional.commit\|commitlint\|commitizen' . 2>/dev/null -l
grep 'feat:\|fix:\|docs:\|refactor:' .git/COMMIT_EDITMSG 2>/dev/null | head -5

# Variáveis de ambiente
head -80 .env.example .env.template .env.sample 2>/dev/null
grep -r 'ENVIRONMENT\|APP_ENV\|NODE_ENV' src/config* src/settings* 2>/dev/null | head -10
```

## Fase 2: Entrevista de gaps

Após o levantamento, use **no máximo 3 perguntas** para preencher lacunas críticas. Pergunte apenas o que não conseguiu detectar:

1. "Tem algum padrão ou convenção que não ficou evidente no código e você quer documentar?"
2. "Algum domínio específico que eu deveria aprofundar mais?" (ex: filas, caching, file upload, etc.)
3. "Algum gotcha ou armadilha que um agente novo cairia e você quer deixar explícito?"

**Nunca pergunte o que já detectou.** Se detectou JWT + cookies, não pergunte "como é a autenticação?".

## Fase 3: Geração

Gere o AGENTS.md seguindo a estrutura de `templates/agents-md-template.md`. Regras:

- **Comandos primeiro** — é o que agentes mais consultam
- **Seções de domínio ordenadas por importância**, não alfabeticamente
- **Cada linha é acionável** — se não ajuda um agente a tomar decisão, corte
- **Código em blocos com linguagem** — ` ```python `, não ` ``` `
- **"Nunca faça X" é mais valioso que "faça Y"** — documente as armadilhas

## Fase 4: Validação

Antes de finalizar, verifique:

- [ ] Comandos copiáveis: cada comando funciona como está (sem placeholders)
- [ ] Diretórios corretos: `find` confirmou a estrutura
- [ ] Stack completa: frameworks principais listados
- [ ] Gotchas documentados: padrões de "nunca use X" ou "sempre use Y" capturados
- [ ] Sem filler: releia e corte qualquer frase que não ajude um agente a decidir

Salve como `AGENTS.md` na raiz do repositório.

</process>

<success_criteria>
AGENTS.md gerado contém:
- [ ] Comandos agrupados por categoria com comentários inline
- [ ] Arquitetura em 1-2 parágrafos + stack + decisões-chave
- [ ] Layout de diretórios com anotações
- [ ] Seções de domínio com padrões e gotchas (nunca/sempre)
- [ ] Convenções e configuração de ambiente (se relevante)
- [ ] Máximo de 3 perguntas feitas ao usuário
</success_criteria>
