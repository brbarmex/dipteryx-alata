---
id: RN-005
tipo: regra
titulo: CPF válido, único e protegido
status: vigente
origem: proposta
norma: O CPF é válido e único; aparece mascarado em logs e nunca em URL.
verificacao: 'Testes: dígito inválido, duplicado, busca no log e nas rotas.'
justificada_por: [PR-001]
global: true
---

# CPF válido, único e protegido

Identifica a pessoa. A consulta por CPF deve enviá-lo no corpo da requisição.
