from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.agent import AsyncAgent
from .apis.config import AsyncConfig
from .apis.contact import AsyncContact
from .apis.contacts import AsyncContacts
from .apis.dataflow_endpoint_group import AsyncDataflowEndpointGroup
from .apis.ephemerides import AsyncEphemerides
from .apis.ephemeris import AsyncEphemeris
from .apis.groundstation import AsyncGroundstation
from .apis.minute_usage import AsyncMinuteUsage
from .apis.missionprofile import AsyncMissionprofile
from .apis.operations import AsyncOperations
from .apis.satellite import AsyncSatellite
from .apis.tags import AsyncTags
from .apis.versions import AsyncVersions
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGroundStationClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonGroundStationClient(BaseAmazonGroundStationClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonGroundStationClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_GROUND_STATION_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def agent(self) -> AsyncAgent:
        return AsyncAgent(self._raw_client, self._server, self._auth)

    @cached_property
    def config(self) -> AsyncConfig:
        return AsyncConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def contact(self) -> AsyncContact:
        return AsyncContact(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> AsyncContacts:
        return AsyncContacts(self._raw_client, self._server, self._auth)

    @cached_property
    def dataflow_endpoint_group(self) -> AsyncDataflowEndpointGroup:
        return AsyncDataflowEndpointGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def ephemerides(self) -> AsyncEphemerides:
        return AsyncEphemerides(self._raw_client, self._server, self._auth)

    @cached_property
    def ephemeris(self) -> AsyncEphemeris:
        return AsyncEphemeris(self._raw_client, self._server, self._auth)

    @cached_property
    def groundstation(self) -> AsyncGroundstation:
        return AsyncGroundstation(self._raw_client, self._server, self._auth)

    @cached_property
    def minute_usage(self) -> AsyncMinuteUsage:
        return AsyncMinuteUsage(self._raw_client, self._server, self._auth)

    @cached_property
    def missionprofile(self) -> AsyncMissionprofile:
        return AsyncMissionprofile(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def satellite(self) -> AsyncSatellite:
        return AsyncSatellite(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def versions(self) -> AsyncVersions:
        return AsyncVersions(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonGroundStationClient
