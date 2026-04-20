from unittest.mock import create_autospec

from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.application.use_cases.list_categories import (
    Input,
    ListCategoriesUseCase,
    Output,
    OutputCategory,
)
from src.core.category.domain.category import Category


class TestListCategoriesUnitTestCase:
    def test_should_return_list_of_categories(self):
        category1 = Category(name="Test Category 1", description="Test Description 1")
        category2 = Category(name="Test Category 2", description="Test Description 2")

        mock_repository = create_autospec(spec=CategoryRepositoryInterface)
        mock_repository.list.return_value = [category1, category2]

        usecase = ListCategoriesUseCase(repository=mock_repository)
        input_category = Input()
        result = usecase.execute(input=input_category)

        expected_output = Output(
            data=[
                OutputCategory(
                    id=category1.id,
                    name=category1.name,
                    description=category1.description,
                    is_active=category1.is_active,
                ),
                OutputCategory(
                    id=category2.id,
                    name=category2.name,
                    description=category2.description,
                    is_active=category2.is_active,
                ),
            ]
        )

        assert result == expected_output
        assert mock_repository.list.call_count == 1

    def test_should_return_empty_list_when_no_categories_exist(self):
        mock_repository = create_autospec(CategoryRepositoryInterface)
        mock_repository.list.return_value = []

        usecase = ListCategoriesUseCase(repository=mock_repository)
        input_category = Input()
        result = usecase.execute(input=input_category)

        assert result == Output(data=[])
