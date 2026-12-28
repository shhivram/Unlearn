# GLOSSARY = {"PMP": "PMP", "stakeholder": "干系人"}

# def lookup(term):
#     return GLOSSARY.get(term, "not found")

from tqa_mcp.db import tenant_connection

async def lookup(tenant_id: int, term: str) -> str:
    async with tenant_connection(tenant_id) as conn:               # F
        row = await conn.fetchrow(                                 # G
            "SELECT translation FROM glossary WHERE term = $1", term
        )
    return row["translation"] if row else "not found"              # H