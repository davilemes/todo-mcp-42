import asyncio
import json

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _extrair(resultado, lista=False):
    """Devolve o JSON de uma resposta de tool, qualquer que seja a versão do SDK."""
    estruturado = getattr(resultado, "structuredContent", None)
    if estruturado is not None:
        # Tools que devolvem list vêm embrulhadas em {"result": [...]}
        if isinstance(estruturado, dict) and set(estruturado) == {"result"}:
            return estruturado["result"]
        return [estruturado] if lista else estruturado
    itens = [json.loads(c.text) for c in resultado.content if hasattr(c, "text")]
    # Versões antigas devolvem uma lista como vários blocos de texto
    if lista:
        return itens
    return itens[0] if len(itens) == 1 else itens


async def main() -> dict:
    params = StdioServerParameters(command="python", args=["servidor_mcp.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            return {
                "tools": nomes,
                "criar_resultado": _extrair(criar),
                "listar_resultado": _extrair(listar, lista=True),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
