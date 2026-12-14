"""Servidor MCP somente leitura (stdio)."""
from typing import Any

from mcp.server.mcpserver import MCPServer

from .contexto import formatar, montar
from .modelo import Base


def criar(base: Base) -> MCPServer:
    server = MCPServer(
        "kb",
        instructions="Base de conhecimento do Clube Baru. Antes de planejar ou alterar código, chame "
                     "contexto com o pedido do usuário. Se o estado não for OK, não implemente.",
    )

    @server.tool()
    def contexto(pedido: str) -> str:
        """Regras, termos, arquitetura e lacunas que se aplicam ao pedido."""
        return formatar(base, montar(base, pedido))

    @server.tool()
    def obter(id: str) -> dict[str, Any]:
        """Documento completo pelo ID."""
        d = base.docs.get(id)
        if d is None or not d.vigente:
            return {"erro": f"{id} não existe ou não está vigente"}
        return {**d.meta, "corpo": d.corpo, "arquivo_fonte": base.relativo(d)}

    @server.tool()
    def usos(id: str) -> list[dict[str, Any]]:
        """Quem referencia este ID (análise de impacto)."""
        return base.usos(id)

    @server.tool()
    def versao() -> str:
        """Versão do KB em uso."""
        return base.versao

    return server
