<!-- INSTRUÇÃO PARA A IA: 
  TDD DISCIPLINE (ver skill openspec-tdd):
  Cada task de implementação segue o ciclo red-green-refactor:
    1. Localize o cenário correspondente no qa-plan.md
    2. RED   → Escreva o teste, execute, veja FALHAR
    3. GREEN → Implemente o mínimo para passar
    4. REFACTOR → Limpe no verde, rode os testes novamente
    5. Commit → faça commit atômico com prefixo adequado
    6. Evidência Inline → ao concluir cada task:
       - Marque `- [x]` e adicione logo abaixo em blockquote:
         `> ✅ YYYY-MM-DD HH:MM — resumo do que foi feito, testes executados, decisões ou desvios`
       - Se a task não puder ser executada/bloqueada, mantenha `- [ ]` e adicione:
         `> ⚠️ YYYY-MM-DD HH:MM — [NÃO EXECUTADA / BLOQUEADA] motivo`
  Nunca implemente antes do teste. Nunca refatore no vermelho.
-->

## 1. Git Setup e Planejamento

- [ ] 1.1 Criar a branch de funcionalidade (`feat/<nome>`, `fix/<nome>` ou `chore/<nome>`)
- [ ] 1.2 Fazer commit dos artefatos de planejamento (`docs(planejamento): gerado artefatos de planejamento`)

## 2. Testes (RED → GREEN)
<!-- Escreva os testes ANTES da implementação. Cada teste deve falhar (RED) antes do código existir. -->

- [ ] 2.1 <!-- Escrever teste para o cenário: <nome do cenário do qa-plan> (RED) -->
- [ ] 2.2 <!-- Implementar código mínimo para passar o teste 2.1 (GREEN) -->
- [ ] 2.3 <!-- Commit: test(<modulo>): adiciona teste para <descrição> + feat(<modulo>): implementa <descrição> -->

- [ ] 2.4 <!-- Escrever teste para o cenário: <próximo cenário do qa-plan> (RED) -->
- [ ] 2.5 <!-- Implementar código mínimo para passar o teste 2.4 (GREEN) -->
- [ ] 2.6 <!-- Commit: test + feat -->

<!-- Repita o bloco (teste → implementação → commit) para cada cenário do qa-plan.md -->

## 3. Edge Cases e Robustez
<!-- Cenários EDGE do qa-plan.md -->

- [ ] 3.1 <!-- Escrever teste para edge case: <nome> (RED) -->
- [ ] 3.2 <!-- Implementar tratamento (GREEN) -->
- [ ] 3.3 <!-- Commit: test(<modulo>): cobre edge case <nome> + feat(<modulo>): trata <condição> -->

## 4. Refatoração (apenas no GREEN)
<!-- Suite completa verde? Agora sim: limpe duplicação, extraia helpers, melhore nomes. -->

- [ ] 4.1 Refatorar código mantendo todos os testes verdes
- [ ] 4.2 Executar suite de testes da aplicação (ex: `make test`, `cargo test`, ou equivalente)
- [ ] 4.3 Commit: `refactor(<modulo>): extrai <padrão> mantendo cobertura`

## 5. Validação Final

- [ ] 5.1 Executar rotina de linting e formatação padrão do repositório (ex: `make lint`, `npm run lint`, ou script equivalente configurado)
- [ ] 5.2 Rodar suite completa de testes uma última vez
- [ ] 5.3 Commit de ajustes finais (`style: aplica lint e formatação`)
