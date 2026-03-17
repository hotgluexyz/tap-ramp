"""Tests standard tap features using the built-in SDK tests library."""

import datetime
import json
import os

from hotglue_singer_sdk.testing import get_standard_tap_tests

from tap_ramp.tap import TapRamp

_secrets_config = os.path.join(os.path.dirname(__file__), "../../.secrets/config.json")

with open(_secrets_config) as f:
    _config = json.load(f)

SAMPLE_CONFIG = {
    **_config,
    "start_date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}


def test_standard_tap_tests():
    """Run standard tap tests from the SDK."""
    tests = get_standard_tap_tests(TapRamp, config=SAMPLE_CONFIG)
    for test in tests:
        test()
