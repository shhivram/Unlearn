import asyncio

import httpx2
from mcp import Client, MCPError
from mcp.client.oauth import AuthorizationRequiredError, BearerAuth

from make_token import make_token


async def visit(name, token):
    auth = BearerAuth(token) if token else None
    try:
        async with Client("http://127.0.0.1:8080/mcp", auth=auth) as client:
            result = await client.call_tool("lookup_glossary", {"term": "stakeholder"})
            print(name, "-> LET IN:", result.content[0].text)
    except* httpx2.ConnectError:
        print(name, "-> server is not running")
    except* (MCPError, AuthorizationRequiredError):
        print(name, "-> REFUSED")


async def main():
    await visit("NO TOKEN     ", None)
    await visit("FAKE TOKEN   ", "hello-let-me-in")
    await visit("EXPIRED TOKEN", make_token("siva", 1, minutes=-1))
    await visit("GOOD TOKEN   ", make_token("siva", 1))


asyncio.run(main())