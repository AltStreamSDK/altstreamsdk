# Import modules
import json

import httpx
import pytest

from altstreamsdk._internal.http import HTTPClient


# Test API endpoint routing
@pytest.mark.parametrize("endpoint", ["v1/channels/cyan__wolf", "v2/chat", "status"])
async def test_get(endpoint: str) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert str(request.url) == f"https://altstream.online/api/{endpoint}"
        return httpx.Response(200, json={"success": True})

    async with HTTPClient(transport=httpx.MockTransport(handler)) as client:
        response = await client.get(endpoint)

    assert response.status_code == 200
    assert response.json() == {"success": True}


# Test query parameters
@pytest.mark.parametrize("params", [{"channel": "cyan__wolf", "limit": 15}, httpx.QueryParams({"channel": "cyan__wolf", "limit": 15})])
async def test_request_params(params: httpx.QueryParams) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.params["channel"] == "cyan__wolf"
        assert request.url.params["limit"] == "15"
        return httpx.Response(200, json=[])

    async with HTTPClient(transport=httpx.MockTransport(handler)) as client:
        await client.get("v2/chat", params=httpx.QueryParams({"channel": "cyan__wolf", "limit": 15}))


# Test HTTP methods with JSON bodies
@pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
async def test_request_body(method: str) -> None:
    data = {"channel": "cyan__wolf", "message": "Hello!"}
    headers = httpx.Headers({"Authorization": "Bearer test_token"})

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == method
        assert request.headers["Authorization"] == "Bearer test_token"
        assert json.loads(request.content) == data
        return httpx.Response(200, json={"success": True})

    async with HTTPClient(transport=httpx.MockTransport(handler)) as client:
        methods = {"POST": client.post, "PUT": client.put, "PATCH": client.patch, "DELETE": client.delete}
        response = await methods[method]("v2/chat", json=data, headers=headers)

    assert response.status_code == 200
    assert response.json() == {"success": True}


# Test HTTP errors
@pytest.mark.parametrize("status_code", [400, 401, 403, 404, 429, 500, 503])
async def test_http_error(status_code: int) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status_code)

    async with HTTPClient(transport=httpx.MockTransport(handler)) as client:
        with pytest.raises(httpx.HTTPStatusError) as error:
            await client.get("v1/channels/cyan__wolf")

    assert error.value.response.status_code == status_code


# Test connection cleanup
async def test_close() -> None:
    client = HTTPClient()
    await client.close()
    assert client._client.is_closed


# Test asynchronous context management
async def test_context_manager() -> None:
    async with HTTPClient() as client:
        assert not client._client.is_closed

    assert client._client.is_closed
