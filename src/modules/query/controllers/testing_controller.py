from pydantic import BaseModel
from src.utils.openai.generate_embedding import generate_embeddings
from src.modules.query.services.embeddings_service import search_chunks_by_keywords

class EmbedRequest(BaseModel):
    text: str

class KeywordSearchRequest(BaseModel):
    keywords: list[str]
    account_id: int

async def test_embedding(body: EmbedRequest):
    return await generate_embeddings(body.text)

async def test_keyword_search(body: KeywordSearchRequest):
    return await search_chunks_by_keywords(body.keywords, body.account_id)
