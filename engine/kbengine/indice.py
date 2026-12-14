"""Gera o índice para pessoas (kb/INDICE.md) e o grafo para máquinas (dist/grafo.json)."""
import json

from .modelo import RELACOES, Base

GRUPOS = [("principio", "Princípios"), ("termo", "Glossário"), ("capacidade", "Capacidades"), ("regra", "Regras"),
          ("guideline", "Guidelines"), ("componente", "Componentes"), ("dado", "Dados"), ("decisao", "Decisões"),
          ("lacuna", "Lacunas")]


def markdown(base: Base) -> str:
    linhas = ["# Índice do KB", "", "> Arquivo gerado por `python -m kbengine indice`. Não edite à mão."]
    for tipo, titulo in GRUPOS:
        grupo = sorted((d for d in base.lista if d.tipo == tipo), key=lambda d: d.id)
        if not grupo:
            continue
        linhas += ["", f"## {titulo}", "", "| ID | Título | Status | Origem |", "|---|---|---|---|"]
        for d in grupo:
            caminho = d.caminho.relative_to(base.raiz / "kb").as_posix()
            linhas.append(f"| {d.id} | [{d.meta['titulo']}]({caminho}) | {d.meta['status']} | {d.meta.get('origem', '')} |")
    return "\n".join(linhas) + "\n"


def grafo(base: Base) -> str:
    nos = [{"id": d.id, "tipo": d.tipo, "titulo": d.meta["titulo"], "arquivo": base.relativo(d)} for d in base.lista]
    arestas = [{"de": d.id, "relacao": r, "para": a} for d in base.lista for r in RELACOES for a in d.meta.get(r, [])]
    return json.dumps({"versao": base.versao, "nos": nos, "arestas": arestas}, ensure_ascii=False, indent=1)
