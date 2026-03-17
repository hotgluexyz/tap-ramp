"""Ramp Authentication."""

import requests

from hotglue_singer_sdk.authenticators import OAuthAuthenticator, SingletonMeta
from hotglue_singer_sdk.helpers._util import utc_now


class RampAuthenticator(OAuthAuthenticator, metaclass=SingletonMeta):
    """Authenticator for Ramp OAuth2 client_credentials."""

    @property
    def oauth_request_body(self) -> dict:
        """Form body for token request."""
        return {
            "grant_type": "client_credentials",
            "scope": "bills:read",
        }

    def update_access_token(self) -> None:
        """Fetch a new access token using HTTP Basic auth (client_id:client_secret)."""
        request_time = utc_now()
        token_response = requests.post(
            self.auth_endpoint,
            data=self.oauth_request_body,
            auth=(self.config["client_id"], self.config["client_secret"]),
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        try:
            token_response.raise_for_status()
            self.logger.info("OAuth authorization attempt was successful.")
        except Exception as ex:
            raise RuntimeError(
                f"Failed OAuth login, response was '{token_response.json()}'. {ex}"
            )
        token_json = token_response.json()
        self.access_token = token_json["access_token"]
        self.expires_in = token_json.get("expires_in", self._default_expiration) + int(
            request_time.timestamp()
        )
        self.last_refreshed = request_time

    @classmethod
    def create_for_stream(cls, stream) -> "RampAuthenticator":
        return cls(
            stream=stream,
            auth_endpoint="https://api.ramp.com/developer/v1/token",
        )
