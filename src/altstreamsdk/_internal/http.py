# Import modules
from types import TracebackType
from typing import Self

import httpx

from altstreamsdk.types import Headers, QueryParams


class HTTPClient:
    BASE_URL = "https://altstream.online/api/"

    def __init__(self, timeout: float = 30.0, transport: httpx.AsyncBaseTransport | None = None) -> None:
        self._client = httpx.AsyncClient(base_url=self.BASE_URL, timeout=timeout, transport=transport, headers={"Accept": "application/json", "User-Agent": "AltStreamSDK"})

    # Send HTTP request
    async def _request(self, method: str, endpoint: str, *, params: QueryParams | None = None, json: object = None, headers: Headers | None = None) -> httpx.Response:
        response = await self._client.request(method, endpoint, params=params, json=json, headers=headers)
        response.raise_for_status()
        return response

    # GET request
    async def get(self, endpoint: str, *, params: QueryParams | None = None, headers: Headers | None = None) -> httpx.Response:
        return await self._request("GET", endpoint, params=params, headers=headers)

    # POST request
    async def post(self, endpoint: str, *, params: QueryParams | None = None, json: object = None, headers: Headers | None = None) -> httpx.Response:
        return await self._request("POST", endpoint, params=params, json=json, headers=headers)

    # PUT request
    async def put(self, endpoint: str, *, params: QueryParams | None = None, json: object = None, headers: Headers | None = None) -> httpx.Response:
        return await self._request("PUT", endpoint, params=params, json=json, headers=headers)

    # PATCH request
    async def patch(self, endpoint: str, *, params: QueryParams | None = None, json: object = None, headers: Headers | None = None) -> httpx.Response:
        return await self._request("PATCH", endpoint, params=params, json=json, headers=headers)

    # DELETE request
    async def delete(self, endpoint: str, *, params: QueryParams | None = None, json: object = None, headers: Headers | None = None) -> httpx.Response:
        return await self._request("DELETE", endpoint, params=params, json=json, headers=headers)

    # Close HTTP client
    async def close(self) -> None:
        await self._client.aclose()

    # Asynchronous context management
    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: type[BaseException] | None, exc_value: BaseException | None, traceback: TracebackType | None) -> None:
        await self.close()
