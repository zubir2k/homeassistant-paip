"""Tests for PAIP diagnostics."""
from __future__ import annotations

from homeassistant.components.diagnostics import REDACTED
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.paip.const import (
    CONF_ACCOUNT_NUMBER,
    CONF_ACCOUNTS,
    CONF_NICKNAME,
    DOMAIN,
)
from custom_components.paip.diagnostics import async_get_config_entry_diagnostics
from tests.conftest import TEST_ACCOUNT


async def test_diagnostics_redacts_account_pii(
    hass: HomeAssistant, mock_client
) -> None:
    """Test diagnostics anonymizes account keys and redacts personal details."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id=DOMAIN,
        data={
            CONF_ACCOUNTS: [
                {CONF_ACCOUNT_NUMBER: TEST_ACCOUNT, CONF_NICKNAME: "Home"}
            ]
        },
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    diag = await async_get_config_entry_diagnostics(hass, entry)

    assert "account_1" in diag["accounts"]
    assert TEST_ACCOUNT not in diag["accounts"]
    assert diag["accounts"]["account_1"]["account_number"] == REDACTED
    assert diag["accounts"]["account_1"]["owner_name"] == REDACTED
    assert TEST_ACCOUNT not in str(diag)
