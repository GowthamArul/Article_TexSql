from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import (
    select,
    or_
)
from database.chat import DocumentModel
import logging
from datetime import datetime



async def update_result_to_db(ArxivArticleRequest, response:list = None, document_type: str = None, db: AsyncSession = None):
    """
    Purpose: To update the result to database
    """
    try:
        if response is None or len(response) == 0:
            logging.info("No articles to update in the database.")
            return
        ids = [article['id'] for article in response]
        updated_dates = [
                    dt if isinstance(dt, datetime) else datetime.fromisoformat(dt.replace("Z", "+00:00"))
                    for dt in [article['updated_date'] for article in response]
]
        article_links = [article['link'] for article in response]
        result = (await db.execute(
                            select(DocumentModel).where(
                                or_(
                                    DocumentModel.id.in_(ids), 
                                    DocumentModel.link.in_(article_links), 
                                    DocumentModel.updated_date.in_(updated_dates)
                                )
                            ).order_by(DocumentModel.publication_date.desc(), DocumentModel.updated_date.desc())
                            .limit(ArxivArticleRequest.max_results)
                        )).scalars().all()
        existing_ids = [doc.id for doc in result]
        if len(existing_ids) == len(response):
            logging.info("All documents already exist in the database. No new documents to add.")
            return {"articles": result, "count": len(result)}
        
        # Filter out the articles that already exist in the database
        new_articles = [article for article in response if article['id'] not in existing_ids]
        
        # Insert new articles into the database
        for article in new_articles:
            new_document = DocumentModel(
                id=article['id'],
                title=article['title'],
                authors=article['authors'],
                summary=article['summary'],
                link=article['link'],
                publication_date=article['publication_date'],
                updated_date=article['updated_date'],
                primary_category=article['primary_category'],
                secondary_categories=article['secondary_categories'],
                document_type=document_type
            )
            db.add(new_document)
        
        await db.commit()
        logging.info(f"Successfully inserted {len(new_articles)} new articles into the database.")

        search_result = (await db.execute(
            select(DocumentModel)
            .where(DocumentModel.id.in_(ids))
            .order_by(DocumentModel.publication_date.desc(), DocumentModel.updated_date.desc())
            .limit(ArxivArticleRequest.max_results)
        )).scalars().all()

        return {"articles": search_result, "count": len(search_result)}
    
    except Exception as ex:
        await db.rollback()
        logging.error(f"Error in updating articles to DB: {ex}")
        raise HTTPException(status_code=500, detail="Error in updating articles to DB")