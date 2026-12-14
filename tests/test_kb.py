import shutil
from pathlib import Path

import pytest
import yaml

from kbengine.contexto import formatar, montar
from kbengine.indice import markdown
from kbengine.modelo import Base

RAIZ = Path(__file__).resolve().parents[1]
BASE = Base(RAIZ)
CASOS = yaml.safe_load((RAIZ / "evals" / "perguntas.yaml").read_text(encoding="utf-8"))


def copia(tmp_path):
    for nome in ("kb", "schema"):
        shutil.copytree(RAIZ / nome, tmp_path / nome)
    shutil.copy(RAIZ / "VERSION", tmp_path / "VERSION")
    return tmp_path


def editar(raiz, padrao, antes, depois):
    arquivo = next((raiz / "kb").rglob(padrao))
    texto = arquivo.read_text(encoding="utf-8")
    assert antes in texto
    arquivo.write_text(texto.replace(antes, depois), encoding="utf-8")


def test_base_valida():
    assert BASE.validar() == []


def test_indice_atualizado():
    assert (RAIZ / "kb" / "INDICE.md").read_text(encoding="utf-8") == markdown(BASE)


@pytest.mark.parametrize("caso", CASOS, ids=[c["pedido"] for c in CASOS])
def test_pedido(caso):
    pacote = montar(BASE, caso["pedido"])
    assert pacote["estado"] == caso["estado"]
    assert set(caso.get("inclui", [])) <= set(pacote["ids"])
    assert not set(caso.get("exclui", [])) & set(pacote["ids"])


def test_mesmo_pedido_mesmo_pacote():
    assert formatar(BASE, montar(BASE, "crie o cadastro de sócio")) == \
        formatar(Base(RAIZ), montar(Base(RAIZ), "crie o cadastro de sócio"))


def test_referencia_quebrada(tmp_path):
    raiz = copia(tmp_path)
    editar(raiz, "CAP-002*.md", "RN-015", "RN-999")
    assert any("inexistente RN-999" in e for e in Base(raiz).validar())


def test_regra_sem_verificacao(tmp_path):
    raiz = copia(tmp_path)
    editar(raiz, "RN-002*.md", "verificacao:", "xverificacao:")
    assert Base(raiz).validar()


def test_rascunho_nao_e_injetado(tmp_path):
    raiz = copia(tmp_path)
    editar(raiz, "LAC-001*.md", "status: vigente", "status: rascunho")
    assert "LAC-001" not in montar(Base(raiz), "crie o cadastro de sócio")["ids"]


def test_catalogo_entra_no_contexto():
    assert "ADVOGADO TRIBUTARISTA" in formatar(BASE, montar(BASE, "crie o cadastro de sócio"))
