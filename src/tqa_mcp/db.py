from contextlib import asynccontextmanager

import asyncpg

from tqa_mcp.config import get_settings


@asynccontextmanager
async def tenant_connection(tenant_id: int):
    conn = await asyncpg.connect(get_settings().postgres_dsn)      # A
    try:
        async with conn.transaction():                             # B
            await conn.execute(                                    # C
                "SELECT set_config('app.tenant_id', $1, true)", str(tenant_id)
            )
            yield conn                                             # D
    finally:
        await conn.close()                                         # E