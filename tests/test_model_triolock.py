"""Tests for the entities of the TrioLock with a real fixture."""

# The tests check private attributes of the entities.
# ruff: noqa: SLF001

from collections.abc import Callable
from datetime import UTC, datetime
import json
from pathlib import Path
from typing import Any, cast
from unittest.mock import AsyncMock, MagicMock, Mock, patch

import pytest
from pytest_homeassistant.common import MockConfigEntry

from custom_components.syr_connect import (
    button as button_module,
    select as select_module,
    sensor as sensor_module,
    valve as valve_module,
)
from custom_components.syr_connect.aiosyrconnect import (
    SyrConnectError,
    SyrConnectJsonAPI,
    SyrConnectStatus,
)
from custom_components.syr_connect.aiosyrconnect.xml_parser import ResponseParser
from custom_components.syr_connect.const import DOMAIN
from custom_components.syr_connect.coordinator import SyrConnectDataUpdateCoordinator
from custom_components.syr_connect.data import SyrConnectDevice
from custom_components.syr_connect.helpers.registry import build_unique_id
from custom_components.syr_connect.models import MODELS
from custom_components.syr_connect.select import (
    SyrConnectDiscreteSelect,
    SyrConnectNumericSelect,
    SyrConnectPrfSelect,
    SyrConnectRotationSelect,
    SyrConnectUtcTimeSelect,
    _build_device_selects,
)
from custom_components.syr_connect.switch import (
    SyrConnectBooleanSwitch,
    _build_device_switches,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers import entity_registry as er

_SYR_CONNECT_TEST_TRIOLOCK_MODEL = next(
    model for model in MODELS if model.name == "syrtriolockconnect"
)


def _json_status() -> SyrConnectStatus:
    """Return the status of the real TRIO Lock fixture of the local JSON API."""
    path = Path(__file__).parent / "fixtures/json/SyrTrioLock_get_all.json"
    return cast(SyrConnectStatus, json.loads(path.read_text(encoding="utf-8")))


def _device(status: SyrConnectStatus) -> SyrConnectDevice:
    """Return a TRIO Lock with the given status."""
    device = {
        "id": "506AAA12345",
        "name": "TRIO Lock",
        "model": _SYR_CONNECT_TEST_TRIOLOCK_MODEL,
        "status": status,
    }
    return cast(SyrConnectDevice, device)


def _selects(coordinator: MagicMock, device: SyrConnectDevice) -> dict[str, Any]:
    """Return the selects of a device that have a status key, by that key."""
    return {
        entity._sensor_key: entity
        for entity in _build_device_selects(coordinator, device)
        if hasattr(entity, "_sensor_key")
    }


async def test_async_setup_entry_creates_setdex_for_triolock_real_fixture(
    hass: HomeAssistant,
    create_mock_entry_with_coordinator: Callable[
        ..., tuple[MockConfigEntry, MagicMock]
    ],
    mock_add_entities: Callable[[], tuple[list[Any], Mock]],
) -> None:
    """SYR TRIO Lock Connect (muco_triolock) real fixture creates setDEX on the JSON API."""

    xml = (
        Path(__file__).parent / "fixtures/xml/SyrTrioLock_GetDeviceCollectionStatus.xml"
    ).read_text(encoding="utf-8")
    status = ResponseParser().parse_device_status_response(xml)
    data = {
        "devices": [
            {
                "id": "device1",
                "name": "Test Device",
                "project_id": "project1",
                "status": status,
            }
        ]
    }
    mock_config_entry, mock_coordinator = create_mock_entry_with_coordinator(data)
    mock_coordinator.api.__class__ = SyrConnectJsonAPI
    entities, async_add_entities = mock_add_entities()

    await button_module.async_setup_entry(hass, mock_config_entry, async_add_entities)

    assert any(e._command == "setDEX" for e in entities)


async def test_async_setup_entry_creates_triolock_selects_from_real_fixture(
    hass: HomeAssistant,
    create_mock_entry_with_coordinator: Callable[
        ..., tuple[MockConfigEntry, MagicMock]
    ],
    mock_add_entities: Callable[[], tuple[list[Any], Mock]],
) -> None:
    """SYR TRIO Lock Connect (muco_triolock) real fixture creates getPRF/getSRO selects, no getFFM select."""
    xml = (
        Path(__file__).parent / "fixtures/xml/SyrTrioLock_GetDeviceCollectionStatus.xml"
    ).read_text(encoding="utf-8")
    status = ResponseParser().parse_device_status_response(xml)
    data = {
        "devices": [
            {
                "id": "device1",
                "name": "Test Device",
                "project_id": "project1",
                "status": status,
            }
        ]
    }
    mock_config_entry, _mock_coordinator = create_mock_entry_with_coordinator(data)
    entities, async_add_entities = mock_add_entities()

    await select_module.async_setup_entry(hass, mock_config_entry, async_add_entities)

    # SyrConnectPrfSelect/SyrConnectRotationSelect don't set `_sensor_key` (unlike
    # SyrConnectNumericSelect), so identify them by type instead.
    assert any(isinstance(e, SyrConnectPrfSelect) for e in entities)
    assert any(isinstance(e, SyrConnectRotationSelect) for e in entities)
    keys = {getattr(e, "_sensor_key", None) for e in entities}
    assert "getFFM" not in keys


async def test_async_setup_entry_creates_triolock_sensors_from_real_fixture(
    hass: HomeAssistant,
    create_mock_entry_with_coordinator: Callable[
        ..., tuple[MockConfigEntry, MagicMock]
    ],
    mock_add_entities: Callable[[], tuple[list[Any], Mock]],
) -> None:
    """SYR TRIO Lock Connect (muco_triolock) real fixture creates the newly-confirmed sensors."""
    xml = (
        Path(__file__).parent / "fixtures/xml/SyrTrioLock_GetDeviceCollectionStatus.xml"
    ).read_text(encoding="utf-8")
    status = ResponseParser().parse_device_status_response(xml)
    data = {
        "devices": [
            {
                "id": "device1",
                "name": "Test Device",
                "project_id": "project1",
                "status": status,
            }
        ]
    }
    mock_config_entry, _ = create_mock_entry_with_coordinator(data)
    entities, async_add_entities = mock_add_entities()

    await sensor_module.async_setup_entry(hass, mock_config_entry, async_add_entities)

    keys = {getattr(e, "_sensor_key", None) for e in entities}
    assert {
        "getAB",
        "getVLV",
        "getDBD",
        "getDBT",
        "getDCM",
        "getDMA",
        "getDOM",
        "getDPL",
        "getDRP",
        "getDST",
        "getDSV",
        "getDTC",
        "getDTT",
        "getPA1",
        "getPRF",
        "getPRN",
    } <= keys


async def test_async_setup_entry_creates_valve_for_triolock_real_fixture(
    hass: HomeAssistant,
    create_mock_entry_with_coordinator: Callable[
        ..., tuple[MockConfigEntry, MagicMock]
    ],
    mock_add_entities: Callable[[], tuple[list[Any], Mock]],
) -> None:
    """SYR TRIO Lock Connect (muco_triolock) real fixture creates a valve entity for getAB."""
    xml = (
        Path(__file__).parent / "fixtures/xml/SyrTrioLock_GetDeviceCollectionStatus.xml"
    ).read_text(encoding="utf-8")
    status = ResponseParser().parse_device_status_response(xml)
    data = {
        "devices": [
            {
                "id": "device1",
                "name": "Test Device",
                "project_id": "project1",
                "status": status,
            }
        ]
    }
    mock_config_entry, _mock_coordinator = create_mock_entry_with_coordinator(data)
    entities, async_add_entities = mock_add_entities()

    await valve_module.async_setup_entry(hass, mock_config_entry, async_add_entities)

    assert len(entities) == 1


def test_triolock_sensor_of_the_paired_floor_sensors(
    hass: HomeAssistant, create_mock_coordinator: Callable[..., MagicMock]
) -> None:
    """The real JSON fixture lists one paired floor sensor (getFSL) by its serial number."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})

    sensors = {
        getattr(entity, "_sensor_key", None): entity
        for entity in sensor_module._build_device_sensors(hass, coordinator, device)
    }

    assert sensors["getFSL"].native_value == "987654321"


def test_triolock_selects_of_the_active_profiles(
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """The profiles 1 and 2 of the fixture are active and get their selects, the others none."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})

    keys = set(_selects(coordinator, device))

    assert {
        f"{key}{number}"
        for key in ("getPF", "getPR", "getPT", "getPV")
        for number in (1, 2)
    } <= keys
    assert not {key for key in keys if key.endswith(("3", "4", "5", "6", "7", "8"))}
    assert {
        "getALD",
        "getDMA",
        "getDRP",
        "getDTT",
        "getLWT",
        "getNMT",
        "getNPT",
        "getTMP",
    } <= keys


@pytest.mark.parametrize(
    ("key", "first", "last", "current"),
    [
        # Profile 1 of the fixture: 2500 l/h, stays active, 60 min, 70 l
        ("getPF1", "0 L/h", "5000 L/h", "2500 L/h"),
        ("getPR1", "0 h", "696 h", "0 h"),
        ("getPT1", "0 min", "1500 min", "60 min"),
        ("getPV1", "0 L", "9000 L", "70 L"),
        ("getLWT", "80 %", "99 %", "90 %"),
        ("getNMT", "1 d", "61 d", "60 d"),
        ("getNPT", "1 d", "365 d", "30 d"),
        ("getALD", "1 s", "600 s", "600 s"),
    ],
)
def test_triolock_numeric_selects(
    create_mock_coordinator: Callable[..., MagicMock],
    key: str,
    first: str,
    last: str,
    current: str,
) -> None:
    """The numeric settings offer the documented range and show the value of the fixture."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})

    select = _selects(coordinator, device)[key]

    assert isinstance(select, SyrConnectNumericSelect)
    assert select.options[0] == first
    assert select.options[-1] == last
    assert select.current_option == current


async def test_triolock_profile_select_writes_the_value(
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """A selected leak volume is written with the set command of its profile."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})
    coordinator.async_set_device_value = AsyncMock()

    await _selects(coordinator, device)["getPV2"].async_select_option("300 L")

    coordinator.async_set_device_value.assert_awaited_once_with(
        "506AAA12345", "setPV2", 300
    )


@pytest.mark.parametrize(
    ("key", "options", "current"),
    [
        # Warning or alarm; the fixture reports warning
        ("getDMA", ["1", "2"], "1"),
        # Daily, weekly or monthly; the fixture reports weekly
        ("getDRP", ["1", "2", "3"], "2"),
    ],
)
def test_triolock_microleakage_code_selects(
    create_mock_coordinator: Callable[..., MagicMock],
    key: str,
    options: list[str],
    current: str,
) -> None:
    """The alarm mode and the interval of the microleakage test are selects of raw codes."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})

    select = _selects(coordinator, device)[key]

    assert isinstance(select, SyrConnectDiscreteSelect)
    assert select.options == options
    assert select.current_option == current


def test_triolock_no_test_time_select_without_a_time(
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """Without a valid time of day (getDTT) there is no select for it."""
    device = _device({**_json_status(), "getDTT": ""})
    coordinator = create_mock_coordinator({"devices": [device]})

    assert "getDTT" not in _selects(coordinator, device)


@pytest.mark.parametrize(
    ("now", "raw", "expected"),
    [
        # Germany, winter (CET, UTC+1)
        (datetime(2026, 1, 15, 12, 0, tzinfo=UTC), "04:00", "05:00"),
        # Germany, summer (CEST, UTC+2)
        (datetime(2026, 7, 15, 12, 0, tzinfo=UTC), "04:00", "06:00"),
        # Crosses midnight
        (datetime(2026, 1, 15, 12, 0, tzinfo=UTC), "23:30", "00:30"),
        (datetime(2026, 1, 15, 12, 0, tzinfo=UTC), "25:00", None),
    ],
)
async def test_triolock_test_time_select_shows_local_time(
    hass: HomeAssistant,
    create_mock_coordinator: Callable[..., MagicMock],
    now: datetime,
    raw: str,
    expected: str | None,
) -> None:
    """The test time (getDTT) is stored as UTC and selected in the Home Assistant time zone."""
    await hass.config.async_set_time_zone("Europe/Berlin")
    device = _device({**_json_status(), "getDTT": raw})
    coordinator = create_mock_coordinator({"devices": [device]})
    select = SyrConnectUtcTimeSelect(coordinator, "506AAA12345", "TRIO Lock", "getDTT")

    with patch.object(select_module.dt_util, "utcnow", return_value=now):
        assert select.current_option == expected
    assert select.options[0] == "00:00"
    assert select.options[-1] == "23:45"


def test_triolock_test_time_select_without_device(
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """A test time select of a device that is gone from the data has no option."""
    coordinator = create_mock_coordinator({"devices": []})
    select = SyrConnectUtcTimeSelect(coordinator, "506AAA12345", "TRIO Lock", "getDTT")

    assert select.current_option is None


@pytest.mark.parametrize(
    ("now", "option", "expected"),
    [
        # Germany, winter (CET, UTC+1)
        (datetime(2026, 1, 15, 12, 0, tzinfo=UTC), "05:00", "04:00"),
        # Germany, summer (CEST, UTC+2)
        (datetime(2026, 7, 15, 12, 0, tzinfo=UTC), "06:00", "04:00"),
        # Crosses midnight
        (datetime(2026, 1, 15, 12, 0, tzinfo=UTC), "00:30", "23:30"),
    ],
)
async def test_triolock_test_time_select_writes_utc(
    hass: HomeAssistant,
    create_mock_coordinator: Callable[..., MagicMock],
    now: datetime,
    option: str,
    expected: str,
) -> None:
    """A selected local test time is written to the device as UTC."""
    await hass.config.async_set_time_zone("Europe/Berlin")
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})
    coordinator.async_set_device_value = AsyncMock()
    select = SyrConnectUtcTimeSelect(coordinator, "506AAA12345", "TRIO Lock", "getDTT")

    with patch.object(
        select_module.dt_util,
        "now",
        return_value=now.astimezone(select_module.dt_util.get_default_time_zone()),
    ):
        await select.async_select_option(option)

    coordinator.async_set_device_value.assert_awaited_once_with(
        "506AAA12345", "setDTT", expected
    )


async def test_triolock_test_time_select_rejects_unknown_option(
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """A time that is no option of the select is refused and not sent to the device."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})
    coordinator.async_set_device_value = AsyncMock()
    select = SyrConnectUtcTimeSelect(coordinator, "506AAA12345", "TRIO Lock", "getDTT")

    with pytest.raises(ServiceValidationError) as err:
        await select.async_select_option("04:07")

    assert err.value.translation_key == "invalid_option"
    coordinator.async_set_device_value.assert_not_awaited()


async def test_triolock_test_time_select_reports_a_failed_write(
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """A test time the device does not take is reported to the caller."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})
    coordinator.async_set_device_value = AsyncMock(
        side_effect=SyrConnectError("failed")
    )
    select = SyrConnectUtcTimeSelect(coordinator, "506AAA12345", "TRIO Lock", "getDTT")

    with pytest.raises(HomeAssistantError) as err:
        await select.async_select_option("05:00")

    assert err.value.translation_key == "set_value_failed"


async def test_triolock_removes_selects_of_inactive_profiles(
    hass: HomeAssistant,
) -> None:
    """The selects of a profile that is no longer active are removed at setup."""
    entry = MockConfigEntry(domain=DOMAIN)
    entry.add_to_hass(hass)
    coordinator = MagicMock(spec=SyrConnectDataUpdateCoordinator)
    coordinator.entry_id = entry.entry_id
    coordinator.last_update_success = True
    # Profile 3 of the fixture is not active (getPA3 false)
    coordinator.data = {"devices": [_device(_json_status())]}
    entry.runtime_data = coordinator
    registry = er.async_get(hass)
    for key in ("getPV2", "getPV3"):
        registry.async_get_or_create(
            "select",
            DOMAIN,
            build_unique_id(entry.entry_id, "506AAA12345", f"{key}_select"),
            config_entry=entry,
        )

    await select_module.async_setup_entry(hass, entry, Mock())

    assert sorted(
        e.unique_id for e in er.async_entries_for_config_entry(registry, entry.entry_id)
    ) == [build_unique_id(entry.entry_id, "506AAA12345", "getPV2_select")]


def test_triolock_switches_of_the_active_profiles(
    hass: HomeAssistant,
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """The profiles 1 and 2 of the fixture get their switches, besides the buzzer and the floor sensor."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})

    switches = {
        entity._sensor_key: entity
        for entity in _build_device_switches(hass, coordinator, device)
    }

    assert set(switches) == {
        "getBSA",
        "getBUZ",
        "getPB1",
        "getPB2",
        "getPM1",
        "getPM2",
        "getPW1",
        "getPW2",
    }
    # Profile 2 (absent) of the fixture: microleakage test on, leak warning off
    assert switches["getPM2"].is_on is True
    assert switches["getPW2"].is_on is False


async def test_triolock_profile_switch_writes_a_boolean(
    hass: HomeAssistant,
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """A flag of a profile is written in the format the local API reports it."""
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})
    coordinator.async_set_device_value = AsyncMock()
    coordinator.async_request_refresh = AsyncMock()
    switch = next(
        entity
        for entity in _build_device_switches(hass, coordinator, device)
        if entity._sensor_key == "getPM1"
    )

    await switch.async_turn_off()

    assert isinstance(switch, SyrConnectBooleanSwitch)
    coordinator.async_set_device_value.assert_awaited_once_with(
        "506AAA12345", "setPM1", False
    )


def test_triolock_removes_switches_of_inactive_profiles(
    hass: HomeAssistant,
    create_mock_coordinator: Callable[..., MagicMock],
) -> None:
    """The switches of a profile that is no longer active are removed from the registry."""
    entry = MockConfigEntry(domain=DOMAIN)
    entry.add_to_hass(hass)
    # Profile 3 of the fixture is not active (getPA3 false)
    device = _device(_json_status())
    coordinator = create_mock_coordinator({"devices": [device]})
    coordinator.entry_id = entry.entry_id
    registry = er.async_get(hass)
    for key in ("getpm2", "getpm3"):
        registry.async_get_or_create(
            "switch",
            DOMAIN,
            build_unique_id(entry.entry_id, "506aaa12345", f"{key}_switch"),
            config_entry=entry,
        )

    _build_device_switches(hass, coordinator, device)

    assert sorted(
        e.unique_id for e in er.async_entries_for_config_entry(registry, entry.entry_id)
    ) == [build_unique_id(entry.entry_id, "506aaa12345", "getpm2_switch")]
