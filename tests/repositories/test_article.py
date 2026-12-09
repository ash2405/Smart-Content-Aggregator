from unittest.mock import AsyncMock, MagicMock

import pytest

from app.models.article import Article
from app.repositories.article import create_article_item, create_external_article, get_all_articles, get_article_by_id, update_article_item
from app.schemas.article import ArticleUpdate


@pytest.mark.asyncio
async def test_create_article_item():
    db = AsyncMock()

    item = {
        "id": 1,
        "title": "Test Article",
        "url": "https://example.com",
        "source_id": 2
    }

    article = MagicMock()
        
    article.id = item["id"]
    article.title = item["title"]
    article.url = item["url"]
    article.source_id = item["source_id"]

    response = await create_article_item(
        db=db,
        article=article
    )

    assert response is article
    db.add.assert_called_once_with(article)

@pytest.mark.asyncio
async def test_get_article_by_id():
    db = AsyncMock()

    item = {
           "id": 1,
           "title": "Test Article",
           "url": "https://example.com",
           "source_id": 2
       }
    
    article = MagicMock()

    article.id = item["id"]
    article.title = item["title"]
    article.url = item["url"]
    article.source_id = item["source_id"]

    result = MagicMock()

    result.scalar_one_or_none.return_value = article

    db.execute.return_value = result

    detail = await get_article_by_id(
        db=db,
        article_id=1
    )

    assert detail is article

    assert detail.id == item['id']

    db.execute.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_all_article():
    db = AsyncMock()

    item = {
               "id": 1,
               "title": "Test Article",
               "url": "https://example.com",
               "source_id": 2
           }
        
    article = MagicMock()
    article.id = item["id"]
    article.title = item["title"]
    article.url = item["url"]
    article.source_id = item["source_id"]

    result = MagicMock()

    result.scalars.return_value.all.return_value = [
        article
    ]
    
    result_count = MagicMock()
    result_count.scalar_one.return_value = 1

    db.execute.side_effect = [result, result_count]

    respones = await get_all_articles(
        db=db,
        skip=1,
        limit=10
    )
    assert len(respones["items"]) == 1
    assert respones["items"][0].id == item['id']

    assert db.execute.await_count == 2


@pytest.mark.asyncio
async def test_update_article():
    db = AsyncMock()

    item = {
         "id": 1,
         "title": "Test Article",
         "url": "https://example.com",
         "source_id": 2
     }

    article = MagicMock()
    article.id = item['id']
    article.title = item['title']
    article.url = item['url']
    article.source_id = item['source_id']

    update_article = ArticleUpdate(
                    id=1,
                    title="Update Title",
                    url="https://test.com",
                    category=None,
                    status="Publish"
                )

    response = await update_article_item(
        db=db,
        article=article,
        data=update_article
    )
    assert response is article
    assert response.id == 1
    assert response.title == "Update Title"
    assert response.url == "https://test.com/"
    assert response.source_id == 2

    db.flush.assert_awaited_once()

@pytest.mark.asyncio
async def test_create_external_article():
    db = AsyncMock()

    item = {
               "id": 1,
               "title": "Test Article",
               "url": "https://example.com",
               "source_id": 2
           }
        


    await create_external_article(
        db=db,
        article_data = item
    )

    db.add.scalar_called_once()
    db.flush.assert_awaited_once()

@pytest.mark.asyncio
async def test_external_flush_fail():

    db = AsyncMock()

    item = {
                   "id": 1,
                   "title": "Test Article",
                   "url": "https://example.com",
                   "source_id": 2
               }
    db.flush.side_effect = Exception("Database error")

    with pytest.raises(Exception,match="Database error"):
        await create_external_article(
                db=db,
                article_data = item
            )
    db.flush.assert_awaited_once()
    db.rollback.assert_awaited_once()


