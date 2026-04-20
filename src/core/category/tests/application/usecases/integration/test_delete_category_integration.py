from src.core.category.application.use_cases.delete_category import (
    DeleteCategory,
    Input,
)
from src.core.category.domain.category import Category
from src.core.category.infra.in_memory_category_repository import (
    InMemoryCategoryRepository,
)


class TestDeleteCategoryIntegration:
    def test_should_delete_category(self):
        category_anime = Category(name="Anime", description="Jujutsu Kaisen")
        category_movie = Category(name="Movie", description="The Matrix")

        repository = InMemoryCategoryRepository()
        use_case = DeleteCategory(repository)

        repository.save(category_movie)
        repository.save(category_anime)

        input = Input(category_anime.id)

        use_case.execute(input)

        assert len(repository.categories) == 1
        assert repository.categories[0] == category_movie
