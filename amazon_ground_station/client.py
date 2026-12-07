from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.agent import Agent
from .apis.config import Config
from .apis.contact import Contact
from .apis.contacts import Contacts
from .apis.dataflow_endpoint_group import DataflowEndpointGroup
from .apis.ephemerides import Ephemerides
from .apis.ephemeris import Ephemeris
from .apis.groundstation import Groundstation
from .apis.minute_usage import MinuteUsage
from .apis.missionprofile import Missionprofile
from .apis.operations import Operations
from .apis.satellite import Satellite
from .apis.tags import Tags
from .apis.versions import Versions
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGroundStationClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonGroundStationClient(BaseAmazonGroundStationClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def agent(self) -> Agent:
        return Agent(self._raw_client, self._server, self._auth)

    @cached_property
    def config(self) -> Config:
        return Config(self._raw_client, self._server, self._auth)

    @cached_property
    def contact(self) -> Contact:
        return Contact(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> Contacts:
        return Contacts(self._raw_client, self._server, self._auth)

    @cached_property
    def dataflow_endpoint_group(self) -> DataflowEndpointGroup:
        return DataflowEndpointGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def ephemerides(self) -> Ephemerides:
        return Ephemerides(self._raw_client, self._server, self._auth)

    @cached_property
    def ephemeris(self) -> Ephemeris:
        return Ephemeris(self._raw_client, self._server, self._auth)

    @cached_property
    def groundstation(self) -> Groundstation:
        return Groundstation(self._raw_client, self._server, self._auth)

    @cached_property
    def minute_usage(self) -> MinuteUsage:
        return MinuteUsage(self._raw_client, self._server, self._auth)

    @cached_property
    def missionprofile(self) -> Missionprofile:
        return Missionprofile(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def satellite(self) -> Satellite:
        return Satellite(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def versions(self) -> Versions:
        return Versions(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonGroundStationClient
