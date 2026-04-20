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


@dataclass
class Output:
    id: UUID
    name: str
    description: str
    is_active: bool


class GetCategory:
    def __init__(self, repository: CategoryRepositoryInterface):
        self.repository = repository

    def execute(self, input: Input) -> Output:
        category = self.repository.get(input.id)

        if not category:
            raise CategoryNotFound("Category not found")

        return Output(
            id=category.id,
            name=category.name,
            description=category.description,
            is_active=category.is_active,
        )
