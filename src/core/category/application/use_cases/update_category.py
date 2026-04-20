from dataclasses import dataclass
from uuid import UUID

from src.core.category.application.exceptions.exceptions import (
    CategoryNotFound,
)
from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)


@dataclass
class Input:
    id: UUID
    name: str | None = None
    desctiption: str | None = None
    is_active: bool | None = None


class UpdateCategory:
    def __init__(self, repository: CategoryRepositoryInterface):
        self.repository = repository

    def execute(self, input: Input) -> None:
        category = self.repository.get(input.id)

        if not category:
            raise CategoryNotFound("Category not found")

        category.update(
            name=input.name or category.name,
            description=input.desctiption or category.description,
        )

        if input.is_active is not None:
            category.activate() if input.is_active else category.deactivate()

        self.repository.update(category)
