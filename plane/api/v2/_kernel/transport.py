"""HTTP plumbing for api_v2: URL building, auth, retry, problem+json decoding."""

import mimetypes
from collections.abc import Collection, Mapping
from email.message import Message
from typing import Any, NamedTuple
from urllib.parse import urlsplit

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ....config import Configuration
from ....errors import PlaneError
from .errors import PlaneAPIError, PQLConfirmationError

API_V2_PREFIX = "/api/v2"


class DownloadedAsset(NamedTuple):
    data: bytes
    content_type: str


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
            method,
            path,
            params=params,
            json=json,
            require_pql_confirmation=require_pql_confirmation,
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
        response = self._send(
            method, path, params=params, json=json, idempotency_key=idempotency_key
        )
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
        except requests.RequestException:
            raise PlaneError("Failed to request a download redirect from Plane.") from None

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

    def download_from_storage(
        self,
        location: str,
        *,
        label: str,
        max_bytes: int | None = None,
        allowed_content_types: Collection[str] | None = None,
    ) -> DownloadedAsset:
        """Fetch a signed URL with a fresh session and a limit on decoded bytes."""
        try:
            with requests.Session() as storage:
                # Avoid ambient netrc credentials as well as Plane's auth and cookies.
                storage.auth = lambda request: request
                with storage.get(
                    location, timeout=self.config.timeout, allow_redirects=False, stream=True
                ) as response:
                    if response.status_code != 200:
                        raise PlaneError(
                            f"{label} storage returned HTTP {response.status_code}.",
                            response.status_code,
                        )
                    content_type = response.headers.get("Content-Type", "").split(";", 1)[0]
                    content_type = content_type.strip().lower()
                    if not content_type and allowed_content_types is not None:
                        disposition = Message()
                        disposition["Content-Disposition"] = response.headers.get(
                            "Content-Disposition", ""
                        )
                        content_type = (
                            mimetypes.guess_type(disposition.get_filename() or "")[0] or ""
                        )
                    if (
                        allowed_content_types is not None
                        and content_type not in allowed_content_types
                    ):
                        supported = ", ".join(sorted(allowed_content_types))
                        raise PlaneError(
                            f"Unsupported content type {content_type or 'unknown'!r}. "
                            f"Supported: {supported}."
                        )

                    payload = bytearray()
                    for chunk in response.iter_content(chunk_size=64 * 1024):
                        if max_bytes is not None and len(payload) + len(chunk) > max_bytes:
                            raise PlaneError(f"{label} exceeds the {max_bytes} byte limit.")
                        payload.extend(chunk)
                    return DownloadedAsset(bytes(payload), content_type)
        except requests.RequestException:
            # Requests exceptions may contain the presigned URL.
            raise PlaneError(f"Failed to fetch {label.lower()} content from storage.") from None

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
