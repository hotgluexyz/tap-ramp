"""Tests standard tap features using the built-in SDK tests library."""

import datetime
import json
import os
from unittest.mock import MagicMock

import pytest
from hotglue_singer_sdk.testing import get_standard_tap_tests

from tap_ramp.streams import BillsStream
from tap_ramp.tap import TapRamp

_secrets_config = os.path.join(os.path.dirname(__file__), "../../.secrets/config.json")


@pytest.fixture
def sample_config():
    if not os.path.exists(_secrets_config):
        pytest.skip("Secrets file not found; skipping integration tests.")
    with open(_secrets_config) as f:
        config = json.load(f)
    return {
        **config,
        "start_date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


@pytest.fixture
def tap():
    return TapRamp(
        config={"client_id": "x", "client_secret": "y"},
        validate_config=False,
    )


def test_get_next_page_token_extracts_start_cursor_from_url(tap):
    stream = BillsStream(tap=tap)
    response = MagicMock()
    response.json.return_value = {
        "data": [],
        "page": {
            "next": (
                "https://api.ramp.com/developer/v1/bills?"
                "page_size=100&from_created_at=2015-01-01T00%3A00%3A00Z&"
                "start=cursor-token-value"
            ),
        },
    }

    assert stream.get_next_page_token(response, previous_token=None) == "cursor-token-value"


def test_get_next_page_token_returns_none_when_no_next_page(tap):
    stream = BillsStream(tap=tap)
    response = MagicMock()
    response.json.return_value = {"data": [], "page": {"next": None}}

    assert stream.get_next_page_token(response, previous_token=None) is None


def test_standard_tap_tests(sample_config):
    tests = get_standard_tap_tests(TapRamp, config=sample_config)
    for test in tests:
        test()
