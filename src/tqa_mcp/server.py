from mcp.server.mcpserver import MCPServer

from tqa_mcp.tools.atomic.glossary import lookup

mcp = MCPServer("tqa-mcp")                                  # A

CURRENT_TENANT = 1  # temporary, real login comes in Chapter 4


@mcp.tool()                                                 # B
async def lookup_glossary(term: str) -> str:                # C
    """Return the approved translation of a term from the company glossary."""   # D
    return await lookup(CURRENT_TENANT, term)               # E