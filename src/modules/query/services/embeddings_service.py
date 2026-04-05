from src.dal.database_client import SessionLocal
from sqlalchemy import text
from src.utils.logger import logger
import asyncio

async def search_chunks_by_keywords(keywords: list[str], account_id: int):
    try:
        query = text("""
            WITH RankedResults AS (
                SELECT source, chunknumber, contentid,
                ts_rank(contentnameandchunkforsearch,
                        plainto_tsquery('english', :keywords)) AS rank
                FROM embeddings
                WHERE contentnameandchunkforsearch @@ plainto_tsquery('english', :keywords)
                AND accountid = :account_id
            ),
            MaxRank AS (
                SELECT MAX(rank) AS max_rank FROM RankedResults
            )
            SELECT rr.source, rr.contentid, rr.chunknumber,
                   rr.rank / mr.max_rank AS score
            FROM RankedResults rr, MaxRank mr
            ORDER BY score DESC
        """)

        async with SessionLocal() as session:
            result = await session.execute(query, {
                "keywords": " ".join(keywords),
                "account_id": account_id
            })
            rows = result.mappings().all()

        logger.info(f"Keyword search returned {len(rows)} chunks for account {account_id}")

        return {
            "success": True,
            "data": [dict(row) for row in rows]
        }

    except Exception as e :
        logger.error(f"Error in search_chunks_by_keywords: {e}")
        return {
            "success":False,
            "message":"Error finding the keywords from db"
        }


# if __name__ == "__main__":
#     async def test():
#         result = await search_chunks_by_keywords(["database", "indexing"], 1)
#         print(result)

#     asyncio.run(test())