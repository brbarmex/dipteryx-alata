---
id: RN-004
tipo: regra
titulo: Texto em maiúsculas sem especiais
status: vigente
origem: definida
norma: Campos de texto aceitam só letras maiúsculas sem acento, números e espaços; fora disso, rejeitar sem converter. Não vale para datas, CEP e documentos.
verificacao: 'Testes: JOAO passa; João, Joao e JOÃO são rejeitados.'
justificada_por: [PR-001]
---

# Texto em maiúsculas sem especiais

A rejeição é explícita para o sistema nunca alterar o que a pessoa informou. A aceitação de números e espaços é proposta.
