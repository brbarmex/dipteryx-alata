import argparse
import os
import sys
from pathlib import Path

from .contexto import formatar, montar
from .indice import grafo, markdown
from .modelo import Base


def main() -> int:
    p = argparse.ArgumentParser(prog="kbengine")
    p.add_argument("--raiz", default=os.getenv("KB_ROOT", "."))
    sub = p.add_subparsers(dest="comando", required=True)
    sub.add_parser("validar")
    i = sub.add_parser("indice")
    i.add_argument("--conferir", action="store_true", help="falha se o índice estiver desatualizado")
    c = sub.add_parser("contexto")
    c.add_argument("pedido")
    u = sub.add_parser("usos")
    u.add_argument("id")
    sub.add_parser("serve")
    args = p.parse_args()

    base = Base(Path(args.raiz))
    erros = base.validar()
    if erros:
        print("\n".join(erros), file=sys.stderr)
        return 1
    if args.comando == "validar":
        print(f"OK: {len(base.lista)} documentos, versão {base.versao}")
    elif args.comando == "indice":
        destino = base.raiz / "kb" / "INDICE.md"
        novo = markdown(base)
        if args.conferir:
            if not destino.is_file() or destino.read_text(encoding="utf-8") != novo:
                print("kb/INDICE.md desatualizado: rode `python -m kbengine indice`", file=sys.stderr)
                return 1
        else:
            destino.write_text(novo, encoding="utf-8")
            (base.raiz / "dist").mkdir(exist_ok=True)
            (base.raiz / "dist" / "grafo.json").write_text(grafo(base), encoding="utf-8")
    elif args.comando == "contexto":
        pacote = montar(base, args.pedido)
        print(formatar(base, pacote))
        return 0 if pacote["estado"] == "OK" else 2
    elif args.comando == "usos":
        for uso in base.usos(args.id):
            print(f"{uso['id']}  {uso['relacao']}  {uso['titulo']}")
    else:
        from .server import criar
        criar(base).run("stdio")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
