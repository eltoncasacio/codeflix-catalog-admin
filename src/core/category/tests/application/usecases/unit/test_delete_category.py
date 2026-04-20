from unittest.mock import create_autospec

from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.application.use_cases.delete_category import (
    DeleteCategory,
    Input,
)
from src.core.category.domain.category import Category


class TestDeleteCategory:
    def test_delete_category(self):
        category = Category(
            name="Movie",
            description="Some description",
            is_active=True,
        )

        mock_repository = create_autospec(CategoryRepositoryInterface)
        mock_repository.get.return_value = category

        usecase = DeleteCategory(repository=mock_repository)
        usecase.execute(Input(category.id))

        assert mock_repository.delete.called

    def test_delete_category_not_found(self):
        mock_repository = create_autospec(CategoryRepositoryInterface)
        mock_repository.get.side_effect = ValueError("Category not found")

        usecase = DeleteCategory(repository=mock_repository)

        assert not mock_repository.delete.called

        try:
            usecase.execute(Input("non-existent-id"))
        except ValueError as err:
            assert str(err) == "Category not found"
