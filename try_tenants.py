import asyncio

from mcp import Client
from mcp.client.oauth import BearerAuth

from make_token import make_token


async def ask(user, tenant_id, term):
    auth = BearerAuth(make_token(user, tenant_id))
    async with Client("http://127.0.0.1:8080/mcp", auth=auth) as client:
        result = await client.call_tool("lookup_glossary", {"term": term})
        print(f"{user} (company {tenant_id}) asks '{term}' ->", result.content[0].text)


async def main():
    await ask("siva", 1, "stakeholder")
    await ask("priya", 2, "stakeholder")
    await ask("siva", 1, "risk")
    await ask("priya", 2, "risk")


asyncio.run(main())