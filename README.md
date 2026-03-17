# tap-ramp

`tap-ramp` is a Singer tap for [Ramp](https://ramp.com), a corporate card and spend management platform.

Built with the [Hotglue Singer SDK](https://github.com/hotgluexyz/HotglueSingerSDK) for Singer Taps.

## Installation

```bash
pip install tap-ramp
```

Or install from git:

```bash
pip install git+https://github.com/hotgluexyz/tap-ramp.git
```

## Configuration

| Setting | Required | Description |
|---|---|---|
| `client_id` | Yes | OAuth2 client ID from the Ramp developer portal |
| `client_secret` | Yes | OAuth2 client secret from the Ramp developer portal |
| `start_date` | No | ISO 8601 datetime string; only records created at or after this date will be synced |

Example `config.json`:

```json
{
  "client_id": "<your-client-id>",
  "client_secret": "<your-client-secret>",
  "start_date": "2020-01-01T00:00:00Z"
}
```

Run `tap-ramp --about` to see all available settings.

## Source Authentication and Authorization

Ramp uses **OAuth 2.0 client credentials** flow. To obtain credentials:

1. Log in to the [Ramp Developer Portal](https://demo.ramp.com/developer/apps).
2. Create a new OAuth application.
3. Copy the **Client ID** and **Client Secret**.
4. Ensure the application has the `bills:read` scope enabled.

The tap exchanges credentials for a bearer token at `https://api.ramp.com/developer/v1/token` using HTTP Basic auth.

## Supported Streams

| Stream | Replication Key | Primary Key | Description |
|---|---|---|---|
| `bills` | `created_at` | `id` | All bills (accounts payable) in the Ramp account |
| `attachments` | — (full refresh) | `bill_id`, `url` | Invoice PDF URLs extracted from each bill |

## Usage

```bash
# Check version
tap-ramp --version

# Show help
tap-ramp --help

# Discover streams and output catalog
tap-ramp --config config.json --discover

# Run a full sync
tap-ramp --config config.json --catalog catalog.json
```

## Developer Resources

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install in editable mode with dev dependencies
pip install -e .
pip install ruff pytest

# Run linter
ruff check .

# Run tests
pytest tap_ramp/tests/
```
