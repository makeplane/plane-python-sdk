"""HTTP plumbing for api_v2: URL building, auth, retry, problem+json decoding."""

from collections.abc import Mapping
from typing import Any
from urllib.parse import urlsplit

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ....config import Configuration
from ....errors import PlaneError
from .errors import PlaneAPIError, PQLConfirmationError

API_V2_PREFIX = "/api/v2"


class V2Transport:
    """One session shared by every v2 resource on a client."""

    def __init__(self, config: Configuration) -> None:
        self.config = config
        self.session = requests.Session()
        if config.retry:
            retry = Retry(
                total=config.retry.total,
                backoff_factor=config.retry.backoff_factor,
                status_forcelist=list(config.retry.status_forcelist),
                allowed_methods=config.retry.allowed_methods,
                respect_retry_after_header=True,
                raise_on_status=False,
            )
            adapter = HTTPAdapter(max_retries=retry)
            self.session.mount("http://", adapter)
            self.session.mount("https://", adapter)

    def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        require_pql_confirmation: bool = False,
    ) -> Any:
        payload, _ = self.request_with_status(
            method, path, params=params, json=json, require_pql_confirmation=require_pql_confirmation
        )
        return payload

    def request_with_status(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        idempotency_key: str | None = None,
        require_pql_confirmation: bool = False,
    ) -> tuple[Any, int]:
        response = self._send(method, path, params=params, json=json, idempotency_key=idempotency_key)
        payload = self._handle(response)
        if require_pql_confirmation and response.headers.get("X-Plane-PQL-Applied") != "true":
            raise PQLConfirmationError("Plane API did not confirm the PQL filter. Upgrade the API.")
        return payload, response.status_code

    def get_redirect_location(self, path: str) -> str:
        """Read a bodyless 302 from Plane without following it."""
        try:
            response = self._send("GET", path, allow_redirects=False)
        except (requests.exceptions.InvalidURL, ValueError):
            raise PlaneError("Invalid download redirect.") from None

        if response.status_code != 302:
            if not 200 <= response.status_code < 300:
                self._handle(response)
            raise PlaneError("Expected a download redirect (HTTP 302).", response.status_code)

        location = response.headers.get("Location")
        if not location:
            raise PlaneError("Download redirect is missing the Location header.", 302)
        try:
            target = urlsplit(location)
            valid = (
                target.scheme in ("http", "https")
                and target.hostname
                and target.port != 0
                and target.username is None
                and not target.fragment
                and not any(char.isspace() or ord(char) < 32 for char in location)
            )
        except ValueError:
            valid = False
        if not valid:
            raise PlaneError("Invalid download redirect Location.", 302)
        return location

    def _send(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        allow_redirects: bool = True,
        idempotency_key: str | None = None,
    ) -> requests.Response:
        headers = self._headers()
        if idempotency_key is not None:
            headers["Idempotency-Key"] = idempotency_key
        return self.session.request(
            method,
            f"{self.config.api_root}{API_V2_PREFIX}{path}",
            headers=headers,
            params=params,
            json=json,
            timeout=self.config.timeout,
            allow_redirects=allow_redirects,
        )

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        if self.config.api_key:
            headers["X-Api-Key"] = self.config.api_key
        if self.config.access_token:
            headers["Authorization"] = f"Bearer {self.config.access_token}"
        return headers

    def _handle(self, response: requests.Response) -> Any:
        if response.status_code == 204 or not response.content:
            if 200 <= response.status_code < 300:
                return None
        if 200 <= response.status_code < 300:
            return response.json()
        try:
            payload: Any = response.json()
        except ValueError:
            payload = response.text
        raise PlaneAPIError.from_payload(response.status_code, payload)
