# Import modules
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class AltStreamModel(BaseModel):
    """Base model for AltStream API responses."""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True, extra="ignore")
