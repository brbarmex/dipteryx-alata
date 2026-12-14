# Índice do KB

> Arquivo gerado por `python -m kbengine indice`. Não edite à mão.

## Princípios

| ID | Título | Status | Origem |
|---|---|---|---|
| PR-001 | [Exclusividade](fundamentos/principios/PR-001-exclusividade.md) | vigente | definida |

## Glossário

| ID | Título | Status | Origem |
|---|---|---|---|
| GLO-001 | [Sócio](fundamentos/glossario/GLO-001-socio.md) | vigente | definida |
| GLO-002 | [Cota](fundamentos/glossario/GLO-002-cota.md) | vigente | definida |
| GLO-003 | [Profissão](fundamentos/glossario/GLO-003-profissao.md) | vigente | definida |
| GLO-004 | [Fila de espera](fundamentos/glossario/GLO-004-fila-de-espera.md) | vigente | definida |
| GLO-005 | [Venda de cota](fundamentos/glossario/GLO-005-venda-de-cota.md) | vigente | definida |
| GLO-006 | [Analista](fundamentos/glossario/GLO-006-analista.md) | vigente | definida |
| GLO-007 | [Comitê de Conselheiros](fundamentos/glossario/GLO-007-comite-de-conselheiros.md) | vigente | definida |

## Capacidades

| ID | Título | Status | Origem |
|---|---|---|---|
| CAP-001 | [Cadastrar sócio](dominio/socio/capacidades/CAP-001-cadastrar-socio.md) | vigente |  |
| CAP-002 | [Consultar sócio](dominio/socio/capacidades/CAP-002-consultar-socio.md) | vigente |  |
| CAP-003 | [Atualizar sócio](dominio/socio/capacidades/CAP-003-atualizar-socio.md) | vigente |  |
| CAP-004 | [Aprovar cadastro](dominio/socio/capacidades/CAP-004-aprovar-cadastro.md) | vigente |  |
| CAP-005 | [Gerir fila de espera](dominio/fila/capacidades/CAP-005-gerir-fila-de-espera.md) | vigente |  |
| CAP-006 | [Cobrar mensalidade](dominio/cota/capacidades/CAP-006-cobrar-mensalidade.md) | vigente |  |
| CAP-007 | [Titular cota](dominio/cota/capacidades/CAP-007-titular-cota.md) | vigente |  |
| CAP-008 | [Vender cota](dominio/venda/capacidades/CAP-008-vender-cota.md) | vigente |  |

## Regras

| ID | Título | Status | Origem |
|---|---|---|---|
| RN-001 | [Somente pessoa física](dominio/socio/regras/RN-001-somente-pessoa-fisica.md) | vigente | definida |
| RN-002 | [Maioridade](dominio/socio/regras/RN-002-maioridade.md) | vigente | definida |
| RN-003 | [CEP da capital paulista](dominio/socio/regras/RN-003-cep-da-capital-paulista.md) | vigente | proposta |
| RN-004 | [Texto em maiúsculas sem especiais](dominio/socio/regras/RN-004-texto-em-maiusculas-sem-especiais.md) | vigente | definida |
| RN-005 | [CPF válido, único e protegido](dominio/socio/regras/RN-005-cpf-valido-unico-e-protegido.md) | vigente | proposta |
| RN-006 | [Vínculo CLT ou PJ](dominio/socio/regras/RN-006-vinculo-clt-ou-pj.md) | vigente | definida |
| RN-007 | [PJ com CNPJ próprio](dominio/socio/regras/RN-007-pj-com-cnpj-proprio.md) | vigente | definida |
| RN-008 | [Profissão e limite de cotas](dominio/socio/regras/RN-008-profissao-e-limite-de-cotas.md) | vigente | definida |
| RN-009 | [Especialidade consome a profissão](dominio/socio/regras/RN-009-especialidade-consome-a-profissao.md) | vigente | definida |
| RN-010 | [Aprovação do analista](dominio/socio/regras/RN-010-aprovacao-do-analista.md) | vigente | definida |
| RN-011 | [Reprovação sem fila](dominio/socio/regras/RN-011-reprovacao-sem-fila.md) | vigente | definida |
| RN-012 | [Privacidade de dados](dominio/socio/regras/RN-012-privacidade-de-dados.md) | vigente | proposta |
| RN-013 | [Histórico imutável](dominio/socio/regras/RN-013-historico-imutavel.md) | vigente | definida |
| RN-014 | [Sem exclusão](dominio/socio/regras/RN-014-sem-exclusao.md) | vigente | definida |
| RN-015 | [Consulta por código ou CPF](dominio/socio/regras/RN-015-consulta-por-codigo-ou-cpf.md) | vigente | definida |
| RN-016 | [Retorno da consulta por CPF](dominio/socio/regras/RN-016-retorno-da-consulta-por-cpf.md) | vigente | definida |
| RN-017 | [Retorno da consulta por código](dominio/socio/regras/RN-017-retorno-da-consulta-por-codigo.md) | vigente | definida |
| RN-020 | [Mensalidade](dominio/cota/regras/RN-020-mensalidade.md) | vigente | definida |
| RN-021 | [Inadimplência](dominio/cota/regras/RN-021-inadimplencia.md) | vigente | definida |
| RN-022 | [Titulação](dominio/cota/regras/RN-022-titulacao.md) | vigente | definida |
| RN-023 | [Limite de cotas por pessoa](dominio/cota/regras/RN-023-limite-de-cotas-por-pessoa.md) | vigente | definida |
| RN-024 | [Comprador herda o valor pago](dominio/cota/regras/RN-024-comprador-herda-o-valor-pago.md) | vigente | definida |
| RN-040 | [Entrada na fila](dominio/fila/regras/RN-040-entrada-na-fila.md) | vigente | definida |
| RN-041 | [Ordem da fila](dominio/fila/regras/RN-041-ordem-da-fila.md) | vigente | proposta |
| RN-042 | [Abertura de vaga](dominio/fila/regras/RN-042-abertura-de-vaga.md) | vigente | definida |
| RN-043 | [Revalidação ao chamar](dominio/fila/regras/RN-043-revalidacao-ao-chamar.md) | vigente | proposta |
| RN-044 | [Etapa 1 cem primeiros](dominio/venda/regras/RN-044-etapa-1-cem-primeiros.md) | vigente | definida |
| RN-045 | [Etapa 2 fila toda](dominio/venda/regras/RN-045-etapa-2-fila-toda.md) | vigente | definida |
| RN-046 | [Etapa 3 titulares](dominio/venda/regras/RN-046-etapa-3-titulares.md) | vigente | definida |
| RN-047 | [Etapa 4 externos](dominio/venda/regras/RN-047-etapa-4-externos.md) | vigente | definida |
| RN-048 | [Prazo por etapa](dominio/venda/regras/RN-048-prazo-por-etapa.md) | vigente | definida |
| RN-049 | [Etapas valem para toda venda](dominio/venda/regras/RN-049-etapas-valem-para-toda-venda.md) | vigente | definida |
| RN-050 | [Teto de preço](dominio/venda/regras/RN-050-teto-de-preco.md) | vigente | definida |
| RN-051 | [Redução de preço reinicia a oferta](dominio/venda/regras/RN-051-reducao-de-preco-reinicia-a-oferta.md) | vigente | proposta |
| RN-052 | [Comprador cumpre os critérios](dominio/venda/regras/RN-052-comprador-cumpre-os-criterios.md) | vigente | proposta |

## Guidelines

| ID | Título | Status | Origem |
|---|---|---|---|
| ARQ-001 | [Estrutura do sistema](arquitetura/guidelines/ARQ-001-estrutura-do-sistema.md) | vigente | proposta |

## Componentes

| ID | Título | Status | Origem |
|---|---|---|---|
| CMP-001 | [Endpoints](arquitetura/componentes/CMP-001-endpoints.md) | vigente | proposta |
| CMP-002 | [Regras](arquitetura/componentes/CMP-002-regras.md) | vigente | proposta |
| CMP-003 | [Dados](arquitetura/componentes/CMP-003-dados.md) | vigente | proposta |

## Dados

| ID | Título | Status | Origem |
|---|---|---|---|
| DAD-001 | [Dados do sócio](arquitetura/dados/DAD-001-dados-do-socio.md) | vigente | proposta |
| DAD-002 | [Dados da cota](arquitetura/dados/DAD-002-dados-da-cota.md) | vigente | proposta |
| DAD-003 | [Catálogo de profissões](arquitetura/dados/DAD-003-catalogo-de-profissoes.md) | vigente | proposta |

## Decisões

| ID | Título | Status | Origem |
|---|---|---|---|
| ADR-001 | [Minimal API em vez de MVC](decisoes/ADR-001-minimal-api-em-vez-de-mvc.md) | vigente | proposta |
| ADR-002 | [Sócio e cota são entidades separadas](decisoes/ADR-002-socio-e-cota-sao-entidades-separadas.md) | vigente | definida |

## Lacunas

| ID | Título | Status | Origem |
|---|---|---|---|
| LAC-001 | [Entrada direta como titular](lacunas/LAC-001-entrada-direta-como-titular.md) | vigente |  |
| LAC-002 | [Prazo do chamado na fila](lacunas/LAC-002-prazo-do-chamado-na-fila.md) | vigente |  |
| LAC-003 | [Compensação e feriados no vencimento](lacunas/LAC-003-compensacao-e-feriados-no-vencimento.md) | vigente |  |
| LAC-004 | [Contagem do prazo de venda](lacunas/LAC-004-contagem-do-prazo-de-venda.md) | vigente |  |
| LAC-005 | [Venda sem comprador](lacunas/LAC-005-venda-sem-comprador.md) | vigente |  |
| LAC-006 | [Mudança de profissão ou CEP](lacunas/LAC-006-mudanca-de-profissao-ou-cep.md) | vigente |  |
