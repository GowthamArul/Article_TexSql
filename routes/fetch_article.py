import logging

from fastapi import APIRouter, Depends
from services.Article.article_model import ArxivArticleRequest
from services.Article.ArxivArticle import ArxivArticleScrape
from services.Documents.api import update_result_to_db
from database.base import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.post("/fetcharticle", tags=["Fetch Arxiv Articles"])
async def fetch_articles(request: ArxivArticleRequest, db: AsyncSession = Depends(get_db)):
    try:
        article_obj = ArxivArticleScrape()
        response = article_obj.scrape(request)
        search_result = await update_result_to_db(request, response['articles'], "arxiv", db)
        return {"search_result": search_result, "count": response['count']}
    except Exception as ex:
        logging.error(f"Error in extracting Articles {ex}")