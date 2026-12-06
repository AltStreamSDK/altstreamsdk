# Import modules
import pytest

from altstreamsdk import AltStreamClient
from altstreamsdk._internal.http import HTTPClient
from altstreamsdk.resources import Channels


# Test client initialization
async def test_initialization() -> None:
    async with AltStreamClient() as client:
        assert isinstance(client._http, HTTPClient)


# Test custom timeout
async def test_timeout() -> None:
    async with AltStreamClient(timeout=15.0) as client:
        assert client._http._client.timeout.connect == 15.0


# Test connection cleanup
async def test_close() -> None:
    client = AltStreamClient()
    await client.close()
    assert client._http._client.is_closed


# Test asynchronous context management
async def test_context_manager() -> None:
    async with AltStreamClient() as client:
        assert not client._http._client.is_closed

    assert client._http._client.is_closed


# Test connection cleanup after exception
async def test_context_manager_exception() -> None:
    client = AltStreamClient()

    with pytest.raises(RuntimeError):
        async with client:
            raise RuntimeError("Test exception")

    assert client._http._client.is_closed


# Test resource initialization
async def test_resources() -> None:
    async with AltStreamClient() as client:
        assert isinstance(client.channels, Channels)
        assert client.channels._http is client._http
