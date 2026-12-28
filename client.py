import asyncio

from mcp import Client

from tqa_mcp.server import mcp


async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()
        for tool in tools.tools:
            print("TOOL:", tool.name, "-", tool.description)
            print("NEEDS:", tool.input_schema)

        result = await client.call_tool("lookup_glossary", {"term": "stakeholder"})
        print("ANSWER:", result.content[0].text)


asyncio.run(main())