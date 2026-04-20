from unittest.mock import MagicMock
from uuid import UUID

import pytest

from src.core.category.application.exceptions.exceptions import (
    InvalidCategoryParameters,
)
from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.application.use_cases.create_category import (
    CreateCategory,
    Input,
)


class TestCreateCategory:
    def test_create_category(self):
        mock_repository = MagicMock(CategoryRepositoryInterface)
        category_usecase = CreateCategory(repository=mock_repository)
        inputCategory = Input(
            name="Movie",
            description="some description",
            is_active=True,
        )

        output_category = category_usecase.execute(inputCategory)

        assert isinstance(output_category.id, UUID)
        assert mock_repository.save.called

    def test_create_category_with_invalid_parameters(self):
        mock_repository = MagicMock(CategoryRepositoryInterface)
        category_usecase = CreateCategory(repository=mock_repository)
        inputCategory = Input(name="")

        with pytest.raises(
            InvalidCategoryParameters,
            match="missing 1 required positional argument: 'name'",
        ):
            category_usecase.execute(inputCategory)

        assert mock_repository.save.not_called
