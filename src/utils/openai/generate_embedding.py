import os

from openai import AsyncOpenAI
from pydantic import BaseModel
from src.utils.logger import logger

openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class EmbeddingResult(BaseModel):
    text: str
    embedding: list[float]

async def generate_embeddings(text: str) -> EmbeddingResult:
    try:
        response= await openai_client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )

        embedding = response.data[0].embedding

        logger.info("Embedding generated successfully !")

        return {
            "success": True,
            "data": embedding
        }

    except Exception as e:
        logger.error(f"Error generating embedding: {e}")
        return {
            "success": False,
            "message":"Error generating embeddings !"
        }

    