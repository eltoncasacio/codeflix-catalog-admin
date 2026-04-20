from dataclasses import dataclass
from uuid import UUID

from src.core.category.application.exceptions.exceptions import (
    InvalidCategoryParameters,
)
from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)
from src.core.category.domain.category import Category


@dataclass
class Input:
    name: str
    description: str = ""
    is_active: bool = True


@dataclass
class Output:
    id: UUID


class CreateCategory:
    def __init__(self, repository: CategoryRepositoryInterface):
        self.repository = repository

    def execute(self, input: Input) -> Output:
        try:
            category = Category(
                name=input.name,
                description=input.description,
                is_active=input.is_active,
            )
        except ValueError as err:
            raise InvalidCategoryParameters(err)

        self.repository.save(category)
        return Output(id=category.id)
