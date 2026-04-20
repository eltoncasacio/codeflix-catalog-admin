from uuid import UUID

from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.domain.category import Category


class InMemoryCategoryRepository(CategoryRepositoryInterface):
    def __init__(self, categories=None):
        self.categories = categories or []

    def save(self, category: Category):
        self.categories.append(category)

    def get(self, id: UUID) -> Category | None:
        for category in self.categories:
            if category.id == id:
                return category

        return None

    def delete(self, id: UUID) -> None:
        self.categories = [
            category for category in self.categories if category.id != id
        ]

    def update(self, category: Category) -> None:
        for index, existing_category in enumerate(self.categories):
            if existing_category.id == category.id:
                self.categories[index] = category
                return

    def list(self) -> list[Category]:
        return [category for category in self.categories]
