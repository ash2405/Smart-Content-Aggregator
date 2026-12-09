from unittest.mock import AsyncMock, MagicMock

import pytest

from app.repositories.article_file import article_file_download, get_article_file_by_article_id


@pytest.mark.asyncio
async def test_get_article_file_by_article_id():

    db = AsyncMock()

    file1 = MagicMock()
    file1.id = 1
    file1.article_id = 1
    
    file2 = MagicMock()
    file2.id = 2
    file2.article_id = 1

    result = MagicMock()

    result.scalars.return_value.all.return_value = [
        file1,file2
    ]

    db.execute.return_value = result

    files = await get_article_file_by_article_id(
        db=db,
        article_id=1
    )
    assert len(files) == 2
    assert files[0].id == 1
    assert files[1].id == 2

    db.execute.assert_awaited_once()

@pytest.mark.asyncio
async def test_article_file_download():
    db = AsyncMock()

    file = MagicMock()
    file.id = 1
    file.article_id = 1

    result = MagicMock()

    result.scalar_one_or_none.return_value = file

    db.execute.return_value = result

    files = await article_file_download(
        db=db,
        file_id=1,
        article_id=file.article_id
    )

    assert files is file
    assert files.id == 1
    assert files.article_id == 1

    db.execute.assert_awaited_once()

@pytest.mark.asyncio
async def test_article_file_download_not_found():
    db = AsyncMock()

    result = MagicMock()

    result.scalar_one_or_none.return_value = None

    db.execute.return_value = result

    files = await article_file_download(
        db=db,
        article_id=1,
        file_id=999
    )

    assert files is None
    db.execute.assert_awaited_once()