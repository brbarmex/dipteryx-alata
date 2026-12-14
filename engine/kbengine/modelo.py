"""Leitura dos documentos do KB."""
import json
from dataclasses import dataclass
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

RELACOES = ("justificada_por", "envolve", "regida_por", "implementada_em", "usa", "afeta")
PREFIXOS = {"principio": "PR", "termo": "GLO", "capacidade": "CAP", "regra": "RN", "guideline": "ARQ",
            "componente": "CMP", "dado": "DAD", "decisao": "ADR", "lacuna": "LAC"}
# tipo exigido no destino de cada relação
DESTINOS = {"justificada_por": {"principio"}, "envolve": {"termo"}, "regida_por": {"regra"},
            "implementada_em": {"componente"}, "usa": {"dado"}, "afeta": {"capacidade", "componente", "dado"}}


@dataclass
class Doc:
    meta: dict
    corpo: str
    caminho: Path

    @property
    def id(self) -> str:
        return self.meta.get("id", "?")

    @property
    def tipo(self) -> str:
        return self.meta.get("tipo", "?")

    @property
    def vigente(self) -> bool:
        return self.meta.get("status") == "vigente"


class Base:
    def __init__(self, raiz: Path):
        self.raiz = Path(raiz)
        self.versao = (self.raiz / "VERSION").read_text().strip()
        self.lista = [self._ler(p) for p in sorted((self.raiz / "kb").rglob("*.md"))
                      if p.name not in ("README.md", "INDICE.md")]
        self.docs = {d.id: d for d in self.lista}

    def _ler(self, caminho: Path) -> Doc:
        texto = caminho.read_text(encoding="utf-8")
        partes = texto.split("---\n", 2)
        if len(partes) != 3 or partes[0]:
            return Doc({}, texto, caminho)
        return Doc(yaml.safe_load(partes[1]) or {}, partes[2].strip(), caminho)

    def relativo(self, doc: Doc) -> str:
        return doc.caminho.relative_to(self.raiz).as_posix()

    def usos(self, id: str) -> list[dict]:
        """Caminho inverso: quem aponta para este ID."""
        return [{"id": d.id, "relacao": r, "titulo": d.meta["titulo"]}
                for d in self.lista for r in RELACOES if id in d.meta.get(r, [])]

    def validar(self) -> list[str]:
        schema = json.loads((self.raiz / "schema" / "documento.schema.json").read_text())
        validador = Draft202012Validator(schema)
        erros, vistos = [], {}
        for d in self.lista:
            onde = self.relativo(d)
            falhas = [f"{onde}: {e.message}" for e in validador.iter_errors(d.meta)]
            if falhas:
                erros += falhas
                continue
            if d.id in vistos:
                erros.append(f"{onde}: ID {d.id} repetido em {vistos[d.id]}")
            vistos[d.id] = onde
            if not d.id.startswith(PREFIXOS[d.tipo] + "-"):
                erros.append(f"{onde}: ID {d.id} não combina com o tipo {d.tipo}")
            if not d.caminho.name.startswith(d.id + "-"):
                erros.append(f"{onde}: nome do arquivo deve começar com {d.id}-")
            for relacao in RELACOES:
                for alvo in d.meta.get(relacao, []):
                    destino = self.docs.get(alvo)
                    if destino is None:
                        erros.append(f"{onde}: {relacao} aponta para ID inexistente {alvo}")
                    elif destino.tipo not in DESTINOS[relacao]:
                        erros.append(f"{onde}: {relacao} não pode apontar para {destino.tipo} ({alvo})")
                    elif d.vigente and relacao != "afeta" and not destino.vigente:
                        erros.append(f"{onde}: {relacao} aponta para {alvo}, que não está vigente")
            if "arquivo" in d.meta and not (self.raiz / "kb" / d.meta["arquivo"]).is_file():
                erros.append(f"{onde}: arquivo {d.meta['arquivo']} não existe")
        usadas = {r for d in self.lista if d.tipo == "capacidade" and d.vigente for r in d.meta.get("regida_por", [])}
        for d in self.lista:
            if d.tipo == "regra" and d.vigente and not d.meta.get("global") and d.id not in usadas:
                erros.append(f"{self.relativo(d)}: regra sem capacidade (nunca seria injetada)")
        return erros
