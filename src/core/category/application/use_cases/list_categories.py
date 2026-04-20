from dataclasses import dataclass

from src.core.category.application.interfaces.category_repository_interface import (
    CategoryRepositoryInterface,
)


@dataclass
class Input:
    pass


@dataclass
class OutputCategory:
    id: str
    name: str
    description: str
    is_active: bool


@dataclass
class Output:
    data: list[OutputCategory]


class ListCategoriesUseCase:
    def __init__(self, repository: CategoryRepositoryInterface):
        self.repository = repository

    def execute(self, input: Input | None = None) -> Output:
        categories = self.repository.list()

        output_categories = [
            OutputCategory(
                id=category.id,
                name=category.name,
                description=category.description,
                is_active=category.is_active,
            )
            for category in categories
        ]

        return Output(data=output_categories)
