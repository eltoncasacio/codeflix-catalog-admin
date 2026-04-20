from uuid import UUID

import pytest

from src.core.category.application.exceptions.exceptions import (
    InvalidCategoryParameters,
)
from src.core.category.application.use_cases.create_category import (
    CreateCategory,
    Input,
)
from src.core.category.infra.in_memory_category_repository import (
    InMemoryCategoryRepository,
)


class TestCreateCategoryIntegration:
    def test_create_category(self):
        repository = InMemoryCategoryRepository()
        category_usecase = CreateCategory(repository=repository)

        inputCategory = Input(
            name="Movie",
            description="some description",
            is_active=True,
        )

        output_category = category_usecase.execute(inputCategory)

        assert isinstance(output_category.id, UUID)
        assert len(repository.categories) == 1
        assert repository.categories[0].name == "Movie"
        assert repository.categories[0].description == "some description"
        assert repository.categories[0].is_active

    def test_create_category_with_invalid_parameters(self):
        repository = InMemoryCategoryRepository()
        category_usecase = CreateCategory(repository=repository)

        inputCategory = Input(
            name="",
            description="some description",
            is_active=True,
        )

        with pytest.raises(
            InvalidCategoryParameters,
            match="missing 1 required positional argument: 'name'",
        ):
            category_usecase.execute(inputCategory)
