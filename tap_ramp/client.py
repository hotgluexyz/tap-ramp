"""REST client handling, including RampStream base class."""

from typing import Any, Dict, Optional

from hotglue_singer_sdk.streams import RESTStream
from memoization import cached

from tap_ramp.auth import RampAuthenticator


class RampStream(RESTStream):
    """Ramp stream class (base)."""

    url_base = "https://api.ramp.com"
    primary_keys = ["id"]
    replication_key = "created_at"
    replication_format = "%Y-%m-%dT%H:%M:%SZ"
    records_jsonpath = "$.data[*]"
    next_page_token_jsonpath = "$.page.next"
    limit = 100

    @property
    @cached
    def authenticator(self) -> RampAuthenticator:
        """Return a new authenticator object."""
        return RampAuthenticator.create_for_stream(self)

    def get_url_params(
        self, context: Optional[dict], next_page_token: Optional[Any]
    ) -> Dict[str, Any]:
        """Return a dictionary of values to be used in URL parameterization."""
        params: dict = {}
        if next_page_token:
            params["start"] = next_page_token
        if self.limit:
            params["page_size"] = self.limit
        if self.replication_key and context is not None:
            start_date = self.get_starting_time(context, is_inclusive=True)
            if start_date:
                params["from_created_at"] = start_date.strftime(self.replication_format)
        return params
