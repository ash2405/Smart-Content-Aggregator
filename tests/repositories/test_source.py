from unittest.mock import AsyncMock, MagicMock

import pytest

from app.repositories.source import create_source_item, get_source_by_id, get_sources_list, update_source_item
from app.schemas.source import SourceCreate


@pytest.mark.asyncio
async def test_create_source_item():
    db = MagicMock()
    
    source = MagicMock()

    response = await create_source_item(
        db=db,
        source=source
    )
    
    assert response is source
    db.add.scalar_one_with(source)

@pytest.mark.asyncio
async def test_get_source_by_id():

    db = AsyncMock()

    source_item = {
           "id" : 1,
            "name": "test_source",
            "url": "https://test.com",
            "is_active": True,
            "articles": [1,2,3]
    }

    source  = MagicMock()
    source.id = source_item['id']
    source.name = source_item['name']
    source.url = source_item['url']
    source.is_active = source_item['is_active']
    source.articles = source_item['articles']

    ressult = MagicMock()

    ressult.scalar_one_or_none.return_value = source

    db.execute.return_value = ressult

    response = await get_source_by_id(
        db=db,
        source_id=1
    )

    assert response is source
    assert response.id == source_item["id"]

    db.execute.assert_awaited_once()

@pytest.mark.asyncio
async def test_get_sources_list():
    db = AsyncMock()

    source_item = {
               "id" : 1,
                "name": "test_source",
                "url": "https://test.com",
                "is_active": True,
                "articles": [1,2,3]
        }
    
    source  = MagicMock()
    source.id = source_item['id']
    source.name = source_item['name']
    source.url = source_item['url']
    source.is_active = source_item['is_active']
    source.articles = source_item['articles']

    result = MagicMock()

    result.scalars.return_value.all.return_value = [source]

    db.execute.return_value = result

    list = await get_sources_list(
        db=db,
        limit=10,
        skip=0
    )

    assert len(list) == 1
    assert list[0].id == source_item["id"]
    db.execute.assert_awaited_once()

@pytest.mark.asyncio
async def test_update_source_item():
    db = AsyncMock()

    source_item = {
               "id" : 1,
                "name": "test_source",
                "url": "https://test.com",
                "is_active": True,
                "articles": [1,2,3]
        }
    
    source  = MagicMock()
    source.id = source_item['id']
    source.name = source_item['name']
    source.url = source_item['url']
    source.is_active = source_item['is_active']
    source.articles = source_item['articles']
    result = MagicMock()

    update_item = SourceCreate(
     name = "change name",
     url = "https://update_url.com"
    )

    response = await update_source_item(
        db=db,
        data=update_item,
        source=source
    )

    assert response.name == 'change name'

    db.flush.assert_awaited_once()
