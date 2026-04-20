from unittest.mock import create_autospec
from uuid import uuid4

from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.application.use_cases.update_category import (
    Input,
    UpdateCategory,
)
from src.core.category.domain.category import Category


class TestUpdateCategory:
    def test_update_category_name(self):
        category = Category(
            id=uuid4(), name="Movie", description="Movie Category", is_active=True
        )

        mock_repository = create_autospec(spec=CategoryRepositoryInterface)
        mock_repository.get.return_value = category

        usecase = UpdateCategory(repository=mock_repository)

        input_category = Input(
            id=category.id,
            name="Movie Updated",
        )

        usecase.execute(input_category)

        assert category.name == "Movie Updated"
        assert category.description == "Movie Category"
        assert category.is_active is True
        mock_repository.update.assert_called_once_with(category)

    def test_update_category_description(self):
        category = Category(
            id=uuid4(), name="Movie", description="Ação", is_active=True
        )

        mock_repository = create_autospec(spec=CategoryRepositoryInterface)
        mock_repository.get.return_value = category

        usecase = UpdateCategory(repository=mock_repository)

        input_category = Input(
            id=category.id,
            desctiption="Anime",
        )

        usecase.execute(input_category)

        assert category.name == "Movie"
        assert category.description == "Anime"
        assert category.is_active is True
        mock_repository.update.assert_called_once_with(category)

    def test_update_category_deactivate(self):
        category = Category(
            id=uuid4(), name="Movie", description="Ação", is_active=True
        )

        mock_repository = create_autospec(spec=CategoryRepositoryInterface)
        mock_repository.get.return_value = category

        usecase = UpdateCategory(repository=mock_repository)

        input_category = Input(
            id=category.id,
            is_active=False,
        )

        usecase.execute(input_category)

        assert category.name == "Movie"
        assert category.description == "Ação"
        assert category.is_active is False
        mock_repository.update.assert_called_once_with(category)

    def test_update_category_activate(self):
        category = Category(
            id=uuid4(), name="Movie", description="Ação", is_active=False
        )

        mock_repository = create_autospec(spec=CategoryRepositoryInterface)
        mock_repository.get.return_value = category

        usecase = UpdateCategory(repository=mock_repository)

        input_category = Input(
            id=category.id,
            is_active=True,
        )

        usecase.execute(input_category)

        assert category.name == "Movie"
        assert category.description == "Ação"
        assert category.is_active is True
        mock_repository.update.assert_called_once_with(category)
