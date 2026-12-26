"""Diagnostics support for Tado Auto-Assist."""

from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN

TO_REDACT = {
    "username",
    "password",
    "email",
    "token",
    "access_token",
    "refresh_token",
    "api_key",
    "client_secret",
    "secret",
    "authorization",
    "home_id",
}
ISSUE_KEYS_TO_REDACT = TO_REDACT | {"entry_title"}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return redacted diagnostics for a Tado Auto-Assist config entry."""
    coordinator = hass.data.get(DOMAIN, {}).get(entry.entry_id)
    raw_data = getattr(coordinator, "data", None)
    return {
        "entry": {
            "entry_id": entry.entry_id,
            "version": entry.version,
            "domain": entry.domain,
            "data": async_redact_data(dict(entry.data), TO_REDACT),
            "options": async_redact_data(dict(entry.options), TO_REDACT),
        },
        "coordinator_data": async_redact_data(raw_data, TO_REDACT)
        if isinstance(raw_data, dict)
        else None,
    }
