from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token

from tqa_mcp.auth import TokenGuard
from tqa_mcp.config import get_settings
from tqa_mcp.tools.atomic.glossary import lookup

settings = get_settings()

mcp = MCPServer(
    "tqa-mcp",
    token_verifier=TokenGuard(),                                     # D
    auth=AuthSettings(                                               # E
        issuer_url="http://127.0.0.1:9000",
        resource_server_url=f"http://127.0.0.1:{settings.http_port}/mcp",
        validate_token_resource=False,
    ),
)

def current_tenant() -> int:
    token = get_access_token()                       # A
    if token is None:
        raise PermissionError("No login found")      # B
    return token.claims["tenant_id"]                 # C


@mcp.tool()
async def lookup_glossary(term: str) -> str:
    """Return the approved translation of a term from the company glossary."""
    return await lookup(current_tenant(), term)



def main():
    if settings.transport == "stdio":
        mcp.run("stdio")
    else:
        mcp.run(
            "streamable-http",
            port=settings.http_port,
            stateless_http=settings.stateless_http,
        )


if __name__ == "__main__":
    main()