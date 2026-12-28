import asyncio

from mcp import Client


async def main():
    async with Client("http://localhost:8080/mcp") as client:
        tools = await client.list_tools()
        print("TOOLS:", [tool.name for tool in tools.tools])

        result = await client.call_tool("lookup_glossary", {"term": "stakeholder"})
        print("ANSWER:", result.content[0].text)


asyncio.run(main())