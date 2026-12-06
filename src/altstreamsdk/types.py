# Import modules
from typing import TypeAlias

import httpx

QueryParams: TypeAlias = httpx.QueryParams | dict[str, str | int | float | bool | None]
Headers: TypeAlias = httpx.Headers | dict[str, str]
