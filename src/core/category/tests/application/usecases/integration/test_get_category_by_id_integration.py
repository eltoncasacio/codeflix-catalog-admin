from uuid import uuid4

import pytest

from src.core.category.application.exceptions.exceptions import CategoryNotFound
from src.core.category.application.use_cases.get_category import (
    GetCategory,
    Input,
    Output,
)
from src.core.category.domain.category import Category
from src.core.category.infra.in_memory_category_repository import (
    InMemoryCategoryRepository,
)


class TestGetCategoryIntegration:
    def test_get_category_by_id(self):
        category = Category(name="Movie", description="some description")

        repository = InMemoryCategoryRepository(categories=[category])

        usecase = GetCategory(repository=repository)

        inputCategory = Input(id=category.id)

        output_category = usecase.execute(inputCategory)

        assert output_category == Output(
            id=category.id,
            name=category.name,
            description=category.description,
            is_active=category.is_active,
        )

    def test_get_category_by_id_not_found(self):
        repository = InMemoryCategoryRepository()

        usecase = GetCategory(repository=repository)

        inputCategory = Input(id=uuid4())

        with pytest.raises(CategoryNotFound, match="Category not found"):
            usecase.execute(inputCategory)
