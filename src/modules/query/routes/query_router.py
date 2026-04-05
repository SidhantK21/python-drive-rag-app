from fastapi import APIRouter
from src.modules.query.controllers.testing_controller import test_embedding, test_keyword_search

query_router = APIRouter()

query_router.post("/testing-router")(test_embedding)
query_router.post("/test-keyword-search")(test_keyword_search)