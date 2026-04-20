from dataclasses import dataclass
from uuid import UUID

from src.core.category.application.exceptions.exceptions import CategoryNotFound
from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)


@dataclass
class Input:
    id: UUID


class DeleteCategory:
    def __init__(self, repository: CategoryRepositoryInterface):
        self.repository = repository

    def execute(self, input: Input) -> None:
        category = self.repository.get(input.id)

        if not category:
            raise CategoryNotFound(f"Category with ID {input.id} not found")

        self.repository.delete(input.id)
