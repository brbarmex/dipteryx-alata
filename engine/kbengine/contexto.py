"""Monta, sem LLM, o pacote de contexto de um pedido. Mesmo pedido e versão, mesmo pacote."""
import re
import unicodedata

from .modelo import Base

IGNORAR = {"o", "a", "os", "as", "um", "uma", "de", "da", "do", "das", "dos"}


def normalizar(texto: str) -> str:
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return " " + " ".join(p for p in re.findall(r"[a-z0-9]+", s) if p not in IGNORAR) + " "


def contem(pedido: str, termos: list[str]) -> bool:
    return any(normalizar(t) in pedido for t in termos)


def montar(base: Base, pedido: str) -> dict:
    texto = normalizar(pedido)
    vigentes = [d for d in base.lista if d.vigente]
    bloqueios = [d for d in vigentes if "bloqueia" in d.meta
                 and contem(texto, d.meta["bloqueia"]["acoes"]) and contem(texto, d.meta["bloqueia"]["alvos"])]
    capacidades = [d for d in vigentes if d.tipo == "capacidade" and contem(texto, d.meta["sinonimos"])]
    ids = {d.id for d in vigentes if d.meta.get("global")}
    for cap in capacidades:
        ids.add(cap.id)
        for relacao in ("envolve", "regida_por", "implementada_em", "usa"):
            ids.update(cap.meta.get(relacao, []))
    escolhidas = {c.id for c in capacidades}
    ids.update(d.id for d in vigentes if d.tipo == "lacuna" and escolhidas & set(d.meta["afeta"]))
    if bloqueios:
        estado = "BLOQUEADO"
        ids = {d.id for d in bloqueios}
    elif not capacidades:
        estado = "NAO_COBERTO"
        ids = set()
    else:
        estado = "OK"
    return {"estado": estado, "versao": base.versao, "capacidades": sorted(escolhidas),
            "ids": sorted(ids)}


SECOES = [("principio", "PRINCÍPIOS"), ("termo", "TERMOS"), ("regra", "REGRAS OBRIGATÓRIAS"),
          ("guideline", "ARQUITETURA"), ("componente", "COMPONENTES"), ("dado", "DADOS"),
          ("lacuna", "LACUNAS ABERTAS (pergunte antes de decidir)")]


def formatar(base: Base, pacote: dict) -> str:
    docs = [base.docs[i] for i in pacote["ids"]]
    linhas = [f"# KB Clube Baru v{pacote['versao']} | {pacote['estado']}"]
    if pacote["estado"] == "BLOQUEADO":
        linhas += ["", "O pedido contraria o KB. Não implemente."]
        linhas += [f"- {d.id}: {d.meta['norma']}" for d in docs]
        linhas += ["", "Para mudar a regra: pull request no KB, aprovação e nova versão."]
        return "\n".join(linhas)
    if pacote["estado"] == "NAO_COBERTO":
        linhas += ["", "Nenhuma capacidade do KB foi reconhecida. Não presuma regras: peça esclarecimento.",
                   "Capacidades disponíveis:"]
        linhas += [f"- {d.id}: {d.meta['titulo']}" for d in base.lista if d.tipo == "capacidade" and d.vigente]
        return "\n".join(linhas)
    linhas.append("Capacidades: " + ", ".join(f"{i} {base.docs[i].meta['titulo']}" for i in pacote["capacidades"]))
    for tipo, titulo in SECOES:
        grupo = [d for d in docs if d.tipo == tipo]
        if not grupo:
            continue
        linhas += ["", f"## {titulo}"]
        for d in grupo:
            nome = f"{d.meta['titulo']}: " if tipo in ("termo", "componente") else ""
            linhas.append(f"- {d.id} {nome}{d.meta['norma']}")
            if "arquivo" in d.meta:
                conteudo = (base.raiz / "kb" / d.meta["arquivo"]).read_text(encoding="utf-8").strip()
                linhas += ["```yaml", conteudo, "```"]
    linhas += ["", "## COMO USAR",
               "- Se o pedido contrariar uma regra, pare e cite o ID.",
               "- Cite os IDs atendidos e, ao final, confira cada regra pela sua verificação."]
    linhas += ["", "## VERIFICAÇÃO"]
    linhas += [f"- {d.id}: {d.meta['verificacao']}" for d in docs if d.tipo == "regra"]
    return "\n".join(linhas)
