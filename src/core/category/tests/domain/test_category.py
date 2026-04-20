from uuid import UUID

import pytest

from src.core.category.domain.category import Category


class TestCategory:
    def test_name_is_not_provided(self):
        with pytest.raises(
            ValueError, match="missing 1 required positional argument: 'name'"
        ):
            Category()

    def test_name_must_have_less_than_256_characters(self):
        with pytest.raises(ValueError, match="name must have less than 256 characters"):
            Category(name="a" * 256)

    def test_category_must_be_created_with_id_as_uuid_by_default(self):
        category = Category(name="Anime")
        assert isinstance(category.id, UUID)

    def test_category_must_be_created_with_valid_uuid(self):
        with pytest.raises(ValueError, match="id must be a valid UUID"):
            Category(name="Anime", id="invalid-uuid")


class TestCategoryUpdate:
    def test_update_category_with_invalid_name(self):
        category = Category(name="Anime")

        with pytest.raises(ValueError, match="name must have less than 256 characters"):
            category.update(name="a" * 256)

    def test_update_category_with_none_name(self):
        category = Category(name="Anime")

        with pytest.raises(
            ValueError, match="missing 1 required positional argument: 'name'"
        ):
            category.update()

    def test_update_category_with_valid_name(self):
        category = Category(name="Anime")
        category.update(name="New Anime")

        assert category.name == "New Anime"


class TestCategoryActivateDeactivate:
    def test_activate_category(self):
        category = Category(name="Anime", is_active=False)
        category.activate()
        assert category.is_active

    def test_deactivate_category(self):
        category = Category(name="Anime", is_active=True)
        category.deactivate()
        assert not category.is_active


class TestEquality:
    def test_categories_with_same_id_are_equal(self):
        comon_id = UUID("12345678-1234-5678-1234-567812345678")
        category1 = Category(name="Anime", id=comon_id)
        category2 = Category(name="Anime", id=comon_id)

        assert category1 == category2

    def test_categories_with_different_ids_are_not_equal(self):
        category1 = Category(name="Anime")
        category2 = Category(name="Anime")

        assert category1 != category2

    def test_comparing_category_with_non_category_raises_exception(self):
        class NotACategory:
            pass

        category = Category(name="Anime")
        not_a_category = NotACategory()

        with pytest.raises(
            ValueError, match="Cannot compare Category with non-Category object"
        ):
            category == not_a_category

    def test_comparing_category_with_non_category_raises_exception_on_inequality(self):
        comon_id = UUID("12345678-1234-5678-1234-567812345678")

        class NotACategory:
            pass

        category = Category(name="Anime", id=comon_id)
        not_a_category = NotACategory()
        not_a_category.id = comon_id

        with pytest.raises(
            ValueError, match="Cannot compare Category with non-Category object"
        ):
            category == not_a_category
