# Import modules
from altstreamsdk.models.base import AltStreamModel


class ExampleModel(AltStreamModel):
    display_name: str
    is_live: bool


# Test camelCase input
def test_camel_case() -> None:
    model = ExampleModel.model_validate({"displayName": "Cyan Wolf", "isLive": True})

    assert model.display_name == "Cyan Wolf"
    assert model.is_live is True


# Test snake_case input
def test_snake_case() -> None:
    model = ExampleModel(display_name="Cyan Wolf", is_live=True)

    assert model.display_name == "Cyan Wolf"
    assert model.is_live is True


# Test unknown fields
def test_extra_fields() -> None:
    model = ExampleModel.model_validate({"displayName": "Cyan Wolf", "isLive": True, "unknownField": 123})

    assert not hasattr(model, "unknown_field")
    assert not hasattr(model, "unknownField")


# Test Python serialization
def test_serialization() -> None:
    model = ExampleModel(display_name="Cyan Wolf", is_live=True)

    assert model.model_dump() == {"display_name": "Cyan Wolf", "is_live": True}


# Test API serialization
def test_alias_serialization() -> None:
    model = ExampleModel(display_name="Cyan Wolf", is_live=True)

    assert model.model_dump(by_alias=True) == {"displayName": "Cyan Wolf", "isLive": True}
