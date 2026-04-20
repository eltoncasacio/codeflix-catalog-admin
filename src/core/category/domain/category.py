from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class Category:
    name: str = None
    description: str = ""
    is_active: bool = True
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self):
        self.validate()

    def __str__(self):
        return f"ID:{self.id} - Name: {self.name}"

    def __repr__(self):
        return f"ID:{self.id} - Name: {self.name}"

    def __eq__(self, value):
        if not isinstance(value, Category):
            raise ValueError("Cannot compare Category with non-Category object")

        return self.id == value.id

    @staticmethod
    def validate_name(name: str):
        if not name:
            raise ValueError("missing 1 required positional argument: 'name'")

        if len(name) > 255:
            raise ValueError("name must have less than 256 characters")

    def validate(self):
        Category.validate_name(self.name)

        if not UUID.__instancecheck__(self.id):
            raise ValueError("id must be a valid UUID")

    def update(self, name=None, description=""):
        Category.validate_name(name)

        self.name = name
        self.description = description

    def activate(self):
        self.validate()
        self.is_active = True

    def deactivate(self):
        self.validate()
        self.is_active = False
