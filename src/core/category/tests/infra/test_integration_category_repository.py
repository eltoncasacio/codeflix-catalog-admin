from src.core.category.domain.category import Category
from src.core.category.infra.in_memory_category_repository import (
    InMemoryCategoryRepository,
)


class TestInMemoryCategoryRepository:
    def test_save_category(self):
        repository = InMemoryCategoryRepository()
        category = Category(name="Test Category", description="Test Description")

        repository.save(category)

        assert len(repository.categories) == 1
        assert repository.categories[0] == category


class TestInMemoryCategoryGetById:
    def test_get_category(self):
        category = Category(name="Test Category", description="Test Description")
        repository = InMemoryCategoryRepository(categories=[category])

        result = repository.get(category.id)

        assert result == category

    def test_get_category_not_found(self):
        repository = InMemoryCategoryRepository()

        try:
            repository.get("non-existent-id")
        except ValueError as err:
            assert str(err) == "Category not found"
