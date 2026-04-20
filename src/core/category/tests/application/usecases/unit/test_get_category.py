from unittest.mock import create_autospec

from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.application.use_cases.get_category import GetCategory, Input
from src.core.category.domain.category import Category


class TestGetCategory:
    def test_get_category(self):
        category = Category(
            name="Movie",
            description="Some description",
            is_active=True,
        )

        repository = create_autospec(spec=CategoryRepositoryInterface)
        repository.get.return_value = category

        usecase = GetCategory(repository=repository)

        input_category = Input(category.id)

        category_response = usecase.execute(input_category)

        assert category_response.id == category.id
        assert category_response.name == category.name
        assert category_response.description == category.description
        assert category_response.is_active == category.is_active
        assert repository.get.called
