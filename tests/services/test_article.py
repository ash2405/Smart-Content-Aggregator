
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import pytest

from app.exceptions.exceptions_log import ConflictException, NotFoundException
from app.schemas.article import ArticleCreate, ArticleUpdate
from app.services.article import (
    create_article_service,
    delete_article_service,
    get_articles_service,
    get_article_by_id_service,
    update_article_service,
)


# --------------------------------------------------
# Helper: Create article-like object
# --------------------------------------------------

def make_article(
    article_id=2,
    title="Test Article",
    source_id=1,
    url="https://example.com",
):
    return SimpleNamespace(
        id=article_id,
        title=title,
        source_id=source_id,
        url=url,
        content="Test Content",
        published_at=None,
        category="Technology",
        status="Publish",
    )


# --------------------------------------------------
# 1. CREATE ARTICLE SERVICE
# --------------------------------------------------

# @pytest.mark.asyncio
# async def test_create_article_service():

#     db = AsyncMock()

#     article_data = ArticleCreate(
#         title="Test Article",
#         url="https://example.com",
#         content="Test Content",
#         source_id=1,
#         category="Technology",
#         status="Publish",
#     )

#     source = SimpleNamespace(id=1)
#     created_article = make_article(article_id=10)

#     with patch(
#         "app.services.article.get_source_by_id",
#         new_callable=AsyncMock,
#         return_value=source,
#     ) as mock_source, patch(
#         "app.services.article.get_article_by_url",
#         new_callable=AsyncMock,
#         return_value=None,
#     ) as mock_duplicate, patch(
#         "app.services.article.create_article_item",
#         new_callable=AsyncMock,
#         return_value=created_article,
#     ) as mock_create:

#         response = await create_article_service(
#             article=article_data,
#             db=db,
#         )

#         # Response assertions
#         assert response is created_article
#         assert response.id == 10
#         assert response.title == "Test Article"

#         # Repository assertions
#         mock_source.assert_awaited_once_with(1, db)

#         mock_duplicate.assert_awaited_once_with(
#             str(article_data.url),
#             db,
#         )

#         mock_create.assert_awaited_once()

#         # Database assertions
#         db.commit.assert_awaited_once()
#         db.refresh.assert_awaited_once_with(created_article)
#         db.rollback.assert_not_awaited()


# --------------------------------------------------
# 2. GET ALL ARTICLES SERVICE
# --------------------------------------------------

# @pytest.mark.asyncio
# async def test_get_articles_service():

#     db = AsyncMock()

#     article = make_article()

#     repository_response = {
#         "items": [article],
#         "total": 1,
#         "skip": 0,
#         "limit": 10,
#     }

#     with patch(
#         "app.services.article.get_cache",
#         new_callable=AsyncMock,
#         return_value=None,
#     ) as mock_get_cache, patch(
#         "app.services.article.get_all_articles",
#         new_callable=AsyncMock,
#         return_value=repository_response,
#     ) as mock_articles, patch(
#         "app.services.article.set_cache",
#         new_callable=AsyncMock,
#     ) as mock_set_cache:

#         response = await get_articles_service(db=db)

#         # Response assertions
#         assert len(response.items) == 1
#         assert response.total == 1
#         assert response.skip == 0
#         assert response.limit == 10
#         assert response.items[0].id == 2
#         assert response.items[0].title == "Test Article"

#         # Cache assertions
#         mock_get_cache.assert_awaited_once()

#         # Repository assertions
#         mock_articles.assert_awaited_once_with(
#             db,
#             skip=0,
#             limit=10,
#             search=None,
#             source_id=None,
#         )

#         # Cache save assertion
#         mock_set_cache.assert_awaited_once()


# --------------------------------------------------
# 3. GET ARTICLE BY ID SERVICE
# --------------------------------------------------

# @pytest.mark.asyncio
# async def test_get_article_by_id_service():

#     db = AsyncMock()

#     article = make_article()

#     with patch(
#         "app.services.article.get_cache",
#         new_callable=AsyncMock,
#         return_value=None,
#     ) as mock_get_cache, patch(
#         "app.services.article.get_article_by_id",
#         new_callable=AsyncMock,
#         return_value=article,
#     ) as mock_article, patch(
#         "app.services.article.set_cache",
#         new_callable=AsyncMock,
#     ) as mock_set_cache:

#         response = await get_article_by_id_service(
#             article_id=2,
#             db=db,
#         )

#         # Response assertions
#         assert response is article
#         assert response.id == 2
#         assert response.title == "Test Article"

#         # Cache assertions
#         mock_get_cache.assert_awaited_once()

#         # Repository assertions
#         mock_article.assert_awaited_once_with(2, db)

#         # Cache save assertion
#         mock_set_cache.assert_awaited_once()


# --------------------------------------------------
# 4. UPDATE ARTICLE SERVICE
# --------------------------------------------------

# @pytest.mark.asyncio
# async def test_update_article_service():
#     db = AsyncMock()

#     existing_artile = make_article(article_id=2)

#     source = SimpleNamespace(id=1)

#     article_data = ArticleUpdate(
#         id=2,
#         title="Updated Article",
#         url="https://example.com",
#         source_id=1,
#         content="Updated Content",
#         published_at=None,
#         category="Technology",
#         status="Publish",
#     )

#     updated_article = make_article(
#         article_id=2,
#         title="Updated Article",
#     )

#     with patch("app.services.article.get_article_by_id",
#                  new_callable=AsyncMock,
#                  return_value=existing_artile) as mock_article,\
#     patch("app.services.article.get_source_by_id", 
#           new_callable=AsyncMock,
#           return_value=source) as mock_source,\
#     patch("app.services.article.get_article_by_url", 
#           new_callable=AsyncMock,
#           return_value=None) as mock_article_url,\
#     patch("app.services.article.update_article_item", 
#           new_callable=AsyncMock,
#           return_value=updated_article) as mock_update:
        
#         response = await update_article_service(
#             db=db,
#             article_id=1,
#             article_data=article_data
#         )

#         assert response is updated_article
#         assert response.title == updated_article.title

#         mock_article.assert_awaited_once_with(1,db)
#         mock_source.assert_awaited_once_with(1,db)
#         mock_article_url.assert_awaited_once_with(str(article_data.url),db)
#         mock_update.assert_awaited_once_with(
#             existing_artile,
#             article_data,
#             db
#         )       
#         db.commit.assert_awaited_once()
#         db.refresh.assert_awaited_once_with(updated_article)
#         db.rollback.assert_not_awaited()


# --------------------------------------------------
# 5. DELETE ARTICLE SERVICE
# --------------------------------------------------
# @pytest.mark.asyncio
# async def test_delete_article_service():
#     db = AsyncMock()

#     existing_article = make_article(article_id=1)
#     with patch("app.services.article.get_article_by_id",
#                new_callable=AsyncMock,
#                return_value=existing_article) as mock_detail,\
#         patch("app.services.article.delete_cache",
#               new_callable=AsyncMock,
#               return_value=None) as mock_delete_cache,\
#         patch("app.services.article.invalidate_article_list_cache",
#               new_callable=AsyncMock,
#               return_value=None) as mock_invalid_cache:
        
        
#         await delete_article_service(
#             article_id=1,
#             db=db
#         )
#         mock_detail.assert_awaited_once_with(1,db)
#         mock_delete_cache.assert_awaited_once_with(key="article:1")
#         mock_invalid_cache.assert_awaited_once()

#         db.delete.assert_awaited_once_with(existing_article)
#         db.commit.assert_awaited_once()
#         db.rollback.assert_not_awaited()


# --------------------------------------------------
# 5. ARTICLE NOT FOUND 
# --------------------------------------------------
# @pytest.mark.asyncio
# async def test_article_not_found():
#     db = AsyncMock()

#     with patch("app.services.article.get_cache",
#                new_callable=AsyncMock,
#                return_value=None) as mock_get_cache,\
#          patch("app.services.article.get_article_by_id",
#                new_callable=AsyncMock,
#                return_value=None) as mock_id_detail:
        

#             with pytest.raises(NotFoundException):

#                 await get_article_by_id_service(
#                     article_id=999,
#                     db=db
#                 )

#             mock_get_cache.assert_awaited_once()
#             mock_id_detail.assert_awaited_once_with(999,db)

# --------------------------------------------------
# 6. Source Not Found 
# --------------------------------------------------
# @pytest.mark.asyncio
# async def test_source_not_found():
#      db = AsyncMock()

#      article_data = ArticleCreate(
#          title="Test Article",
#          url="https://example.com",
#          content="Test Content",
#          source_id=1,
#          category="Technology",
#          status="Publish",
#      )

#      with patch("app.services.article.get_source_by_id",
#                 new_callable=AsyncMock,
#                 return_value=None) as mock_source_data:

#           with pytest.raises(NotFoundException):
#                await create_article_service(
#                     db=db,
#                     article=article_data
#                )

#      mock_source_data.assert_awaited_once_with(1,db)
#      db.commit.assert_not_awaited()

# --------------------------------------------------
# 7. Duplicate URL 
# --------------------------------------------------
# @pytest.mark.asyncio
# async def test_source_not_found():
#      db = AsyncMock()

#      article_data = ArticleCreate(
#          title="Test Article",
#          url="https://example.com",
#          content="Test Content",
#          source_id=1,
#          category="Technology",
#          status="Publish",
#      )

#      url_data = make_article(article_id=2)

#      source = SimpleNamespace(id=1)

#      with patch("app.services.article.get_source_by_id",
#                 new_callable=AsyncMock,
#                 return_value=source) as mock_source_data,\
#           patch("app.services.article.get_article_by_url",
#                 new_callable=AsyncMock,
#                 return_value=url_data) as mock_url_data:
            

#           with pytest.raises(ConflictException):
#                await create_article_service(
#                     db=db,
#                     article=article_data
#                )

#      mock_source_data.assert_awaited_once_with(1,db)
#      mock_url_data.assert_awaited_once_with(str(article_data.url),db)
#      db.commit.assert_not_awaited()
#      db.rollback.assert_awaited_once()

# --------------------------------------------------
# 7. Commit fail 
# --------------------------------------------------
# @pytest.mark.asyncio
# async def test_source_not_found():
#      db = AsyncMock()

#      article_data = ArticleCreate(
#          title="Test Article",
#          url="https://example.com",
#          content="Test Content",
#          source_id=1,
#          category="Technology",
#          status="Publish",
#      )


#      source = SimpleNamespace(id=1)

#      with patch("app.services.article.get_source_by_id",
#                 new_callable=AsyncMock,
#                 return_value=source) as mock_source_data,\
#           patch("app.services.article.get_article_by_url",
#                 new_callable=AsyncMock,
#                 return_value=None) as mock_url_data:
            
#           db.commit.side_effect = Exception("Database failed")

#           with pytest.raises(Exception,match="Database failed"):
#                await create_article_service(
#                     db=db,
#                     article=article_data
#                )

#           mock_source_data.assert_awaited_once_with(1,db)
#           mock_url_data.assert_awaited_once_with(str(article_data.url),db)
#           db.commit.assert_awaited_once()
#           db.rollback.assert_awaited_once()



# @pytest.mark.asyncio
# async def test_get_articles_service_cache_hit():

#     db = AsyncMock()

#     cached_data = {
#         "items": [
#             {
#                 "id": 1,
#                 "title": "Test Article",
#                 "url": "https://example.com/",
#                 "content": "Test Content",
#                 "source_id": 1,
#                 "published_at": None,
#                 "category": "Technology",
#                 "status": "Publish"
#             }
#         ],
#         "total": 1,
#         "skip": 0,
#         "limit": 10
#     }

#     with patch(
#         "app.services.article.get_cache",
#         new_callable=AsyncMock,
#         return_value=json.dumps(cached_data)
#     ) as mock_cache, \
#     patch(
#         "app.services.article.get_all_articles",
#         new_callable=AsyncMock
#     ) as mock_articles, \
#     patch(
#         "app.services.article.set_cache",
#         new_callable=AsyncMock
#     ) as mock_set_cache:

#         response = await get_articles_service(
#             db=db,
#             limit=10,
#             skip=0
#         )

#         assert response.total == 1
#         assert len(response.items) == 1
#         assert response.items[0].title == "Test Article"

#         mock_cache.assert_awaited_once()
#         mock_articles.assert_not_awaited()
#         mock_set_cache.assert_not_awaited()



# @pytest.mark.asyncio
# async def test_get_articles_service_cache_miss():

#     db = AsyncMock()

#     article = make_article(
#         article_id=1,
#         title="Test Article"
#     )

#     repository_response = {
#         "items": [article],
#         "total": 1,
#         "skip": 0,
#         "limit": 10
#     }

#     with patch(
#         "app.services.article.get_cache",
#         new_callable=AsyncMock,
#         return_value=None
#     ) as mock_cache, \
#     patch(
#         "app.services.article.get_all_articles",
#         new_callable=AsyncMock,
#         return_value=repository_response
#     ) as mock_articles, \
#     patch(
#         "app.services.article.set_cache",
#         new_callable=AsyncMock
#     ) as mock_set_cache:

#         response = await get_articles_service(
#             db=db,
#             limit=10,
#             skip=0
#         )

#         assert response.total == 1
#         assert len(response.items) == 1
#         assert response.items[0].title == "Test Article"

#         mock_cache.assert_awaited_once()
#         mock_articles.assert_awaited_once_with(
#             db,
#             skip=0,
#             limit=10,
#             search=None,
#             source_id=None
#         )
#         mock_set_cache.assert_awaited_once()


# @pytest.mark.asyncio
# async def test_get_articles_service_database_error():
#     db = AsyncMock()

#     with patch("app.services.article.get_cache",
#                new_callable=AsyncMock,
#                return_value=None) as mock_cache,\
#          patch("app.services.article.get_all_articles",
#                new_callable=AsyncMock,
#                side_effect=Exception("Database Failed")) as mock_articles:
#                 with pytest.raises(Exception, match="Database Failed"):
#                     await get_articles_service(
#                         db=db,
#                         limit=10,
#                         skip=0
#                     )

#                     mock_cache.assert_awaited_once()
#                     mock_articles.assert_awaited_once()



# @pytest.mark.asyncio
# async def test_get_article_by_id_service_cache_hit():

#     db = AsyncMock()

#     cached_article = {
#         "id": 1,
#         "title": "Test Article",
#         "url": "https://example.com/",
#         "content": "Test Content",
#         "source_id": 1,
#         "published_at": None,
#         "category": "Technology",
#         "status": "Publish"
#     }

#     with patch(
#         "app.services.article.get_cache",
#         new_callable=AsyncMock,
#         return_value=json.dumps(cached_article)
#     ) as mock_cache, \
#     patch(
#         "app.services.article.get_article_by_id",
#         new_callable=AsyncMock
#     ) as mock_article, \
#     patch(
#         "app.services.article.set_cache",
#         new_callable=AsyncMock
#     ) as mock_set_cache:

#         response = await get_article_by_id_service(
#             article_id=1,
#             db=db
#         )

#         assert response.id == 1
#         assert response.title == "Test Article"

#         mock_cache.assert_awaited_once_with(
#             key="article:1"
#         )

#         mock_article.assert_not_awaited()
#         mock_set_cache.assert_not_awaited()

