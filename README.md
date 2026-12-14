# dipteryx-alata

Base de conhecimento (KB) do **Clube Baru**, um clube societário exclusivo (domínio fictício).
Guarda o que o sistema do clube precisa obedecer: regras de negócio, termos, arquitetura, decisões e dúvidas em aberto.
O sistema e a infraestrutura ficam em outro repositório, que consome uma versão fixa deste KB.

## Por onde começar

| Quero | Vá para |
|---|---|
| Entender o negócio | [Sócio](kb/dominio/socio/README.md), [Cota](kb/dominio/cota/README.md), [Fila](kb/dominio/fila/README.md), [Venda](kb/dominio/venda/README.md) |
| Achar um item pelo ID | [Índice](kb/INDICE.md) |
| Ver os limites por profissão | [Catálogo](kb/catalogos/profissoes.yaml) |
| Ver o que ainda falta decidir | [Lacunas](kb/lacunas/) |
| Editar o KB | [AGENTS.md](AGENTS.md) |

## Como as peças se ligam

```text
pedido ─► CAPACIDADE ─► regras ─► princípio
              ├──────► termos
              ├──────► componentes
              └──────► dados ─► catálogo
LACUNA ─► afeta a capacidade
```

## Usar

```bash
pip install -r requirements.txt
export PYTHONPATH=engine
python -m kbengine contexto "crie o cadastro de sócio"   # pacote a injetar
python -m kbengine usos RN-008                           # quem depende da regra
python -m kbengine validar
```

O comando `contexto` sai com código `0` (OK) ou `2` (bloqueado ou não coberto), para uso em hooks.

### Pelo container

Depois do primeiro merge na `main`, a imagem é publicada no GitHub Container Registry:

```bash
docker run --rm ghcr.io/brbarmex/dipteryx-alata:0.1.0 contexto "crie o cadastro de sócio"
docker run --rm -i ghcr.io/brbarmex/dipteryx-alata:0.1.0        # servidor MCP (stdio)
```

Ferramentas MCP: `contexto`, `obter`, `usos` e `versao`.

## Mudar uma regra

Pull request, revisão do dono (CODEOWNERS), nova `VERSION` e merge. O projeto consumidor atualiza a versão que usa.
Regra obrigatória criada, alterada ou removida é versão maior (a partir da 1.0.0); documento ou recomendação nova, menor; redação, patch.

## Limites atuais

- O motor reconhece a capacidade por **nomes e sinônimos**. Um pedido sem eles volta como `NAO_COBERTO`.
- O bloqueio automático cobre só exclusão (RN-014). Outros conflitos dependem de o agente ler as regras injetadas
  e dos testes no repositório do sistema.
- Itens com origem `proposta` foram sugeridos na modelagem e precisam ser confirmados.
