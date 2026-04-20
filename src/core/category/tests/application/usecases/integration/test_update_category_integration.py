from src.core.category.application.use_cases.update_category import (
    Input,
    UpdateCategory,
)
from src.core.category.domain.category import Category
from src.core.category.infra.in_memory_category_repository import (
    InMemoryCategoryRepository,
)


class TestUpdateCategoryIntegration:
    def test_should_update_category_name_and_description(self):
        category = Category(name="Anime", description="Jujutsu Kaisen")
        repository = InMemoryCategoryRepository()
        use_case = UpdateCategory(repository)

        repository.save(category)

        input = Input(
            id=category.id,
            name="Série",
            desctiption="The Office",
        )

        use_case.execute(input)

        updated_category = repository.get(category.id)

        assert updated_category.name == "Série"
        assert updated_category.description == "The Office"

    def test_should_deactivate_category(self):
        category = Category(name="Anime", description="Jujutsu Kaisen")
        repository = InMemoryCategoryRepository()
        use_case = UpdateCategory(repository)

        repository.save(category)

        input = Input(
            id=category.id,
            is_active=False,
        )

        use_case.execute(input)

        updated_category = repository.get(category.id)

        assert updated_category.is_active is False

    def test_should_activate_category(self):
        category = Category(name="Anime", description="Jujutsu Kaisen", is_active=False)
        repository = InMemoryCategoryRepository()

        repository.save(category)

        use_case = UpdateCategory(repository)

        input = Input(
            id=category.id,
            is_active=True,
        )

        use_case.execute(input)

        updated_category = repository.get(category.id)

        assert updated_category.is_active is True
