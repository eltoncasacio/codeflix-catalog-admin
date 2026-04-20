from src.core.category.application.use_cases.list_categories import (
    ListCategoriesUseCase,
    Output,
    OutputCategory,
)
from src.core.category.domain.category import Category
from src.core.category.infra.in_memory_category_repository import (
    InMemoryCategoryRepository,
)


class TestListCategoryIntegration:
    def test_should_return_list_of_categories(self):
        film = Category(name="Film", description="Film Category")
        series = Category(name="Series", description="Series Category")

        repository = InMemoryCategoryRepository(categories=[film, series])
        use_case = ListCategoriesUseCase(repository)

        categories = use_case.execute()

        assert len(categories.data) == 2
        assert categories == Output(
            data=[
                OutputCategory(
                    id=film.id,
                    name=film.name,
                    description=film.description,
                    is_active=film.is_active,
                ),
                OutputCategory(
                    id=series.id,
                    name=series.name,
                    description=series.description,
                    is_active=series.is_active,
                ),
            ]
        )

    def test_should_return_empty_list_when_no_categories_exist(self):
        repository = InMemoryCategoryRepository(categories=[])
        use_case = ListCategoriesUseCase(repository)

        categories = use_case.execute()

        assert categories == Output(data=[])
