import asyncio
import sys

from mcp import Client

MODE = sys.argv[1]  # "legacy" = old client, "auto" = new client


async def main():
    async with Client("http://127.0.0.1:8080/mcp", mode=MODE) as client:
        result = await client.call_tool("lookup_glossary", {"term": "stakeholder"})
        print("BEFORE RESTART:", result.content[0].text)

        input("Restart the server in Terminal 1, then press Enter here... ")

        try:
            result = await client.call_tool("lookup_glossary", {"term": "stakeholder"})
            print("AFTER RESTART:", result.content[0].text)
        except Exception as error:
            print("AFTER RESTART: FAILED -", error)


asyncio.run(main())