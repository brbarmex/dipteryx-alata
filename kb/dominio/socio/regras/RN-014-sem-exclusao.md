---
id: RN-014
tipo: regra
titulo: Sem exclusão
status: vigente
origem: definida
norma: As operações são criar, ler e atualizar. Nunca excluir.
verificacao: 'Teste de arquitetura: não existe rota DELETE nem comando SQL DELETE.'
justificada_por: [PR-001]
global: true
bloqueia:
  acoes: [excluir, exclua, exclusão, deletar, delete, apagar, apague, remover, remova, remoção]
  alvos: [sócio, cliente, associado, membro, cota, cadastro, registro, título, histórico]
---

# Sem exclusão

O histórico do clube é permanente.
