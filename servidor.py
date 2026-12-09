"""Servidor MCP via stdio para consulta de trechos legais."""
from mcp.server.fastmcp import FastMCP
import servico

mcp = FastMCP('consulta-legal')

@mcp.tool()
def buscar_lei(pergunta: str, k: int = 5) -> list[dict]:
    """Busca semântica e lexical; resultados não certificam vigência."""
    return servico.buscar_lei(pergunta, k)

@mcp.tool()
def citar_artigo(norma: str, artigo: int) -> list[dict]:
    """Obtém trechos do artigo de uma norma pelo nome parcial."""
    return servico.citar_artigo(norma, artigo)

if __name__ == '__main__':
    mcp.run(transport='stdio')
