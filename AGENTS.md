# Como um agente usa e edita este KB

## Ler
1. Rode `PYTHONPATH=engine python -m kbengine contexto "<pedido>"` (ou a ferramenta MCP `contexto`).
2. Se o estado não for OK, não implemente: cite o motivo e pergunte.
3. Cite os IDs que você atendeu. Não presuma a resposta de uma lacuna.

## Editar
- Um arquivo por conhecimento, com nome `ID-titulo.md` e o formato de `schema/documento.schema.json`.
- ID nunca muda nem é reaproveitado. Item substituído vira `status: obsoleta`.
- `norma` é a frase curta injetada no prompt; o corpo explica para pessoas.
- Relação se escreve uma vez (na capacidade, na lacuna ou na decisão). O inverso sai de `kbengine usos`.
- Regra precisa de `verificacao` e de uma capacidade que a use, ou `global: true`.
- Antes do commit: `python -m kbengine indice`, `python -m kbengine validar` e `pytest`.
- Mudança de regra exige nova `VERSION` e linha no `CHANGELOG.md`.
- Não altere uma regra só para fazer um pedido passar. Quem decide é o dono, no pull request.
