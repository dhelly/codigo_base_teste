---
name: generate-agents-md
version: "1.0.0"
description: Gera arquivos AGENTS.MD com a qualidade e densidade do padrão CLAUDE.md — comandos, arquitetura, layout de diretórios, padrões por domínio e convenções. Para projetos brownfield (analisa o código existente) ou greenfield (entrevista o usuário). Use quando o usuário pedir "cria AGENTS.MD", "gera agents.md", "documenta o projeto para IA", ou "cria arquivo de contexto para coding agents".
---

<essential_principles>
Este skill gera AGENTS.MD no padrão CLAUDE.md: um arquivo denso, prático e organizado por domínio que orienta coding agents (Claude Code, Cursor, Copilot, etc.) a trabalhar corretamente no repositório.

**O que torna um AGENTS.MD bom (padrão CLAUDE.md):**
- Comandos copy-pasteáveis organizados por categoria com comentários inline
- Resumo de arquitetura: 1-2 parágrafos + stack + decisões-chave
- Layout de diretórios com anotações por arquivo
- Seções por domínio (auth, db, templates, design system, testes, etc.) com padrões, gotchas e "faça/não faça"
- Convenções (commits, env config, etc.)
- Zero filler — cada linha é acionável

**Regra de ouro:** o AGENTS.MD deve ser tão bom que um agente novo consiga começar a contribuir sem ler mais nada.
</essential_principles>

<intake>
O projeto já tem código (brownfield) ou é um projeto novo sem código ainda (greenfield)?
</intake>

<routing>
- **Projeto com código existente** → workflows/brownfield.md (analisa código, detecta padrões, entrevista gaps)
- **Projeto novo, sem código** → workflows/greenfield.md (entrevista completa para levantar stack, comandos e convenções)
</routing>

<template_index>
O template de saída está em `templates/agents-md-template.md`. Ambos os workflows usam este template como estrutura base. Leia-o antes de gerar.
</template_index>

<success_criteria>
AGENTS.MD gerado é:
- [ ] Auto-contido: um agente novo consegue trabalhar só com ele
- [ ] Denso: zero filler, cada linha é acionável
- [ ] Correto: comandos testados (brownfield) ou validados com usuário (greenfield)
- [ ] Organizado por domínio: comandos → arquitetura → layout → domínios → convenções
- [ ] Salvo como `AGENTS.md` na raiz do projeto
</success_criteria>
