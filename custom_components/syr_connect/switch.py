"""Switch platform for SYR Connect integration."""

from dataclasses import replace
import logging
from typing import Any, override

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import EntityCategory
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .aiosyrconnect import (
    LEAK_PROTECTION_PROFILES,
    SyrConnectError,
    build_flag_command,
    filling_refusal,
    is_flag_enabled,
)
from .const import DOMAIN
from .coordinator import SyrConnectConfigEntry, SyrConnectDataUpdateCoordinator
from .data import SyrConnectDevice
from .entity import SyrConnectEntity, async_add_device_entities
from .helpers.device import get_device_model
from .helpers.profile import get_inactive_profile_keys, get_model_supported_keys
from .helpers.registry import build_unique_id, find_entity_id, registry_cleanup

_LOGGER = logging.getLogger(__name__)

# Limit parallel updates to avoid overwhelming the API
PARALLEL_UPDATES = 1


# Flags of the leak protection profiles 1-8 that are switches: key without the number
# of the profile
_SYR_CONNECT_SWITCH_PROFILE_KEYS = (
    "getPB",
    "getPM",
    "getPW",
)


def _profile_descriptions(
    template: SwitchEntityDescription,
) -> tuple[SwitchEntityDescription, ...]:
    """Return the descriptions of one flag of the leak protection profiles 1-8.

    The eight profiles have the same flags, with the profile number appended to the
    key: getPB1-getPB8, getPM1-getPM8, ...

    Args:
        template: Description of the flag; its key is the key without the number
    """
    return tuple(
        replace(template, key=f"{template.key}{number}")
        for number in LEAK_PROTECTION_PROFILES
    )


# Descriptions of all switches (boolean get<KEY>/set<KEY> settings)
_SYR_CONNECT_SWITCH_TYPES: tuple[SwitchEntityDescription, ...] = (
    SwitchEntityDescription(
        key="getBPB",  # Profile change by button allowed (0 = blocked, 1 = allowed)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getBSA",  # Floor sensor monitoring
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getBUZ",  # Buzzer on/off
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getDFI",  # Filling mode enabled flag (Conel Clear Pro Fill)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getFD1",  # Stagnation flushing disabled flag (HygBox)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getFD2",  # Temperature flushing disabled flag (HygBox)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getFD3",  # Periodic flushing disabled flag (HygBox)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getIFL",  # Initial filling active flag (All-in-One+, MuCo filling)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getMFL",  # Manual filling active flag (All-in-One+)
        entity_category=EntityCategory.CONFIG,
    ),
    *_profile_descriptions(
        SwitchEntityDescription(
            key="getPB",  # Buzzer of the leak protection profile
            entity_category=EntityCategory.CONFIG,
        )
    ),
    *_profile_descriptions(
        SwitchEntityDescription(
            key="getPM",  # Microleakage test of the leak protection profile
            entity_category=EntityCategory.CONFIG,
        )
    ),
    *_profile_descriptions(
        SwitchEntityDescription(
            key="getPW",  # Leak warning of the leak protection profile
            entity_category=EntityCategory.CONFIG,
        )
    ),
    SwitchEntityDescription(
        key="getSSA",  # Automatic backwash enabled flag (RSA)
        entity_category=EntityCategory.CONFIG,
    ),
    SwitchEntityDescription(
        key="getSSE",  # Backwash reminder enabled flag (RSA)
        entity_category=EntityCategory.CONFIG,
    ),
)

_SYR_CONNECT_SWITCH_DESCRIPTIONS: dict[str, SwitchEntityDescription] = {
    description.key: description for description in _SYR_CONNECT_SWITCH_TYPES
}


async def async_setup_entry(
    hass: HomeAssistant,
    entry: SyrConnectConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up boolean switch entities (e.g. getBUZ, getDFI)."""
    coordinator = entry.runtime_data

    registry_cleanup(
        hass,
        coordinator.data,
        "switch",
        allowed_keys=set(),
        entry_id=coordinator.entry_id,
    )

    async_add_device_entities(
        entry,
        coordinator,
        async_add_entities,
        lambda device: _build_device_switches(hass, coordinator, device),
    )


def _build_device_switches(
    hass: HomeAssistant,
    coordinator: SyrConnectDataUpdateCoordinator,
    device: SyrConnectDevice,
) -> list[SyrConnectBooleanSwitch]:
    """Return the switches of one device and remove the ones of inactive profiles."""
    entities: list[SyrConnectBooleanSwitch] = []
    device_id = device["id"]
    device_name = device["name"]
    status = device.get("status", {})
    _LOGGER.debug(
        "Checking device: id=%s, name=%s, status_keys=%s",
        device_id,
        device_name,
        list(status.keys()),
    )

    # Only the switches of the device file of the detected model; a model without
    # one has no switches.
    supported_switch_keys = get_model_supported_keys(
        get_device_model(device), "switch", set()
    )

    # The switches of a leak protection profile only exist while the profile is active
    # (getPAx). The ones of the other profiles are in the allowlist of the device file
    # and therefore survive the registry_cleanup; they are removed individually here.
    # A device without a status (not fetched yet) is not passed here
    # (async_add_device_entities).
    inactive_profile_keys = get_inactive_profile_keys(
        status, _SYR_CONNECT_SWITCH_PROFILE_KEYS
    )
    registry = er.async_get(hass)
    for sensor_key in sorted(inactive_profile_keys & supported_switch_keys):
        # Found by unique_id, so a renamed or "_2"-suffixed switch is removed as well
        stale_entity_id = find_entity_id(
            registry,
            "switch",
            coordinator.entry_id,
            device_id.lower(),
            f"{sensor_key}_switch".lower(),
        )
        if stale_entity_id is not None:
            _LOGGER.debug(
                "Removing switch of an inactive profile from registry: %s",
                stale_entity_id,
            )
            registry.async_remove(stale_entity_id)

    for sensor_key in sorted(supported_switch_keys - inactive_profile_keys):
        if sensor_key not in status:
            _LOGGER.debug(
                "%s not found in status for device %s.", sensor_key, device_id
            )
            continue
        _LOGGER.debug(
            "%s found in status for device %s. Creating SyrConnectBooleanSwitch.",
            sensor_key,
            device_id,
        )
        entities.append(
            SyrConnectBooleanSwitch(coordinator, device_id, device_name, sensor_key)
        )
    return entities


class SyrConnectBooleanSwitch(SyrConnectEntity, SwitchEntity):
    """Generic switch entity for boolean get<KEY>/set<KEY> settings (e.g. getBUZ, getDFI)."""

    entity_description: SwitchEntityDescription

    def __init__(
        self,
        coordinator: SyrConnectDataUpdateCoordinator,
        device_id: str,
        device_name: str,
        sensor_key: str,
    ) -> None:
        """Initialize the switch."""
        _LOGGER.debug(
            "Initializing SyrConnectBooleanSwitch: device_id=%s, name=%s, sensor_key=%s",
            device_id,
            device_name,
            sensor_key,
        )
        super().__init__(coordinator, device_id, device_name, "switch", sensor_key)

        self._sensor_key = sensor_key
        self.entity_description = _SYR_CONNECT_SWITCH_DESCRIPTIONS[sensor_key]
        # Use a platform-specific suffix to avoid unique_id collision with the
        # binary_sensor that represents the same underlying key (getBUZ).
        # Only lowercase device_id/key, not entry_id (a case-sensitive ULID) -
        # otherwise this would never match the entry_id casing written by the
        # v6->v7 registry migration.
        self._attr_unique_id = build_unique_id(
            coordinator.entry_id, device_id.lower(), f"{sensor_key}_switch".lower()
        )

    @property
    @override
    def is_on(self) -> bool | None:
        """Return True if the setting is enabled."""
        if self._device is None:
            return None
        value = self._status.get(self._sensor_key)
        if value is None:
            return None
        # A reported but unknown value (e.g. empty) is shown as off; a flag of
        # inverted_flags reports the opposite (getFD1-3, HygBox)
        return is_flag_enabled(self.device_model, self._sensor_key, value)

    @override
    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn the setting on."""
        if self._sensor_key in ("getIFL", "getMFL"):
            self._check_filling_allowed()
        await self._set_value(True)

    def _check_filling_allowed(self) -> None:
        """Refuse to start a filling that the device does not allow now.

        The initial (getIFL) and the manual filling (getMFL) can only be started
        while the automatic filling mode (getDFI) is off, the initial filling also
        only while the device is idle (getSTA 0). Turning a filling off is always
        allowed.

        Raises:
            ServiceValidationError: If the filling cannot be started.
        """
        refusal = filling_refusal(self.device_model, self._status, self._sensor_key)
        if refusal is not None:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key=(
                    "filling_blocked_by_filling_mode"
                    if refusal == "filling_mode"
                    else "filling_requires_standby"
                ),
                translation_placeholders={
                    "device": self._device_name,
                    "entity": self._entity_name,
                },
            )

    @override
    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn the setting off."""
        await self._set_value(False)

    async def _set_value(self, state: bool) -> None:
        """Set the boolean value via API."""
        # The value follows the format the device reports, inverted for a flag of
        # inverted_flags
        set_key, value = build_flag_command(
            self.device_model, self._status, self._sensor_key, state
        )
        try:
            # The coordinator shows the value at once and rolls it back if the request fails
            await self.coordinator.async_set_device_value(
                self._device_id, set_key, value
            )
        except SyrConnectError as err:
            # Report the failure to the caller (UI, automation) like valve/select/button do;
            # swallowing it would make the service call look successful. The coordinator has
            # already restored the previous value.
            _LOGGER.error(
                "Failed to set %s for device %s: %s", set_key, self._device_id, err
            )
            raise HomeAssistantError(
                translation_domain=DOMAIN,
                translation_key="set_value_failed",
                translation_placeholders={
                    "device": self._device_name,
                    "entity": self._entity_name,
                },
            ) from err
        # Deliberately only for switches: an accepted request does not mean that the
        # device applied the value (the cloud sends no confirmation). The refresh right
        # away shows a value the device did not take within seconds, as the switch flips
        # back in the frontend, instead of only after the next poll. For a cloud entry
        # it fetches the status of all devices of the account.
        await self.coordinator.async_request_refresh()
